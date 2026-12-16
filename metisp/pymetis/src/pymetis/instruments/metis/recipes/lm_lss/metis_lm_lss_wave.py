"""
This file is part of the METIS Pipeline.
Copyright (C) 2025 European Southern Observatory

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
"""
import copy
import re 

import cpl
from cpl.core import Msg

import numpy as np

from pymetis.engine.core.parameter import ParameterList, ParameterEnum, ParameterValue, ParameterRange
from pymetis.engine.core.functions.dummy import create_dummy_table, create_dummy_header
from pymetis.engine.dataitems import DataItem, Hdu, PipelineProductSet
from pymetis.engine.qc import QcParameterSet, QcParameter
from pymetis.engine.recipes import Recipe
from pymetis.engine.inputs import SinglePipelineInput

from pymetis.drl.combine import combine_images
from pymetis.drl.trace import traces_from_table, Trace
from pymetis.drl.slit_model import slit_model_from_table
from pymetis.drl.wavecal import (SliceSolution, build_wavelength_map, linear_solution,
                                 solutions_to_table, solve_slice)


from pymetis.instruments.metis.description import Metis
from pymetis.instruments.metis.inputs import RawInput, LaserTableInput, MasterDarkInput
from pymetis.instruments.metis.inputs.common import (WcuOffInput, OptionalInputMixin, PersistenceMapInput,
                                                     GainMapInput, LinearityInput, BadPixMapInput)
from pymetis.instruments.metis.mixins import BandLmMixin, Detector2rgMixin
from pymetis.instruments.metis.recipes.base import MetisRecipeImpl
from pymetis.instruments.metis.recipes.prefab import DarkImageProcessor
from pymetis.instruments.metis import dataitems

# Fallback wavelength coverage in microns. -- still probably not correct....
# I have got these by simulating a few frames with the WCU tunable lasers and doing a 
# crude linear poly fit to the centres of the lines, which I found by eye. 
# I have made it indexed by INS MODE, but probs a better way
FALLBACK_WAVELENGTH_START = {'LSS_M' : 5.26395, 'LSS_L' : 4.2725}
FALLBACK_WAVELENGTH_END = {'LSS_M' : 4.40707, 'LSS_L' : 2.7669}


class MetisLmLssWaveImpl(BandLmMixin, Detector2rgMixin, DarkImageProcessor, MetisRecipeImpl):
    class InputSet(DarkImageProcessor.InputSet):
        class RawInput(RawInput):
            Item = dataitems.LssWaveRaw

        class PersistenceMapInput(OptionalInputMixin, PersistenceMapInput):
            pass

        class LssTraceInput(SinglePipelineInput):
            Item = dataitems.LssTrace

        raw: RawInput
        wcu_off: WcuOffInput
        #bad_pix_map: BadPixMapInput
        linearity: LinearityInput
        gain_map: GainMapInput
        persistence_map: PersistenceMapInput
        master_dark: MasterDarkInput
        trace_table: LssTraceInput
        laser_table: LaserTableInput

    class ProductSet(PipelineProductSet):
        LssCurve = dataitems.LssCurve
        LssDistSol = dataitems.LssDistSol
        LssWaveGuess = dataitems.LssWaveGuess

    class Qc(QcParameterSet):
        class PolyDeg(QcParameter):
            _name_template = "QC LM LSS WAVE POLYDEG"
            _type = int
            _unit = None
            _default = None
            _description_template = "Degree of the first guess polynomial"
            _comment = None

        class CoeffN(QcParameter):
            _name_template = "QC LM LSS WAVE COEFF{i}"
            _type = float
            _unit = "pixels^(1 - i)"
            _default = None
            _description_template = "{i}-th coefficient of the first guess polynomial"
            _comment = None

        class NLines(QcParameter):
            _name_template = "QC LM LSS WAVE NLINES"
            _type = int
            _unit = "counts"
            _default = None
            _description_template = "Number of detected laser lines; should be constant"

        class LineFwhmAvg(QcParameter):
            _name_template = "QC LM LSS WAVE LINEFWHMAVG"
            _type = float
            _unit = "Å"
            _default = None
            _description_template = "Average of the FWHM of the detected lines (should be widely constant)"
            _comment = None

        class InterorderLevel(QcParameter):
            _name_template = "QC LM LSS WAVE INTORDR LEVEL"
            _type = float
            _unit = "counts"
            _default = None
            _description_template = "Flux level of the interorder background"
            _comment = None

    # TODO - this will be used in lots of places, can probably go somewhere common
    @staticmethod
    def _get_det_number(inputset) -> int:
        """
        Detector number of the raw frames, from their DET<n>.DATA extension names.

        Every frame must have exactly one DET<n>.DATA extension, and all frames the
        same n.

        Raises
        ------
        cpl.core.BadFileFormatError
            If a frame has no DET<n>.DATA extension, or more than one.
        cpl.core.IllegalInputError
            If the frames are from different detectors.
        """
        pattern = re.compile(r'DET(\d+)\.DATA')
        inputset.load_structure()

        dets = []
        for item in inputset.items:
            found = [int(m.group(1)) for name in item.hdus if (m := pattern.fullmatch(name))]
            if len(found) != 1:
                raise cpl.core.BadFileFormatError(
                    f"{item.filename}: expected one DET<n>.DATA extension, found {found}")
            dets.append(found[0])

        # All frames must be from the same detector
        if len(set(dets)) > 1:
            raise cpl.core.IllegalInputError(
                f"All raw frames must be from the same detector, found {dets}")

        if not dets:
            raise cpl.core.BadFileFormatError(
                "No frames found with an extension named 'DET<NUMBER>.DATA'"
            )

        return dets[0]

    def _raw_header(self) -> cpl.core.PropertyList:
        """Primary header of the first raw frame, cached for keyword lookups."""
        if getattr(self, '_header_cache', None) is None:
            self._header_cache = cpl.core.PropertyList.load(
                self.inputset.raw.frameset[0].file, 0,
            )
        return self._header_cache
    
    def _laser_wavelengths(self) -> list[float]:
        """
        Wavelengths of the WCU laser lines expected in the frame, in microns.

        The DRLD states that "the wavelength of each line is known from the settings of
        the QCL", but specifies no input carrying them, so the header is consulted first
        and the recipe parameter serves as the fallback. Simulated data currently
        provides only `ESO SEQ WCU LASER<n> NAME` with no wavelength, so in practice the
        parameter is what is used.
        """
        header = self._raw_header()

        from_header = []
        for laser in range(1, 5):
            for keyword in (f"ESO SEQ WCU LASER{laser} WLEN",
                            f"ESO INS WCU LASER{laser} WLEN"):
                if keyword in header:
                    value = float(header[keyword].value)
                    if value > 0:
                        from_header.append(value)
                    break

        if from_header:
            Msg.info(self.__class__.__qualname__,
                     f"Laser wavelengths from header: {sorted(from_header)} um")
            return sorted(from_header)

        parameter = self.parameters[f"{self.name}.lines.wavelengths"].value
        wavelengths = sorted(float(part) for part in str(parameter).split(',')
                             if part.strip())

        Msg.info(self.__class__.__qualname__,
                 "No laser wavelength keywords in the header; using the "
                 f"{self.name}.lines.wavelengths parameter: {wavelengths} um")
        return wavelengths


    def _solve_parameters(self) -> dict:
        """Collect the line-fitting parameters from the recipe parameter list."""
        name = self.name
        return {
            'degree': (int(self.parameters[f"{name}.solution.degree_dispersion"].value),
                       int(self.parameters[f"{name}.solution.degree_spatial"].value)),
            'n_offsets': int(self.parameters[f"{name}.solution.offsets"].value),
            'match_tolerance':
                float(self.parameters[f"{name}.lines.match_tolerance"].value),
            'smoothing': float(self.parameters[f"{name}.lines.smoothing"].value),
            'min_snr': float(self.parameters[f"{name}.lines.min_snr"].value),
        }

    def _approximate_solution(self,
                             detector: Metis.DetectorNumber,
                             ncol: int) -> np.ndarray:
        """
        Approximate linear dispersion, used to identify lines and as the fallback.

        Derived from the grating setting when the header provides it, otherwise from the
        per-detector coverage the skeleton implementation hardcoded.
        """
        # TODO: Consider a wavelengh guess table input / model by default instead of relying on a parameter?
        width = float(self.parameters[f"{self.name}.dispersion.width"].value)

        header = self._raw_header()
        if 'ESO INS WLEN CEN' in header:
            centre = float(header['ESO INS WLEN CEN'].value)
            # fixme: determine det location from the header, not the hardcoded order
            if detector in [1,3]:
                centre -= 0.5 * width
            else:
                centre += 0.5 * width
            Msg.info(self.__class__.__qualname__,
                        f"DET{detector}: Approximate linear dispersion from grating setting: "
                        f"{centre - width / 2:.4f} to {centre + width / 2:.4f} um")
            
            return linear_solution(centre - width / 2, centre + width / 2, ncol)

        # At the moment I am getting the band like this, but should i be doing some kind of mixin magic
        # Could cause weird errors if the header is missing or has a typo
        ins_mode = header['ESO INS MODE'].value.upper()

        return linear_solution(FALLBACK_WAVELENGTH_START.get(ins_mode, 0),
                               FALLBACK_WAVELENGTH_END.get(ins_mode, 0),
                               ncol)

    
    @staticmethod
    def _wavelength_hdu(wavelength_map: np.ndarray, det: str) -> Hdu:
        """
        Wrap a wavelength map as a product extension.

        The map is in microns and is exactly zero outside the slices. Both are part of
        the product contract: `metis_ifu_rsrf` reads these values as microns and treats
        zero as "no wavelength here".
        """
        return Hdu(create_dummy_header(EXTNAME=det),
                   cpl.core.Image(wavelength_map),
                   name=det)


    def _slit_height(self, traces: list[Trace]) -> list[float]:
        """
        Cross-dispersion extent to extract for each the slit, in pixels.

        Returns
        -------
        list[float]
            One height per trace, in the order given.
        """
        if len(traces) != 1:
            raise ValueError(f"Expected exactly one trace in the trace table, but got "
                             f"{len(trace)}")
        trace = traces[0]
        measured = trace.has_edges

        if not measured:
            raise ValueError(f"Slit edges not measured in the trace table; cannot determine height.")

        else:
            mid = 0.5 * (trace.column_range[0] + trace.column_range[1])
            extent = float(trace.height_at_x(mid)) 
            Msg.info(self.__class__.__qualname__,
                     f"Using the measured trace extent from the trace table")
            # return in a list because it will be input to common functions with IFU 
            # which need to be looping
            return [extent]

    # TODO - change to LSS version
    def _collect_qc(self, output: list[dict]) -> cpl.core.PropertyList:
        """
        Summarise the line measurements into quality control parameters.

        `NLINES` counts identified lines across every slice and detector. `RMS` pools the
        per-slice fit residuals, converted to Angstrom as the DRLD declares. `PEAK CNTS`
        and `LINE WIDTH` are the median amplitude and median fitted width of the
        measured lines.

        A parameter with nothing behind it is omitted from the header rather than filled
        with a placeholder, so `RMS` is absent whenever every slice fell back to the
        approximate model.
        """
        solutions: list[SliceSolution] = [s for out in output for s in out['solutions']]
        identified = [line for out in output for line in out['lines']
                      if line.wavelength is not None]

        n_lines = sum(s.n_identified for s in solutions)

        residuals = [s.rms for s in solutions if s.rms is not None]
        rms = (float(np.sqrt(np.mean(np.square(residuals)))) * MICRON_IN_ANGSTROM
               if residuals else None)

        peak_counts = float(np.median([line.height for line in identified])) \
            if identified else None
        line_width = float(np.median([line.fwhm for line in identified])) \
            if identified else None

        Msg.info(self.__class__.__qualname__, f"QC IFU WAVECAL NLINES = {n_lines}")
        Msg.info(self.__class__.__qualname__, f"QC IFU WAVECAL RMS = {rms}")
        Msg.info(self.__class__.__qualname__, f"QC IFU WAVECAL PEAK CNTS = {peak_counts}")
        Msg.info(self.__class__.__qualname__, f"QC IFU WAVECAL LINE WIDTH = {line_width}")

        if rms is None:
            Msg.warning(self.__class__.__qualname__,
                        "No wavelength solution was fitted from measured lines, so the "
                        "wavelength maps rest on the approximate dispersion model and "
                        "QC RMS is not reported")

        # A value of None means "not determined"; such a parameter is reported but not written.
        return self.collect_qc_parameters(
            self.Qc.CoeffN(None),
            self.Qc.InterorderLevel(None),
            self.Qc.LineFwhmAvg(None),
            self.Qc.NLines(None),
            self.Qc.PolyDeg(None),
        )
    

#   Method for processing
    def process(self) -> set[DataItem]:
        """Create a dummy file (should do something more fancy in the future)"""
        method = self.parameters[f"{self.name}.stacking.method"].value
        wavelengths = self._laser_wavelengths()
        solve_parameters = self._solve_parameters()

        det =  self._get_det_number(self.inputset.raw)

        raw_images = self.inputset.raw.use().load_data(extension=rf'DET{det}.DATA')
        combined_image = combine_images(raw_images, method)
        image = combined_image.as_array()
        image = image.T
        nrow, ncol = image.shape
        
        # The distortion table gives the slice mid-lines and their
        # illuminated extent.
        trace_table = self.inputset.trace_table.load_data(extension='SLIT')
        traces = traces_from_table(trace_table)

        if not traces:
            Msg.warning(self.__class__.__qualname__,
                        f"{det}: the trace table holds no traces, so no "
                        f"wavelength solution can be determined.")
            return {'HDU': self._wavelength_hdu(np.zeros((nrow, ncol)), det),
                    'solutions': [], 'lines': []}

        approximate = self._approximate_solution(det, ncol)
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print(approximate)

        heights = self._slit_height(traces)

        slit_model_table =self.inputset.trace_table.load_data(extension='SLIT_MODEL')
        slit_model = slit_model_from_table(slit_model_table)

        solutions = [
            solve_slice(image, trace,
                        wavelengths=wavelengths,
                        height=height,
                        approximate=approximate,
                        slit_model=slit_model,
                        **solve_parameters)
            for trace, height in zip(traces, heights)
        ]

        fitted = sum(1 for s in solutions if not s.fallback)
        if fitted == 0:
            Msg.warning(self.__class__.__qualname__,
                        f"{det}: no slice yielded a wavelength solution from measured "
                        f"lines; falling back to the approximate linear dispersion for "
                        f"all {len(solutions)} slices")
        else:
            Msg.info(self.__class__.__qualname__,
                     f"{det}: fitted {fitted} of {len(solutions)} slices from "
                     f"measured lines")

        wavelength_map = build_wavelength_map((nrow, ncol), solutions, heights)

        sol = solutions_to_table(solutions)

        output = {
            'HDU': self._wavelength_hdu(wavelength_map, det),
            'TABLE': solutions_to_table(sol),
            'solutions': solutions,
            'lines': [line for s in solutions for line in s.lines],
        }
        
        primary_header = cpl.core.PropertyList()
        #primary_header.append(self._collect_qc(output))

        table = create_dummy_table()

        lm_lss_curve_header = create_dummy_header()
        lm_lss_dist_sol_hdr = create_dummy_header()        

        return {
            # TODO - no apparent IFU equivalent
            self.ProductSet.LssCurve(
                copy.deepcopy(primary_header),
                Hdu(lm_lss_curve_header, table, name='TABLE')
            ),
            # TODO - no apparent IFU equivalent
            self.ProductSet.LssDistSol(
                copy.deepcopy(primary_header),
                Hdu(lm_lss_dist_sol_hdr, table, name='TABLE')
            ),
            self.ProductSet.LssWaveGuess(
                copy.deepcopy(primary_header),
                Hdu(primary_header, output['TABLE'], name='TABLE')
            ),
        }


# =========================================================================================
#    MAIN PART
# =========================================================================================


# Define recipe main function as a class which inherits from
# the PyCPL class cpl.ui.PyRecipe
class MetisLmLssWave(Recipe):
    # The information about the recipe needs to be set. The base class
    # cpl.ui.PyRecipe provides the class variables to be set.
    # The recipe name must be unique, because it is this name which is
    # used to identify a particular recipe among all installed recipes.
    # The name of the python source file where this class is defined
    # is not at all used in this context.
    _name: str = "metis_lm_lss_wave"
    _version: str = "0.1"
    _author: str = "Wolfgang Kausch, A*"
    _email: str = "wolfgang.kausch@uibk.ac.at"
    _copyright: str = "GPL-3.0-or-later"
    _synopsis: str = "First guess of the wavelength solution based on WCU laser reference"
    _description: str = (
        "Fits a first guess of the wavelength solution to long-slit spectra of the WCU "
        "laser sources, together with the distortion solution and the line curvature."
    )

    _matched_keywords: frozenset[str] = frozenset({'DET.DIT', 'DET.NDIT', 'DRS.SLIT'})
    _algorithm = """Fancy algorithm description follows ***TBD***"""

    # ++++++++++++++++++ Define parameters ++++++++++++++++++
    # Only dummy values for the time being!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    # TODO: Implement real parameters
    # Define the parameters as required by the recipe. Again, this is needed by `pyesorex`.
    parameters = ParameterList([
        ParameterEnum(
            name=f"{_name}.stacking.method",
            context=_name,
            description="Name of the method used to combine the input images",
            default="average",
            alternatives=("average", "median", "sigclip"),
        ),
        ParameterValue(
            name=f"{_name}.lines.wavelengths",
            context=_name,
            description="Comma-separated wavelengths of the expected WCU laser lines, "
                        "in microns. Used only when the frame header carries no laser "
                        "wavelength keywords. Defaults to the three METIS WCU lasers, "
                        "the middle one being the tuneable QCL",
            default="4.7, 4.71, 4.72, 4.73, 4.74, 4.75, 4.76",
        ),
        ParameterValue(
            name=f"{_name}.lines.match_tolerance",
            context=_name,
            description="Largest wavelength difference, in microns, allowed when "
                        "matching a measured line to an expected laser wavelength",
            default=0.004,
        ),
        ParameterValue(
            name=f"{_name}.lines.smoothing",
            context=_name,
            description="Standard deviation, in pixels, of the Gaussian smoothing "
                        "applied before line detection. Larger values reach fainter "
                        "lines at the cost of blending close ones",
            default=0.1,
        ),
        ParameterValue(
            name=f"{_name}.lines.min_snr",
            context=_name,
            description="Minimum line peak height in units of the noise standard "
                        "deviation. Zero disables the test",
            default=5.0,
        ),
        ParameterRange(
            name=f"{_name}.solution.degree_dispersion",
            context=_name,
            description="Polynomial degree of the wavelength solution along the "
                        "dispersion direction. Reduced automatically when too few "
                        "distinct wavelengths are identified to constrain it",
            default=2,
            min=1,
            max=5,
        ),
        ParameterRange(
            name=f"{_name}.solution.degree_spatial",
            context=_name,
            description="Polynomial degree of the wavelength solution across the slice. "
                        "A degree of 1 captures a linear line tilt",
            default=1,
            min=0,
            max=2,
        ),
        ParameterRange(
            name=f"{_name}.solution.offsets",
            context=_name,
            description="Number of cross-dispersion positions at which each slice is "
                        "sampled. Limits the achievable spatial degree to one less",
            default=3,
            min=1,
            max=25,
        ),
        ParameterRange(
            name=f"{_name}.slices.fill_factor",
            context=_name,
            description="Illuminated fraction of the spacing between neighbouring "
                        "slices. Only used as a fallback, for distortion tables written "
                        "before the measured slice edges were added to them; where those "
                        "edges are present the extent is read from the table instead. "
                        "The default reproduces the 114 pixel slice height of the METIS "
                        "IFU simulated data",
            default=0.9,
            min=0.1,
            max=1.0,
        ),
        ParameterRange(
            name=f"{_name}.slices.broadening",
            context=_name,
            description="Fraction by which to widen the measured slice extent when "
                        "painting the wavelength map. The measurement is a width at half "
                        "maximum, so the slice still carries signal beyond it, and a "
                        "pixel with no wavelength is one metis_ifu_rsrf cannot use. "
                        "Capped at the distance to the neighbouring slice. Ignored where "
                        "the extent came from slices.fill_factor instead",
            default=0.05,
            min=0.0,
            max=1.0,
        ),
        ParameterValue(
            name=f"{_name}.dispersion.width",
            context=_name,
            description="Instantaneous wavelength coverage of one detector, in microns, "
                        "used with the grating central wavelength to build the "
                        "approximate dispersion model",
            default=0.036,
        ),
    ])
    # Only dummy values for the time being!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    # ++++++++++++++++++ Finalisation ++++++++++++++++++
    Impl = MetisLmLssWaveImpl

