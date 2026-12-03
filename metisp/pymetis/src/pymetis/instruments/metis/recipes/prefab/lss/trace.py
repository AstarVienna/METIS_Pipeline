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
import re
import numpy as np

import cpl
from cpl.core import Msg

from pymetis.drl.combine import combine_images
from pymetis.drl.trace import (measure_trace_edges, trace, traces_to_table,
                               collect_trace_parameters,
                               slit_positions_from_edge_traces)
from pymetis.drl.trace_model import Trace
from pymetis.drl.slit_model import fit_slit_model, slit_model_to_table, SlitModel


from pymetis.engine.dataitems import DataItem, Hdu, PipelineProductSet
from pymetis.engine.qc import QcParameterSet
from pymetis.engine.core.functions.dummy import create_dummy_header

from pymetis.instruments.metis.dataitems.lss.trace import (LssTrace, LssTraceFlatImage, LssTracePinhImage,
                                                           LssTracePinhTable)
from pymetis.instruments.metis.inputs import (RawInput, PersistenceMapInput, OptionalInputMixin,
                                              GainMapInput, LinearityInput, BadPixMapInput, MasterDarkInput)
from pymetis.instruments.metis.recipes.base import MetisRecipeImpl
from pymetis.instruments.metis.recipes.prefab import DarkImageProcessor
from pymetis.instruments.metis import qc
from pymetis.instruments.metis import dataitems


class MetisLssTraceImpl(DarkImageProcessor, MetisRecipeImpl):
    class InputSet(DarkImageProcessor.InputSet):
        class RawInput(RawInput):
            Item = dataitems.LssRsrfRaw

        class PinhRawInput(RawInput):
            Item = dataitems.LssRsrfPinholeRaw

        class LmRsrfWcuOffInput(RawInput):
            Item = dataitems.WcuOffRaw

        class BadPixMapInput(OptionalInputMixin, BadPixMapInput):
            pass

        class LinearityInput(OptionalInputMixin, LinearityInput):
            pass

        class GainMapInput(OptionalInputMixin, GainMapInput):
            pass

        class PersistenceMapInput(OptionalInputMixin, PersistenceMapInput):
            pass

        class MasterDarkInput(OptionalInputMixin, MasterDarkInput):
            pass

        # TODO - not confident about approach to inputing the data
        raw: RawInput
        pinh_raw: PinhRawInput
        lm_rsrf_wcu_off: LmRsrfWcuOffInput
        bad_pix_map: BadPixMapInput
        linearity: LinearityInput
        gain_map: GainMapInput
        persistence_map: PersistenceMapInput
        master_dark: MasterDarkInput


    class ProductSet(PipelineProductSet):
        TraceTable = LssTrace
        FlatImage = LssTraceFlatImage
        PinhImage = LssTracePinhImage
        PinhTable = LssTracePinhTable


    class Qc(QcParameterSet):
        LPolyDeg = qc.trace.QcLssTraceLPolyDeg
        RPolyDeg = qc.trace.QcLssTraceRPolyDeg
        LCoeff = qc.trace.QcLssTraceLCoeff
        RCoeff = qc.trace.QcLssTraceRCoeff
        InterorderLevel = qc.trace.QcLssTraceInterorderLevel

    def _collect_sigclip_params(self, frame_type: str) -> dict:
        """
        Collect the sigma-clipping stacking parameters for a given frame type (flat or pinh).
        Formats them into a dictionary that can be used as the kwargs in combine_image

        Parameters
        ----------
        frame_type : str
            Frame type whose stacking parameters to read, either 'flat' or 'pinh'.
        """
        name = self.name
        return {
            'kappalow': float(self.parameters[f"{name}.stacking_{frame_type}.kappalow"].value),
            'kappahigh': float(self.parameters[f"{name}.stacking_{frame_type}.kappahigh"].value),
            'keepfrac': float(self.parameters[f"{name}.stacking_{frame_type}.keepfrac"].value),
            'mode': str(self.parameters[f"{name}.stacking_{frame_type}.collapse_mode"].value).upper(),
        }


    def _collect_qc(self, table, degree) -> cpl.core.PropertyList:
        """
        Collect quality control parameters describing the fitted trace polynomials.

        Records the polynomial degree and the coefficients of the leftmost and
        rightmost traces on the detector. The leftmost trace (minimum ``trace_nb``)
        and rightmost trace (maximum ``trace_nb``).

        Parameters
        ----------
        table : cpl.core.Table
            Trace table as produced by ``traces_to_table``. Must contain columns
            ``trace_nb`` and ``pos``.
        degree : int
            Polynomial degree of the trace fits, used to populate ``LPolyDeg``
            and ``RPolyDeg``. The ``pos`` column is expected to hold ``degree + 1``
            coefficients per row, low-order first.

        Returns
        -------
        cpl.core.PropertyList
            A property list containing all collected QC parameters, suitable for
            appending to a product header.
        """
        out = cpl.core.PropertyList()

        # TODO - I'm taking this directly from the user input, is this alright?
        out.append(self.collect_qc_parameters(self.Qc.RPolyDeg(degree)))
        out.append(self.collect_qc_parameters(self.Qc.LPolyDeg(degree)))

        # TODO verify that this is indeed the correct right and left and this is the way to determine this
        #r_index = table.get_column_maxpos('trace_nb')
        #l_index = table.get_column_minpos('trace_nb')

        ## TODO - should double check that each order should be saved
        #for order, value in enumerate(table.column_array('pos')[0][r_index]):
        #    rcoeff_cls = self.Qc._specialized_item('RCoeff', self.Qc.RCoeff, order=order)
        #    out.append(self.collect_qc_parameters(rcoeff_cls(value)))

        #for order, value in enumerate(table.column_array('pos')[0][l_index]):
        #    lcoeff_cls = self.Qc._specialized_item('LCoeff', self.Qc.LCoeff, order=order)
        #    out.append(self.collect_qc_parameters(lcoeff_cls(value)))

        # TODO check if there is an existing function to do this
        # TODO - also not sure what this would be if this doesnt use pinh frames
        #self.collect_qc_parameters(self.Qc.InterorderLevel(trace_parameters))
        return out

    def _process_raw_frames(self, raw_images: cpl.core.ImageList, 
                            stacking_method: str, 
                            frame_type: str) -> cpl.core.Image:
        """
        Combine the raw frames of one frame type into a single image.

        Parameters
        ----------
        raw_images : cpl.core.ImageList
            The raw frames to combine.
        stacking_method : str
            Combination method passed on to `combine_images`. For ``"sigclip"``
            the clipping parameters are read from the recipe parameters
            ``<recipe>.stacking_<frame_type>.*`` (`_collect_sigclip_params`); other
            methods take no extra parameters.
        frame_type : str
            Frame type of `raw_images`, e.g. ``"pinh"`` or ``"flat"``. Only used to look up
            the sigma-clipping parameters.

        Returns
        -------
        The combined image, as returned by `combine_images`.
        """
        sigclip_kwargs = self._collect_sigclip_params(frame_type) if stacking_method == "sigclip" else {}
        combined_image = combine_images(raw_images, stacking_method, **sigclip_kwargs)

        return combined_image


    def _find_traces(self, combined_image: cpl.core.Image, 
                     trace_parameters: dict) -> tuple[np.ndarray, list[Trace]]: 
        """
        Detect the traces in the combined image.

        The image is transposed before tracing, so that the dispersion direction
        runs along x (columns) as `trace` expects.

        Parameters
        ----------
        combined_image : cpl.core.Image
            The combined frame (`_process_raw_frames`).
        trace_parameters : dict
            Keyword arguments for `trace`.

        Returns
        -------
        trace_image : np.ndarray
            The transposed image the traces were detected in. Trace coordinates
            refer to this array, not to the original detector orientation.
        traces : list[Trace]
            The detected traces.

        Raises
        ------
        cpl.core.DataNotFoundError
            If no traces are found: the frames have no usable illumination, or
            ``<recipe>.trace.noise`` / ``<recipe>.trace.min_cluster`` do not
            match the signal level and detector size.
        """
        trace_image = combined_image.as_array()
        # Rotating the image to detect traces along correct axis
        trace_image = trace_image.T
        # CPL and HDRL have no order tracing, so the fitting is done in numpy
        traces = trace(trace_image, **trace_parameters)

        if not traces:
            raise cpl.core.DataNotFoundError(
                f"No traces found. Either the raw "
                f"frames carry no usable illumination, or the tracing parameters do not fit "
                f"them: check {self.name}.trace.noise (the absolute threshold above the "
                f"local background) and {self.name}.trace.min_cluster against the actual "
                f"signal level and the detector size."
            )
        return trace_image, traces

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


    def _measure_slit_edges(self, det: int, trace_parameters: dict) -> tuple[Trace, Trace, Trace]:
        """
        Measure the illuminated edges of the slit from the flat-field frames.

        The raw flats are combined into a master flat (`_process_raw_frames`, with
        ``<recipe>.stacking_flat.method``), in which the PyReduce-based trace finder
        (`_find_traces`) should detect exactly two traces, one along each slit
        edge, about 5 pixels inside the true edge. `measure_trace_edges` then
        locates the true edge of each: the bottom edge of the lower trace and the top 
        edge of the upper one.

        In debug mode the master flat is kept in `self.combined_flat` for saving.

        Parameters
        ----------
        det : int
            Detector number; the flats are read from the ``DET<det>.DATA``
            extension.
        trace_parameters : dict
            Keyword arguments for `trace`.

        Returns
        -------
        bottom_edge : Trace
            The lower slit edge, as a trace whose `pos` is the edge.
        top_edge : Trace
            The upper slit edge, likewise.
        slit : Trace
            The slit as one trace: `bottom` / `top` are the two edges, `pos` the
            line halfway between them, and `height` the edge separation at the
            middle of the column range.

        All three share the column range covered by both edge traces.
        """
        degree = trace_parameters['degree']

        # Process the flat continuum images to find edges of slit
        flat_raw_images = self.inputset.raw.use().load_data(extension=rf'DET{det}.DATA')
        flat_method = self.parameters[f"{self.name}.stacking_flat.method"].value
        flat_combined_image = self._process_raw_frames(
            flat_raw_images, 
            flat_method,
            'flat'
         )

        # Storing this image for saving, only if recipe run in debug mode
        if Msg.get_config()['level'] == Msg.SeverityLevel.DEBUG:
            self.combined_flat = flat_combined_image

        flat_trace_image, flat_traces = self._find_traces(flat_combined_image, 
                                                          trace_parameters)

        if len(flat_traces) != 2:
            raise cpl.core.IllegalInputError(
                f"Expected the flat to give two traces (the bottom and top slit edges), "
                f"found {len(flat_traces)}")

        # Slit edges: the outer half-maximum crossing of each flat edge trace
        bottom_edge, top_edge = sorted(flat_traces, key=lambda t: t.m)   # m counts from the bottom
        measure_trace_edges(flat_trace_image, [bottom_edge, top_edge],
                            degree=degree, require_both=False)
        
        if bottom_edge.bottom is None or top_edge.top is None:
            raise cpl.core.DataNotFoundError("Could not measure the slit edges on the flat")

        start = max(bottom_edge.column_range[0], top_edge.column_range[0])
        end = min(bottom_edge.column_range[1], top_edge.column_range[1])
        bottom_edge = Trace(m=bottom_edge.m, pos=bottom_edge.bottom, column_range=(start, end))
        top_edge = Trace(m=top_edge.m, pos=top_edge.top, column_range=(start, end))

        # The slit as one trace: `bottom`/`top` are its edges (the half-maximum points, as
        # for every Trace), `pos` the line halfway between them
        slit = Trace(m=0, pos=0.5 * (bottom_edge.pos + top_edge.pos), column_range=(start, end),
                     bottom=bottom_edge.pos, top=top_edge.pos)
        slit.height = float(slit.height_at_x(0.5 * (start + end - 1)))
        Msg.info(self.__class__.__qualname__, f"Slit height {slit.height:.2f} px at the centre")

        return bottom_edge, top_edge, slit
        

    def _measure_slit_model(self, 
                            det: int, 
                            trace_parameters: dict, 
                            bottom_edge: Trace, 
                            top_edge: Trace) -> SlitModel:
        """
        Fit the slit model y = f(x, s) from the combined pinhole frames.

        The raw pinhole frames, with the pinhole grid shifted between exposures so
        that together they cover the whole slit, are combined
        (`_process_raw_frames`, with ``<recipe>.stacking_pinh.method``) and traced
        (`_find_traces`), giving a polynomial y = f(x) for each pinhole. The first
        and last traces are slit-edge detections, not pinholes, and are dropped.

        Each pinhole's slit position s is found from the measured slit edges
        (`slit_positions_from_edge_traces`): s = 0 on the bottom edge, s = 1 on the
        top edge. The slit model is one 2D fit of y = f(x, s) to all pinhole traces
        (`fit_slit_model`), so the trace shape may change across the slit. At the moment
        there is no weighting or rejection of any trace if the fit isnt good. I have 
        tried to keep this first version as simple as possible.

        In debug mode the combined pinhole image is kept in `self.combined_pinh`
        for saving.

        Parameters
        ----------
        det : int
            Detector number; the frames are read from the ``DET<det>.DATA``
            extension.
        trace_parameters : dict
            Keyword arguments for `trace` (``<recipe>.trace.*``); its ``degree`` is
            also the degree in x of the edge fits and the slit model.
        bottom_edge, top_edge : Trace
            The slit edges (`_measure_slit_edges`).

        Returns
        -------
        slit_model : SlitModel
            The fitted y = f(x, s); its degree in s is ``<recipe>.slit.degree``,
            capped at the number of pinholes - 1.
        """
        degree = trace_parameters['degree']

        # Process the pinhole images to fit y = f(x,s)
        pinh_raw_images = self.inputset.pinh_raw.use().load_data(extension=rf'DET{det}.DATA')
        pinh_method = self.parameters[f"{self.name}.stacking_pinh.method"].value
        pinh_combined_image = self._process_raw_frames(
            pinh_raw_images, pinh_method, 'pinh')

        # Storing this image for saving, only if recipe run in debug mode
        if Msg.get_config()['level'] == Msg.SeverityLevel.DEBUG:
            self.combined_pinh = pinh_combined_image

        pinh_trace_image, pinh_traces = self._find_traces(pinh_combined_image, 
                                                          trace_parameters)

        # Remove the first and last element, as these are detections of the slit edge and not pinholes
        # Output of _find_traces will have them ordered by 'm', so indexing like this is fine
        pinh_traces = pinh_traces[1:-1]

        measure_trace_edges(pinh_trace_image, pinh_traces,
                            degree=degree)
    
        # Slit position of each source: s = 0 on the bottom edge, s = 1 on the top edge
        s = slit_positions_from_edge_traces(pinh_traces, bottom_edge, top_edge)
        if np.any((s < 0) | (s > 1)):
            Msg.warning(self.__class__.__qualname__,
                        f"Some point sources lie outside the slit edges: s = {np.round(s, 3)}")
        Msg.info(self.__class__.__qualname__,
                 f"{len(s)} point sources at s = {np.round(s, 3)}. ")

        slit_model, residuals = fit_slit_model(
            pinh_traces, list(s),
            degree_x=degree,
            degree_s=int(self.parameters[f"{self.name}.slit.degree"].value), # could move this into trace parameters, but would break IFU at the mo
        )

        kept = [k for k in range(len(pinh_traces)) if k not in slit_model.rejected]
        slit_rms = float(np.sqrt(np.mean(np.asarray(residuals)[kept] ** 2)))
        if slit_model.rejected:
            Msg.warning(self.__class__.__qualname__,
                        f"Rejected point-source traces {slit_model.rejected} from the slit model")
        Msg.info(self.__class__.__qualname__, f"Slit model rms = {slit_rms:.3f} px")

        # Storing pinhole traces as table for saving, only if recipe run in debug mode
        if Msg.get_config()['level'] == Msg.SeverityLevel.DEBUG:
            # Tables: the pinhole traces with their slit position, and the slit itself
            pinh_table = traces_to_table(pinh_traces, degree)
            pinh_table.new_column('SLIT_POS', cpl.core.Type.DOUBLE)
            for row, value in enumerate(s):
                pinh_table['SLIT_POS', row] = float(value)

            self.pinh_table = pinh_table        

        return slit_model


    def process(self) -> set[DataItem]:
        # Reading detector number from first raw frame
        raw = self.inputset.raw
        det = self._get_det_number(raw)
        trace_parameters = collect_trace_parameters(self.name, self.parameters)
        
        bottom_edge, top_edge, slit = self._measure_slit_edges(det, trace_parameters)
        slit_model = self._measure_slit_model(det, trace_parameters, bottom_edge, top_edge)
    
        # Products - Trace table
        primary_header = create_dummy_header()

        degree = trace_parameters['degree']
        slit_table = traces_to_table([slit], degree)

        product_trace_table = self.ProductSet.TraceTable(
            primary_header,
            Hdu(create_dummy_header(), slit_table, name='SLIT'),
            Hdu(create_dummy_header(), slit_model_to_table(slit_model), name='SLIT_MODEL'),
        )

        products = {product_trace_table}

        # Only returning images if running in DEBUG mode
        # The stacked images are diagnostics only, saved when running at debug level
        if Msg.get_config()['level'] == Msg.SeverityLevel.DEBUG:
            header = create_dummy_header()
            products |= {
                self.ProductSet.FlatImage(create_dummy_header(),
                                          Hdu(header, self.combined_flat, name=rf'DET{det}.DATA')),
                self.ProductSet.PinhImage(create_dummy_header(),
                                          Hdu(header, self.combined_pinh, name=rf'DET{det}.DATA')),
                self.ProductSet.PinhTable(create_dummy_header(),
                                          Hdu(header, self.pinh_table, name=r'TABLE')),

            }
        
        return products



