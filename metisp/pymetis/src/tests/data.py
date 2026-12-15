"""
This file is part of the METIS Pipeline.
Copyright (C) 2024 European Southern Observatory

This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program; if not, write to the Free Software
Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA  02110-1301  USA

Where the data-driven (`external`, `edps`) tests find their data.

The raw frames are the output of METIS_Simulations. They come without SOF files and
without intermediate products, so the per-recipe tests do not assemble their own
inputs: they replay the jobs of an EDPS run over the simulated data. EDPS leaves one
directory per job, `<base_dir>/METIS/<task>/<uuid>/`, holding the `input.sof` it
handed to pyesorex and the command line it used. Each such job is one test case.

    edps -shutdown; edps -w metis.metis_wkf -i $METIS_SIM_DATA     # once, ~30 minutes
    python -m pytest src -m external

Both locations can be overridden through the environment.
"""

import configparser
import os
import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path

#: The simulated raw frames and external calibrations (`edps -i` points here).
SIM_DATA = Path(os.environ.get('METIS_SIM_DATA', '~/astar/simulations/output/ESO')).expanduser()


def _edps_base_dir() -> Path:
    """ `$METIS_EDPS_DATA`, else `base_dir` of the user's EDPS configuration, else `~/EDPS_data`. """
    if 'METIS_EDPS_DATA' in os.environ:
        return Path(os.environ['METIS_EDPS_DATA']).expanduser()
    config = configparser.ConfigParser()
    try:
        config.read(Path('~/.edps/application.properties').expanduser())
        return Path(config['executor']['base_dir']).expanduser()
    except (configparser.Error, KeyError):
        return Path('~/EDPS_data').expanduser()


#: The EDPS data directory holding the jobs of the last run over `SIM_DATA`.
EDPS_DATA = _edps_base_dir()


@dataclass(frozen=True)
class EdpsJob:
    """ One job of an EDPS run: a recipe and the set of frames EDPS associated for it. """
    task: str               # EDPS task name, e.g. `metis_lm_img_dark`
    uuid: str
    recipe: str             # pyesorex recipe name, e.g. `metis_det_dark`
    sof: Path

    def frames(self) -> list[tuple[str, str]]:
        """ The (file, tag) pairs of the SOF. """
        return [tuple(line.split()[:2]) for line in self.sof.read_text().splitlines() if line.strip()]

    def missing(self) -> list[str]:
        """ Files the SOF names that are gone (the simulations or the EDPS products were removed). """
        return [file for file, _ in self.frames() if not Path(file).exists()]


@cache
def edps_jobs() -> tuple[EdpsJob, ...]:
    """
    All jobs found under `EDPS_DATA`, sorted by task. Empty if there has been no run.
    Directories without an `input.sof` (EDPS writes a README there when it reuses an
    equivalent job) are not jobs of their own.
    """
    jobs = []
    for sof in sorted(EDPS_DATA.glob('METIS/*/*/input.sof')):
        try:
            cmdline = (sof.parent / 'cmdline.sh').read_text()
        except OSError:
            continue
        # The command ends in `pyesorex <options> <recipe> <path>/input.sof`
        if (match := re.search(r'(\S+)\s+\S*input\.sof\s*$', cmdline)) is None:
            continue
        jobs.append(EdpsJob(task=sof.parent.parent.name, uuid=sof.parent.name, recipe=match.group(1), sof=sof))
    return tuple(jobs)
