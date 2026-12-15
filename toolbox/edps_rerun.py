#!/usr/bin/env python3
# This file is part of the METIS Pipeline.
# Copyright (C) 2026 European Southern Observatory
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA
"""
Rerun the EDPS test from scratch: stop the EDPS server, delete everything EDPS wrote,
run the workflow again on the input directory, and summarise the result.

What is deleted is exactly `db.json` and the instrument directories directly inside the
`base_dir` of ~/.edps/application.properties, and only if that directory looks like an EDPS
data directory and nothing else. If PYESOREX_OUTPUT_DIR is a directory directly inside
`base_dir` and holds nothing but files, the products there are deleted with the rest. The rules
are in `base_directory`, `products_entry` and `verify_target`; `test_edps_rerun.py` next to
this file exercises them (`--self-test` runs it).

Nothing about a particular machine or project is written in this file. It comes from

- the environment, as the ESO tools read it (see `Settings`):
  PYTHONPATH, VIRTUAL_ENV, PYESOREX_PLUGIN_DIR / PYCPL_RECIPE_DIR, PYESOREX_OUTPUT_DIR;
- the EDPS configuration, ~/.edps/application.properties: base_dir, host, port;
- this script's own configuration, $XDG_CONFIG_HOME/edps-rerun.toml (~/.config/edps-rerun.toml):

      input = "local"                       # the default: a name from [inputs], or a directory
      workflow = "instrument.some_wkf"      # or -w
      instruments = ["INSTRUMENT"]          # the directories EDPS creates under base_dir

      [inputs]                              # any number of named input directories, for -i NAME
      local = "~/simulations/output"
      remote = "~/data/downloaded"

  `-i` takes one of these names or any directory, and overrides `input`.

Standard library only: it runs with whatever Python 3.11+ is first on the PATH, typically the
one of the activated environment that also holds `edps`, and needs nothing installed.
"""
import sys

if sys.version_info < (3, 11):      # before the imports: `tomllib` does not exist in older versions
    sys.exit("edps_rerun needs Python 3.11 or newer; this is "
             f"{sys.version_info.major}.{sys.version_info.minor} ({sys.executable})")

import argparse                     # noqa: E402
import configparser                 # noqa: E402
import json                         # noqa: E402
import os                           # noqa: E402
import pwd                          # noqa: E402
import shutil                       # noqa: E402
import socket                       # noqa: E402
import subprocess                   # noqa: E402
import time                         # noqa: E402
import tomllib                      # noqa: E402

from pathlib import Path            # noqa: E402

EDPS_CONFIG = Path.home() / ".edps/application.properties"                  # where EDPS itself looks
OWN_CONFIG = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "edps-rerun.toml"

DATABASE = "db.json"                        # the job database EDPS keeps in base_dir
SHUTDOWN_TIMEOUT = 30.0                     # seconds


# ---- output -----------------------------------------------------------------------------------

class Colours:
    """ ANSI colours, only on a terminal and when NO_COLOR is not set (https://no-color.org). """
    def __init__(self, enabled: bool):
        code = (lambda value: f"\033[{value}m") if enabled else (lambda value: "")
        self.reset, self.bold, self.dim = code(0), code(1), code(2)
        self.red, self.green = code("1;31"), code(32)
        self._yellow, self._magenta, self._cyan = code(33), code(35), code(36)

    def path(self, what) -> str:
        return f"{self._yellow}{what}{self.reset}"

    def number(self, what) -> str:
        return f"{self._magenta}{what}{self.reset}"

    def name(self, what) -> str:
        return f"{self._cyan}{what}{self.reset}"


C = Colours(sys.stdout.isatty() and not os.environ.get("NO_COLOR"))


def say(message: str) -> None:
    print(f"{C.bold}=={C.reset} {message}", flush=True)


class Refusal(Exception):
    """ The script will not go on; nothing has been deleted that was not listed before. """


# ---- what may be deleted ------------------------------------------------------------------------

def home_directories() -> list[Path]:
    """
    The home directory as the environment and as the system user database see it. Nothing that
    is one of them, or contains one of them, is ever deleted, whatever the configuration says.
    """
    candidates = [os.environ.get("HOME", ""), pwd.getpwuid(os.getuid()).pw_dir]
    homes = []
    for candidate in candidates:
        if not candidate or not os.path.isabs(candidate):
            raise Refusal(f"home directory {candidate!r} is not usable")
        home = Path(candidate).resolve()
        if home == Path(home.anchor) or not home.is_dir():
            raise Refusal(f"home directory {candidate!r} is not usable")
        homes.append(home)
    return homes


def holds(directory: Path, others: list[Path]) -> bool:
    """ True if `directory` is, or contains, any of `others`. Both must be resolved already. """
    return any(other == directory or other.is_relative_to(directory) for other in others)


def base_directory(configured: str, homes: list[Path], protected: list[Path],
                   instruments: tuple[str, ...]) -> Path | None:
    """
    The resolved EDPS data directory if it is safe to clean, or None if it does not exist.
    Raises `Refusal` for anything that does not look exactly like an EDPS data directory.

    `homes` are never touched, nor anything containing them; `protected` are directories
    (the pipeline, the input data) that the data directory must neither be, contain, nor be in.
    `instruments` are the only directory names EDPS is expected to have made there.
    """
    if not configured:
        raise Refusal("no base_dir is configured")
    if not os.path.isabs(configured):
        raise Refusal(f"base_dir {configured!r} is not an absolute path")
    path = Path(configured)
    if not path.exists():
        return None
    base = path.resolve(strict=True)
    if not base.is_dir():
        raise Refusal(f"{base} is not a directory")
    if base == Path(base.anchor) or holds(base, homes):
        raise Refusal(f"refusing to clean {base}: it is, or contains, a home directory")
    if not base.is_relative_to(homes[0]):
        raise Refusal(f"refusing to clean {base}: outside your home directory")
    for other in protected:
        other = other.resolve()
        if holds(base, [other]) or base.is_relative_to(other):
            raise Refusal(f"refusing to clean {base}: it overlaps with {other}")
    if os.path.ismount(base):
        raise Refusal(f"refusing to clean {base}: it is a mount point")

    # Every entry must be something EDPS makes. Anything else means this is not (only) an
    # EDPS data directory, and then nothing is deleted at all.
    for entry in base.iterdir():
        if entry.name == DATABASE and entry.is_file() and not entry.is_symlink():
            continue
        if entry.name in instruments and entry.is_dir() and not entry.is_symlink():
            continue
        raise Refusal(f"refusing to clean {base}: unexpected entry {entry.name!r} "
                      f"(expected only {DATABASE} and the directories {', '.join(instruments)})")
    return base


def products_entry(output: Path | None, configured: str) -> str | None:
    """
    The name of the products directory (PYESOREX_OUTPUT_DIR) if it is an entry directly inside
    the EDPS data directory, where it is cleaned like an instrument directory; None if the
    products go elsewhere. Anything deeper inside the data directory is not accepted here and is
    refused later as an overlap.
    """
    if output is None or not os.path.isabs(configured) or not output.is_absolute():
        return None
    base, output = Path(configured).resolve(), output.resolve()
    if output.parent != base or output == base or output.name == DATABASE:
        return None
    return output.name


def check_products(directory: Path) -> None:
    """
    A products directory inside the data directory is deleted only if it is what pyesorex makes
    of it: a real directory with nothing but files in it.
    """
    if directory.is_symlink() or not directory.exists():
        return                      # a link is refused by `base_directory`; nothing there is fine
    for entry in directory.iterdir():
        if entry.is_symlink() or not entry.is_file():
            raise Refusal(f"refusing to clean {directory}: {entry.name!r} is not a plain file, "
                          f"so this is not only a directory of pyesorex products")


def deletion_targets(base: Path, instruments: tuple[str, ...]) -> list[Path]:
    """ The entries of a checked data directory that will be deleted: named ones only. """
    names = (DATABASE, *instruments)
    return [base / name for name in names if (base / name).exists() or (base / name).is_symlink()]


def verify_target(target: Path, base: Path, homes: list[Path], instruments: tuple[str, ...]) -> None:
    """
    Last line of defence, run on each target immediately before it is removed and independent
    of the checks above: the target must be a named entry directly inside the checked directory,
    deep enough in the file system, not a link, not a mount point, and no home anywhere near.
    """
    if target.name not in (DATABASE, *instruments):
        raise Refusal(f"internal error: {target} is not a name EDPS uses")
    if target.parent != base or target.parent.resolve(strict=True) != base:
        raise Refusal(f"internal error: {target} is not directly inside {base}")
    if len(target.parts) < 5:           # ('/', 'home', user, data directory, entry) at the very least
        raise Refusal(f"internal error: {target} is suspiciously close to the root")
    if target.is_symlink():
        raise Refusal(f"internal error: {target} is a symbolic link")
    if os.path.ismount(target):
        raise Refusal(f"internal error: {target} is a mount point")
    if holds(target, homes) or holds(base, homes):
        raise Refusal(f"internal error: {target} is, or contains, a home directory")


def delete(targets: list[Path], base: Path, homes: list[Path], instruments: tuple[str, ...]) -> None:
    for target in targets:
        verify_target(target, base, homes, instruments)
        if target.is_dir():
            shutil.rmtree(target)       # refuses symbolic links by itself
        else:
            target.unlink()


def size_of(directory: Path) -> tuple[int, int]:
    """ (number of files, bytes) below `directory`, not following links. """
    count = total = 0
    for root, _, files in os.walk(directory):
        for name in files:
            try:
                total += os.lstat(os.path.join(root, name)).st_size
                count += 1
            except OSError:
                pass
    return count, total


def human(size: float) -> str:
    for unit in ("B", "KiB", "MiB", "GiB"):
        if size < 1024:
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TiB"


# ---- the EDPS server ----------------------------------------------------------------------------

def server_pids() -> list[int]:
    """ The processes of this user that are an EDPS server. """
    pids = []
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        try:
            if entry.stat().st_uid != os.getuid():
                continue
            command = (entry / "cmdline").read_bytes().split(b"\0")
        except OSError:
            continue
        if any(argument.endswith(b"bin/edps-server") for argument in command[:3]):
            pids.append(int(entry.name))
    return sorted(pids)


def port_in_use(host: str, port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as connection:
        connection.settimeout(1.0)
        return connection.connect_ex((host, port)) == 0


def stop_server(environment: dict, dry: bool) -> None:
    pids = server_pids()
    if not pids:
        say("No EDPS server is running")
        return
    say(f"Stopping the EDPS server (pid {C.number(' '.join(map(str, pids)))})")
    if dry:
        print(f"   {C.dim}[dry run]{C.reset} {C.name('edps -shutdown')}, then wait for it to exit")
        return
    subprocess.run(["edps", "-shutdown"], env=environment,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    deadline = time.monotonic() + SHUTDOWN_TIMEOUT
    while time.monotonic() < deadline:
        if not server_pids():
            return
        time.sleep(0.5)
    raise Refusal(f"the EDPS server did not stop within {SHUTDOWN_TIMEOUT:.0f} s "
                  f"(pid {' '.join(map(str, server_pids()))}); stop it yourself, then rerun")


# ---- running ------------------------------------------------------------------------------------

class Settings:
    """
    Where the code, the recipes and the products are, taken from the same environment variables
    the ESO tools read, so that this script runs what an interactive `edps` would run:

    - `PYTHONPATH`           its first existing directory is the source tree of the pipeline;
                             without one the pipeline is taken to be installed in the environment;
    - `VIRTUAL_ENV`          the environment with `edps` and `pyesorex`; else `.venv` next to
                             the source tree; else wherever `edps` is on the PATH;
    - `PYESOREX_PLUGIN_DIR`  the recipes (else `PYCPL_RECIPE_DIR`);
    - `PYESOREX_OUTPUT_DIR`  where pyesorex moves the products.

    There are no built-in locations. `origin` remembers where each value came from.
    """
    def __init__(self, environ: dict, products_in_jobs: bool = False):
        self.origin: dict[str, str] = {}

        entries = [Path(entry) for entry in environ.get("PYTHONPATH", "").split(os.pathsep) if entry]
        entries = [entry for entry in entries if entry.is_dir()]
        # No source tree is a normal case: the pipeline is then installed in the environment.
        self.source: Path | None = entries[0].resolve() if entries else None
        self.project: Path | None = self.source.parent if self.source is not None else None
        self.origin["source"] = "PYTHONPATH" if entries else "PYTHONPATH not set"

        candidates = [(Path(environ["VIRTUAL_ENV"]), "VIRTUAL_ENV")] if environ.get("VIRTUAL_ENV") else []
        if self.project is not None:
            candidates.append((self.project / ".venv", "next to the source"))
        if on_path := shutil.which("edps", path=environ.get("PATH")):
            candidates.append((Path(on_path).parent.parent, "PATH"))
        for venv, origin in candidates:
            if (venv / "bin" / "edps").exists():
                self.venv, self.origin["venv"] = venv, origin
                break
        else:
            raise Refusal("edps not found: activate its environment (VIRTUAL_ENV) or put it on the PATH")

        for variable in ("PYESOREX_PLUGIN_DIR", "PYCPL_RECIPE_DIR"):
            if environ.get(variable):
                self.plugins, self.origin["plugins"] = Path(environ[variable]), variable
                break
        else:
            raise Refusal("neither PYESOREX_PLUGIN_DIR nor PYCPL_RECIPE_DIR is set; one must name the recipe directory")

        # Without PYESOREX_OUTPUT_DIR the products stay in the job directories under base_dir,
        # which is the only place this script cleans.
        # `output` is where PYESOREX_OUTPUT_DIR points, whether this run uses it or not: products
        # of earlier runs may be there, and inside the data directory they are cleaned with it.
        self.output: Path | None = Path(environ["PYESOREX_OUTPUT_DIR"]) if environ.get("PYESOREX_OUTPUT_DIR") else None
        self.products: Path | None = None
        self.origin["products"] = "job directories"
        if self.output is not None and not products_in_jobs:
            self.products, self.origin["products"] = self.output, "PYESOREX_OUTPUT_DIR"

    def repository(self) -> Path | None:
        """
        The checkout the source tree belongs to, or the directory above it if it is not one;
        None if there is no source tree, so nothing of the kind to protect.
        """
        if self.source is None:
            return None
        try:
            top = subprocess.run(["git", "-C", str(self.source), "rev-parse", "--show-toplevel"],
                                 capture_output=True, text=True, check=True).stdout.strip()
            return Path(top).resolve() if top else self.project
        except (OSError, subprocess.CalledProcessError):
            return self.project

    def check(self) -> None:
        if not self.plugins.is_dir():
            raise Refusal(f"recipe directory {self.plugins} ({self.origin['plugins']}) does not exist")

    def environment(self, environ: dict) -> dict:
        """
        The environment the EDPS server is started in; it passes it on to every recipe. Stated in
        full rather than inherited, so that the run does not depend on the shell it starts from.
        """
        environment = dict(environ)
        environment["PATH"] = f"{self.venv / 'bin'}{os.pathsep}{environ.get('PATH', '')}"
        environment["VIRTUAL_ENV"] = str(self.venv)
        if self.source is not None:
            environment["PYTHONPATH"] = str(self.source)
        environment["PYESOREX_PLUGIN_DIR"] = f"{self.plugins}/"
        environment["PYCPL_RECIPE_DIR"] = f"{self.plugins}/"
        if self.products is None:
            environment.pop("PYESOREX_OUTPUT_DIR", None)
        else:
            environment["PYESOREX_OUTPUT_DIR"] = f"{self.products}/"
        return environment

    def describe(self, environment: dict, cleaned: bool = False) -> None:
        def output(*command) -> str:
            try:
                return subprocess.run(command, env=environment, capture_output=True, text=True,
                                      check=True).stdout.strip()
            except (OSError, subprocess.CalledProcessError):
                return "?"

        def source(key: str) -> str:
            return f"{C.dim}({self.origin[key]}){C.reset}"

        if self.source is None:
            say(f"Code:     as installed in the environment below {source('source')}")
        else:
            branch = output("git", "-C", str(self.source), "branch", "--show-current")
            say(f"Code:     {C.path(self.source)} on branch {C.name(branch or '?')} {source('source')}")
        say(f"Tools:    {C.path(self.venv)} {source('venv')}")
        say(f"Recipes:  {C.path(self.plugins)} {source('plugins')}")
        if self.products is None:
            say(f"Products: stay in the {source('products')[len(C.dim) + 1:-len(C.reset) - 1]}, cleaned by the next run")
        else:
            count = sum(1 for _ in self.products.glob("*.fits")) if self.products.is_dir() else 0
            if cleaned:
                say(f"Products: {C.path(self.products)} {source('products')}; inside the EDPS data directory, "
                    f"cleaned with it ({C.number(count)} FITS files there now)")
            else:
                say(f"Products: {C.path(self.products)} {source('products')}; {C.red}not cleaned by this script{C.reset}"
                    f" ({C.number(count)} FITS files there now; use {C.name('--products-in-jobs')} to keep them with the jobs)")


def summary(base: Path) -> bool:
    """ Report the jobs with and without products; True if there are jobs and every one has some. """
    done, failed, first = 0, 0, None
    for job in sorted(path for path in base.glob("*/*/*") if path.is_dir()):
        try:
            json.loads((job / "products.json").read_text())
            done += 1
            continue
        except (OSError, ValueError):
            failed += 1
        # the first job that failed by itself, not because a parent did
        if first is None and (job / "esorex.stderr").is_file() and not (job / "error.log").exists():
            first = job
    if failed == 0 and done > 0:
        say(f"{C.green}All {done} jobs have products{C.reset}")
    else:
        say(f"Jobs with products: {C.number(done)}, {C.red}without: {failed}{C.reset}")
    if first is not None:
        say(f"First failing job: {C.path(first)}")
        for line in (first / "esorex.stderr").read_text(errors="replace").splitlines()[-5:]:
            print(f"   {C.red}|{C.reset} {line[:300]}")
    return failed == 0 and done > 0


def own_configuration() -> dict:
    """ The contents of this script's configuration file, or nothing if there is none. """
    try:
        with open(OWN_CONFIG, "rb") as file:
            return tomllib.load(file)
    except FileNotFoundError:
        return {}
    except (OSError, tomllib.TOMLDecodeError) as error:
        raise Refusal(f"cannot read {OWN_CONFIG}: {error}") from None


def input_directory(chosen: str | None, own: dict) -> tuple[Path, str]:
    """
    The directory with the raw data and how it was named. `chosen` (from -i), else `input` of the
    configuration, is a name from the `[inputs]` table of the configuration or a directory; a
    name wins over a directory of the same spelling.
    """
    named = own.get("inputs", {})
    if not isinstance(named, dict) or not all(isinstance(value, str) and value for value in named.values()):
        raise Refusal(f"`[inputs]` in {OWN_CONFIG} must map names to directories")
    known = f"known names: {', '.join(sorted(named))}" if named else f"no `[inputs]` are named in {OWN_CONFIG}"
    default = own.get("input")
    if default is not None and not (isinstance(default, str) and default):
        raise Refusal(f"`input` in {OWN_CONFIG} must be a name from `[inputs]` or a directory")
    choice = chosen or default
    if not choice:
        raise Refusal(f"no input directory: give -i NAME or -i DIRECTORY, or set `input` in {OWN_CONFIG} ({known})")
    name = choice if choice in named else None
    directory = Path(named[name] if name else choice).expanduser()
    if not directory.is_dir():
        if name:
            raise Refusal(f"input {name!r} is {directory}, which does not exist")
        raise Refusal(f"input {choice!r} is neither a directory nor a name from `[inputs]` ({known})")
    return directory, (name or "")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.strip().split("\n\n")[0])
    parser.add_argument("-n", "--dry-run", action="store_true",
                        help="show what would be stopped, deleted and run; change nothing")
    parser.add_argument("-y", "--yes", action="store_true", help="do not ask before deleting")
    parser.add_argument("-w", "--workflow", help=f"default: `workflow` in {OWN_CONFIG}")
    parser.add_argument("-i", "--input", metavar="NAME|DIRECTORY",
                        help=f"a name from `[inputs]` in {OWN_CONFIG}, or a directory; default: `input` there")
    parser.add_argument("--products-in-jobs", action="store_true",
                        help="ignore PYESOREX_OUTPUT_DIR: leave the products in the job directories, "
                             "where the next run cleans them up")
    parser.add_argument("--self-test", action="store_true", help="test the deletion rules and exit")
    arguments = parser.parse_args()
    if arguments.self_test:
        return self_test()

    dry = arguments.dry_run
    homes = home_directories()

    own = own_configuration()
    workflow = arguments.workflow or own.get("workflow")
    if not workflow:
        raise Refusal(f"no workflow: give -w, or set `workflow` in {OWN_CONFIG}")
    arguments.input, input_name = input_directory(arguments.input, own)
    instruments = own.get("instruments")
    if not isinstance(instruments, list) or not instruments \
            or not all(isinstance(name, str) and name and "/" not in name and name not in (".", "..")
                       for name in instruments):
        raise Refusal(f"set `instruments` in {OWN_CONFIG} to the names of the directories EDPS "
                      f"creates under its base_dir, for example: instruments = [\"INSTRUMENT\"]")
    instruments = tuple(instruments)
    settings = Settings(dict(os.environ), products_in_jobs=arguments.products_in_jobs)
    settings.check()

    config = configparser.ConfigParser(interpolation=None)
    if not config.read(EDPS_CONFIG):
        raise Refusal(f"cannot read {EDPS_CONFIG}")
    configured = config.get("executor", "base_dir", fallback="").strip()
    host = config.get("server", "host", fallback="localhost")
    port = config.getint("server", "port", fallback=5000)

    # Never clean the pipeline checkout, the recipes, or the input data.
    protected = [path for path in (settings.repository(), settings.plugins, arguments.input) if path is not None]
    # A products directory directly inside the data directory is one more entry EDPS (pyesorex)
    # made there: accepted, and deleted, under its name like an instrument directory.
    inside = products_entry(settings.output, configured)
    entries = instruments if inside is None or inside in instruments else (*instruments, inside)
    base = base_directory(configured, homes, protected, entries)
    if base is not None and inside is not None:
        check_products(base / inside)
    if settings.output is not None and base is not None and inside is None \
            and (holds(base, [settings.output.resolve()]) or settings.output.resolve().is_relative_to(base)):
        raise Refusal(f"PYESOREX_OUTPUT_DIR ({settings.output}) overlaps with the EDPS data directory {base}: "
                      f"it may be a directory directly inside it, or anywhere outside")
    environment = settings.environment(dict(os.environ))

    files = sum(1 for _ in arguments.input.rglob("*.fits"))
    label = f"{C.name(input_name)} = " if input_name else ""
    say(f"Workflow {C.name(workflow)} on {label}{C.path(arguments.input)} ({C.number(files)} FITS files)")
    settings.describe(environment, cleaned=inside is not None)

    if port_in_use(host, port) and not server_pids():
        raise Refusal(f"port {port} is in use by something that is not your EDPS server")
    stop_server(environment, dry)

    if base is None:
        say(f"{C.path(configured)} does not exist yet, nothing to delete")
    else:
        targets = deletion_targets(base, entries)
        if not targets:
            say(f"{C.path(base)} is already empty")
        else:
            count, size = size_of(base)
            say(f"{C.red}Deleting{C.reset} from {C.path(base)} "
                f"({C.number(human(size))}, {C.number(count)} files):")
            for target in targets:
                print(f"   {C.path(target)}")
            if dry:
                for target in targets:
                    verify_target(target, base, homes, entries)
                print(f"   {C.dim}[dry run]{C.reset} nothing deleted")
            else:
                if not arguments.yes:
                    answer = input(f"   {C.bold}Delete these? [y/N]{C.reset} ")
                    if answer.strip().lower() != "y":
                        raise Refusal("not deleted; nothing was run")
                delete(targets, base, homes, entries)

    say("Running EDPS")
    command = ["edps", "-w", workflow, "-i", str(arguments.input)]
    if dry:
        print(f"   {C.dim}[dry run]{C.reset} {C.name(' '.join(command))}")
        return 0
    # edps.log is written into the directory it runs in: the project, or else this one
    status = subprocess.run(command, env=environment, cwd=settings.project, check=False).returncode
    if status != 0:
        say(f"{C.red}edps exited with status {status}{C.reset}")
    base = base_directory(configured, homes, protected, entries)
    complete = summary(base) if base is not None else False
    return status if status != 0 else (0 if complete else 1)


def self_test() -> int:
    """ Run the tests of the deletion rules, which live next to this file in the repository. """
    here = Path(__file__).resolve().parent
    if not (here / "test_edps_rerun.py").is_file():
        raise Refusal(f"the tests are in test_edps_rerun.py, which is not in {here}")
    import unittest
    sys.path.insert(0, str(here))
    suite = unittest.defaultTestLoader.loadTestsFromName("test_edps_rerun")
    return 0 if unittest.TextTestRunner(verbosity=1).run(suite).wasSuccessful() else 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Refusal as refusal:
        print(f"{C.red}ERROR:{C.reset} {refusal}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print(f"\n{C.red}Interrupted.{C.reset}", file=sys.stderr)
        sys.exit(130)
