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

from pymetis.engine.recipes import Recipe
from pymetis.engine.core.parameter import (ParameterList, ParameterEnum, 
                                        ParameterRange, ParameterValue)

from pymetis.instruments.metis.mixins import BandLmMixin, Detector2rgMixin
from pymetis.instruments.metis.recipes.prefab.lss.trace import MetisLssTraceImpl


class MetisLmLssTraceImpl(BandLmMixin, Detector2rgMixin, MetisLssTraceImpl):
    class InputSet(MetisLssTraceImpl.InputSet):
        pass

    class ProductSet(MetisLssTraceImpl.ProductSet):
        pass

    class QcParameterSet(MetisLssTraceImpl.Qc):
        pass

class MetisLmLssTrace(Recipe):
    # The information about the recipe needs to be set. The base class
    # cpl.ui.PyRecipe provides the class variables to be set.
    # The recipe name must be unique, because it is this name which is
    # used to identify a particular recipe among all installed recipes.
    # The name of the python source file where this class is defined
    # is not at all used in this context.
    _name: str = "metis_lm_lss_trace"
    _version: str = "0.1"
    _author: str = "Wolfgang Kausch, A*"
    _email: str = "wolfgang.kausch@uibk.ac.at"
    _copyright: str = "GPL-3.0-or-later"
    _synopsis: str = "Detection of LM order location on the 2RG detector"
    _description: str = (
        "Accepts two types of raw frame input. The first are flat continuum"
        " illumination, which is used to detect the edges of the slit on the detector."
        " The second type of frame are the pinhole grid with continuum illumination,"
        " which are used to measure trace positions as a function of slit position."
        " The raw pinhole frames are shifted, so that pinhole illumination appears across"
        " most of the slit, rather than just the centre. Traces are detected for each pinhole"
        " following the PyReduce algorithm. The same algorithm also detects the edges"
        " of the flat continuum frame, but offset by approximately 5 pixels. The true"
        " edges of the slit saved by this recipe are found by measuring the edges of"
        " the offset traces found in the flat frame. The final output of the"
        " recipe is one table with two extensions. The first extension is the"
        " trace model describing the shape of the slit illumination on the detector,"
        " derived from the flat frame. The second extension is the trace model"
        " derived from the pinhole grid frame." \

    )

    _matched_keywords: frozenset[str] = frozenset({'DET.DIT', 'DET.NDIT', 'DRS.SLIT'})
    _algorithm = """Stack the continuum-illuminated raw exposures.
    Measure the approximate slit edges by fitting the adapted Pyreduce algorithm which is as follows:
    
    Estimate the local background by smoothing along the cross-dispersion direction
    and threshold against it, to separate illuminated from inter-slice pixels.
    Discard the detector borders, then close gaps and remove specks morphologically.
    Label connected components and discard those too small or too narrow to constrain
    a fit, then merge the clusters that belong to the same slice.
    Fit a polynomial mid-line and top/bottom edge polynomials to each surviving cluster
    and tabulate their coefficients together with the valid column range.

    Precise slit edges are taken as the top and bottom edge polynomials for the top and bottom
    approximate slit edges respectively.

    Stack the pinhole grid continuum illuminated frames. Measure the pinhole traces within the
    slit using the same adapted PyReduce algorithm as described above. 

    For each pinhole trace, calculate its position across the slit, s, where 
    0 < s < 1. s=0 and s=1 is determined from the measured slit edges, found from the 
    flat continuum illumination. S, is the median of all slit positions calculated for
    every x pixel accros the pinhole trace polynomial.

    Fit a model of y = sum b_kj u^k s^j, u = (x - x0) / xs in -1..1 to points evaluated 
    for each pixel column with each measured pinhole trace polynomial. The pixel column 
    coordinates are rescaled from -1 to 1 in order to aide the fitting, which is done with 
    cpl.core.Polynomial.fit.
    """

    # ++++++++++++++++++ Define parameters ++++++++++++++++++
    parameters = ParameterList([
        ParameterEnum(
            name=f"{_name}.stacking_flat.method",
            context=_name,
            description="Name of the method used to combine the input flat images",
            default="average",
            alternatives=("average", "median", "sigclip"),
        ),

        ParameterValue(
            name=f"{_name}.stacking_flat.kappalow",
            context=_name,
            description="Kappa-factor for the lower clipping threshold, used only if "
                        "stacking_flat.method is 'sigclip'. kappalow + kappahigh must be positive",
            default=3.0,
        ),

        ParameterValue(
            name=f"{_name}.stacking_flat.kappahigh",
            context=_name,
            description="Kappa-factor for the upper clipping threshold, used only if "
                        "stacking_flat.method is 'sigclip'. kappalow + kappahigh must be positive",
            default=3.0,
        ),

        ParameterRange(
            name=f"{_name}.stacking_flat.keepfrac",
            context=_name,
            description="Minimum fraction of values to keep per pixel, used only if "
                        "stacking_flat.method is 'sigclip'. Must satisfy 0 < keepfrac <= 1; "
                        "1 disables clipping",
            default=0.5,
            min=0.0,
            max=1.0,
        ),

        ParameterEnum(
            name=f"{_name}.stacking_flat.collapse_mode",
            context=_name,
            description="Centre of the sigma-clipping acceptance range, used only if "
                        "stacking_flat.method is 'sigclip': 'mean' or 'median'",
            default="median",
            alternatives=("mean", "median"),
        ),

        ParameterEnum(
            name=f"{_name}.stacking_pinh.method",
            context=_name,
            description="Name of the method used to combine the input pinhole images",
            default="average",
            alternatives=("average", "sigclip"),
        ),

        ParameterValue(
            name=f"{_name}.stacking_pinh.kappalow",
            context=_name,
            description="Kappa-factor for the lower clipping threshold, used only if "
                        "stacking_pinh.method is 'sigclip'. kappalow + kappahigh must be positive",
            default=3.0,
        ),

        ParameterValue(
            name=f"{_name}.stacking_pinh.kappahigh",
            context=_name,
            description="Kappa-factor for the upper clipping threshold, used only if "
                        "stacking_pinh.method is 'sigclip'. kappalow + kappahigh must be positive",
            default=3.0,
        ),

        ParameterRange(
            name=f"{_name}.stacking_pinh.keepfrac",
            context=_name,
            description="Minimum fraction of values to keep per pixel, used only if "
                        "stacking_pinh.method is 'sigclip'. Must satisfy 0 < keepfrac <= 1; "
                        "1 disables clipping",
            default=0.5,
            min=0.0,
            max=1.0,
        ),

        ParameterEnum(
            name=f"{_name}.stacking_pinh.collapse_mode",
            context=_name,
            description="Centre of the sigma-clipping acceptance range, used only if "
                        "stacking_pinh.method is 'sigclip': 'mean' or 'median'",
            default="median",
            alternatives=("mean", "median"),
        ),

        ParameterRange(
            name=f"{_name}.trace.degree",
            context=_name,
            description="Polynomial degree of the fit to each slice",
            default=4,
            min=1, # TODO what are the correct ranges to use - copied from IFU atm
            max=5,
        ),

        # TODO max_error - in pyreduce but not pipeline - any reason?
        # TODO closing shape - same as above
        # TODO opening shape- same as above above

        ParameterValue(
            name=f"{_name}.trace.degree_before_merge",
            context=_name,
            description="Polynomial degree used while rating candidate merges, where "
                        "the fits are still poorly constrained. An integer, or 'best' "
                        "to choose one per cluster",
            default="best",
        ),

        ParameterRange(
            name=f"{_name}.trace.auto_merge_threshold",
            context=_name,
            description="Overlap rating at or above which two clusters are merged "
                        "into one slice. 1 disables merging",
            default=0.9,
            min=0.0,
            max=1.0,
        ),

        ParameterRange(
            name=f"{_name}.trace.merge_min_threshold",
            context=_name,
            description="Overlap rating below which a pair of clusters is not "
                        "considered for merging",
            default=0.01,
            min=0.0,
            max=1.0,
        ),

        ParameterValue(
            name=f"{_name}.trace.sigma",
            context=_name,
            description="If positive, split clusters that deviate from the common "
                        "trace shape by more than this many standard deviations",
            default=0.0,
        ),

        ParameterValue(
            name=f"{_name}.trace.filter_x",
            context=_name,
            description="Smoothing width along the dispersion direction, applied "
                        "before thresholding. 0 disables it",
            default=0,
        ),

        ParameterValue(
            name=f"{_name}.trace.filter_y",
            context=_name,
            description="Smoothing width along the cross-dispersion direction, "
                        "used to estimate the local background",
            default=20,
        ),

        ParameterEnum(
            name=f"{_name}.trace.filter_type",
            context=_name,
            description="Smoothing kernel used to estimate the local background. "
                        "'whittaker' preserves edges best, 'boxcar' is cheapest",
            default="boxcar",
            alternatives=("boxcar", "gaussian", "whittaker"),
        ),

        ParameterValue(
            name=f"{_name}.trace.min_cluster",
            context=_name,
            description="Smallest acceptable cluster of illuminated pixels, in pixels",
            default=100,
        ),

        ParameterRange(
            name=f"{_name}.trace.min_width",
            context=_name,
            description="Smallest acceptable cluster extent along the dispersion "
                        "direction, as a fraction of the detector width. "
                        "0 disables the check",
            default=0.0,
            min=0.0,
            max=1.0,
        ),

        ParameterValue(
            name=f"{_name}.trace.noise",
            context=_name,
            description="Absolute detection threshold above the local background",
            default=120.0,
        ),

        ParameterValue(
            name=f"{_name}.trace.noise_relative",
            context=_name,
            description="Detection threshold as a fraction of the local background. "
                        "If this and the absolute threshold are both 0, 0.1% is used",
            default=0.0,
        ),

        ParameterValue(
            name=f"{_name}.trace.border_width",
            context=_name,
            description="Number of pixels to ignore at each detector edge",
            default=6,
        ),

        ParameterRange(
            name=f"{_name}.slit.degree",
            context=_name,
            description="Polynomial degree of the trace coefficients as a function of the "
                        "slit position (the y = f(x, s) slit model)",
            default=2,
            min=0,
            max=4,
        ),
    ])
    # Only dummy values for the time being!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    # ++++++++++++++++++ Finalisation ++++++++++++++++++
    Impl = MetisLmLssTraceImpl

