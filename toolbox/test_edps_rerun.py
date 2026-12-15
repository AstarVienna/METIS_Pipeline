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
Tests of what `edps_rerun.py` is willing to delete. Standard library only:

    python -m unittest test_edps_rerun        (in this directory; or `edps_rerun.py --self-test`)
    python -m pytest test_edps_rerun.py

Everything happens in a temporary directory that stands in for a home directory.
"""
import os
import shutil
import sys
import tempfile
import unittest

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from edps_rerun import (DATABASE, Refusal, Settings, base_directory, check_products, delete,     # noqa: E402
                        deletion_targets, home_directories, input_directory, products_entry, verify_target)


class DeletionRules(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        # a root deep enough that targets pass the depth check, like /home/user/...
        self.home = Path(self.directory.name).resolve() / "home" / "user"
        self.data = self.home / "EDPS_data"
        self.instruments = ("ALPHA", "BETA")
        (self.data / "ALPHA" / "task" / "job").mkdir(parents=True)
        (self.data / DATABASE).write_text("{}")
        (self.home / "code" / "checkout").mkdir(parents=True)
        (self.home / "precious.txt").write_text("precious")
        self.homes = [self.home]
        self.protected = [self.home / "code" / "checkout"]

    def tearDown(self):
        self.directory.cleanup()

    def base(self, configured):
        return base_directory(str(configured), self.homes, self.protected, self.instruments)

    def refused(self, configured, pattern):
        with self.assertRaisesRegex(Refusal, pattern):
            self.base(configured)

    def test_a_proper_data_directory_is_accepted(self):
        base = self.base(self.data)
        self.assertEqual(base, self.data)
        self.assertEqual(deletion_targets(base, self.instruments), [self.data / DATABASE, self.data / "ALPHA"])

    def test_a_missing_directory_is_nothing_to_do(self):
        self.assertIsNone(self.base(self.home / "nowhere"))

    def test_the_home_directory_is_refused(self):
        self.refused(self.home, "home directory")
        self.refused(f"{self.home}/", "home directory")
        self.refused(self.home / "EDPS_data" / "..", "home directory")

    def test_anything_containing_the_home_directory_is_refused(self):
        self.refused(self.home.parent, "home directory")
        self.refused("/", "home directory")

    def test_a_link_to_the_home_directory_is_refused(self):
        (self.home / "link").symlink_to(self.home)
        self.refused(self.home / "link", "home directory")

    def test_unexpanded_and_relative_paths_are_refused(self):
        for configured in ("~", "$HOME", "EDPS_data", "~/EDPS_data"):
            self.refused(configured, "not an absolute path")
        self.refused("", "no base_dir")

    def test_a_directory_outside_the_home_is_refused(self):
        outside = Path(self.directory.name).resolve() / "elsewhere"
        (outside / "ALPHA").mkdir(parents=True)
        self.refused(outside, "outside your home")

    def test_a_directory_with_anything_else_in_it_is_refused(self):
        (self.data / "notes.txt").write_text("mine")
        self.refused(self.data, "unexpected entry 'notes.txt'")

    def test_a_hidden_file_counts_as_anything_else(self):
        (self.data / ".hidden").write_text("mine")
        self.refused(self.data, "unexpected entry '.hidden'")

    def test_an_instrument_that_is_a_link_is_refused(self):
        shutil.rmtree(self.data / "ALPHA")
        (self.data / "ALPHA").symlink_to(self.home / "code")
        self.refused(self.data, "unexpected entry 'ALPHA'")

    def test_a_database_that_is_a_link_is_refused(self):
        (self.data / DATABASE).unlink()
        (self.data / DATABASE).symlink_to(self.home / "precious.txt")
        self.refused(self.data, "unexpected entry 'db.json'")

    def test_the_pipeline_and_everything_around_it_is_refused(self):
        pipeline = self.home / "code" / "checkout"
        (pipeline / "ALPHA").mkdir()
        self.refused(pipeline, "overlaps")
        self.refused(self.home / "code", "overlaps")
        (pipeline / "inside" / "ALPHA").mkdir(parents=True)
        self.refused(pipeline / "inside", "overlaps")

    def test_deleting_removes_the_named_entries_and_nothing_else(self):
        base = self.base(self.data)
        delete(deletion_targets(base, self.instruments), base, self.homes, self.instruments)
        self.assertEqual(list(self.data.iterdir()), [])
        self.assertEqual((self.home / "precious.txt").read_text(), "precious")
        self.assertTrue((self.home / "code" / "checkout").is_dir())

    def test_a_target_is_verified_again_before_it_is_removed(self):
        base = self.base(self.data)
        for target, pattern in [
            (self.home, "not a name EDPS uses"),
            (self.data, "not a name EDPS uses"),
            (self.home / "ALPHA", "not directly inside"),
            (self.data / "ALPHA" / "task" / "ALPHA", "not directly inside"),
        ]:
            with self.assertRaisesRegex(Refusal, pattern):
                delete([target], base, self.homes, self.instruments)
        self.assertTrue((self.data / "ALPHA").is_dir())

    def test_a_target_swapped_for_a_link_is_not_followed(self):
        base = self.base(self.data)
        shutil.rmtree(self.data / "ALPHA")
        (self.data / "ALPHA").symlink_to(self.home / "code")
        with self.assertRaisesRegex(Refusal, "symbolic link"):
            delete([self.data / "ALPHA"], base, self.homes, self.instruments)
        self.assertTrue((self.home / "code" / "checkout").is_dir())

    def test_a_base_that_is_a_home_is_refused_even_at_the_last_step(self):
        (self.home / "ALPHA").mkdir()
        with self.assertRaisesRegex(Refusal, "home directory"):
            verify_target(self.home / "ALPHA", self.home, self.homes, self.instruments)

    def test_only_the_configured_instruments_are_known(self):
        (self.data / "GAMMA").mkdir()
        self.refused(self.data, "unexpected entry 'GAMMA'")

    def test_a_products_directory_directly_inside_is_cleaned_with_the_rest(self):
        output = self.data / "output"
        output.mkdir()
        (output / "PRODUCT.fits").write_text("")
        self.refused(self.data, "unexpected entry 'output'")            # not without being named
        name = products_entry(output, str(self.data))
        self.assertEqual(name, "output")
        entries = (*self.instruments, name)
        base = base_directory(str(self.data), self.homes, self.protected, entries)
        check_products(base / name)
        delete(deletion_targets(base, entries), base, self.homes, entries)
        self.assertEqual(list(self.data.iterdir()), [])

    def test_products_anywhere_else_are_not_an_entry_of_the_data_directory(self):
        for output in (self.data, self.data / "ALPHA" / "output", self.home / "products", self.data / DATABASE):
            self.assertIsNone(products_entry(output, str(self.data)))
        self.assertIsNone(products_entry(None, str(self.data)))
        self.assertIsNone(products_entry(Path("output"), str(self.data)))
        (self.home / "products").mkdir()
        (self.data / "output").symlink_to(self.home / "products")       # a link out of the data directory
        self.assertIsNone(products_entry(self.data / "output", str(self.data)))

    def test_a_products_directory_with_more_than_files_is_refused(self):
        output = self.data / "output"
        (output / "mine").mkdir(parents=True)
        with self.assertRaisesRegex(Refusal, "'mine' is not a plain file"):
            check_products(output)
        (output / "mine").rmdir()
        (output / "link.fits").symlink_to(self.home / "precious.txt")
        with self.assertRaisesRegex(Refusal, "'link.fits' is not a plain file"):
            check_products(output)

    def test_an_unusable_home_stops_everything(self):
        saved = os.environ.get("HOME")
        try:
            for value in ("", "/", "relative"):
                os.environ["HOME"] = value
                with self.assertRaisesRegex(Refusal, "not usable"):
                    home_directories()
        finally:
            if saved is None:
                os.environ.pop("HOME", None)
            else:
                os.environ["HOME"] = saved


class InputDirectory(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        root = Path(self.directory.name).resolve()
        self.local, self.remote = root / "local-data", root / "remote-data"
        self.local.mkdir()
        self.remote.mkdir()
        self.own = {"input": "local", "inputs": {"local": str(self.local), "remote": str(self.remote)}}

    def tearDown(self):
        self.directory.cleanup()

    def test_the_default_is_the_configured_input(self):
        self.assertEqual(input_directory(None, self.own), (self.local, "local"))

    def test_a_name_on_the_command_line_overrides_it(self):
        self.assertEqual(input_directory("remote", self.own), (self.remote, "remote"))

    def test_any_directory_can_be_given_instead_of_a_name(self):
        self.assertEqual(input_directory(str(self.remote), self.own), (self.remote, ""))
        self.assertEqual(input_directory(None, {"input": str(self.local)}), (self.local, ""))

    def test_an_unknown_name_lists_the_known_ones(self):
        with self.assertRaisesRegex(Refusal, "known names: local, remote"):
            input_directory("nowhere", self.own)

    def test_a_named_directory_that_is_missing_is_reported_by_name(self):
        self.remote.rmdir()
        with self.assertRaisesRegex(Refusal, "input 'remote' is .*remote-data, which does not exist"):
            input_directory("remote", self.own)

    def test_nothing_chosen_is_an_error(self):
        with self.assertRaisesRegex(Refusal, "no input directory"):
            input_directory(None, {"inputs": self.own["inputs"]})

    def test_a_malformed_table_is_refused(self):
        with self.assertRaisesRegex(Refusal, "must map names to directories"):
            input_directory("local", {"inputs": {"local": 3}})


class EnvironmentSettings(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        root = Path(self.directory.name).resolve()
        self.venv, self.source, self.recipes = root / "venv", root / "project" / "src", root / "recipes"
        (self.venv / "bin").mkdir(parents=True)
        (self.venv / "bin" / "edps").write_text("")
        self.source.mkdir(parents=True)
        self.recipes.mkdir()
        self.environ = {"VIRTUAL_ENV": str(self.venv), "PYESOREX_PLUGIN_DIR": str(self.recipes), "PATH": ""}

    def tearDown(self):
        self.directory.cleanup()

    def test_the_source_tree_comes_from_the_python_path(self):
        settings = Settings(self.environ | {"PYTHONPATH": f"/nonexistent{os.pathsep}{self.source}"})
        self.assertEqual(settings.source, self.source)
        self.assertEqual(settings.environment(self.environ)["PYTHONPATH"], str(self.source))

    def test_an_installed_pipeline_needs_no_python_path(self):
        settings = Settings(self.environ)
        self.assertIsNone(settings.source)
        self.assertIsNone(settings.repository())
        self.assertNotIn("PYTHONPATH", settings.environment(self.environ))
        self.assertEqual(settings.venv, self.venv)

    def test_the_environment_next_to_the_source_is_found_without_activation(self):
        local = self.source.parent / ".venv" / "bin"
        local.mkdir(parents=True)
        (local / "edps").write_text("")
        settings = Settings({"PYTHONPATH": str(self.source), "PYESOREX_PLUGIN_DIR": str(self.recipes), "PATH": ""})
        self.assertEqual(settings.venv, self.source.parent / ".venv")

    def test_no_edps_anywhere_is_an_error(self):
        with self.assertRaisesRegex(Refusal, "edps not found"):
            Settings({"PYESOREX_PLUGIN_DIR": str(self.recipes), "PATH": ""})

    def test_the_recipe_directory_must_be_named(self):
        with self.assertRaisesRegex(Refusal, "PYESOREX_PLUGIN_DIR"):
            Settings({"VIRTUAL_ENV": str(self.venv), "PATH": ""})

    def test_products_follow_the_output_directory_unless_told_otherwise(self):
        environ = self.environ | {"PYESOREX_OUTPUT_DIR": "/somewhere"}
        self.assertEqual(Settings(environ).products, Path("/somewhere"))
        settings = Settings(environ, products_in_jobs=True)
        self.assertIsNone(settings.products)
        self.assertEqual(settings.output, Path("/somewhere"))       # still known, for cleaning
        self.assertNotIn("PYESOREX_OUTPUT_DIR", settings.environment(environ))


if __name__ == "__main__":
    unittest.main()
