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
"""

import copy

import cpl
from cpl.core import Msg

from pymetis.drl.noise import estimate_noise_list_new
from pymetis.drl.image import zeros_like
from pymetis.engine.core.parameter import ParameterList, ParameterEnum
from pymetis.engine.dataitems import DataItem, Hdu, PipelineProductSet
from pymetis.engine.qc import QcParameterSet, QcParameter
from pymetis.engine.recipes import Recipe
from pymetis.engine.core.functions.dummy import create_dummy_header

from pymetis.instruments.metis.mixins import BandLmMixin, Detector2rgMixin
from pymetis.instruments.metis.inputs import (RawInput, MasterFlatInput,
                                    OptionalInputMixin, PersistenceMapInput, GainMapInput, LinearityInput)
from pymetis.instruments.metis.recipes.base import MetisRecipeImpl
from pymetis.instruments.metis.recipes.prefab.darkimage import DarkImageProcessor
from pymetis.instruments.metis import dataitems
import numpy as np
from hdrl.core import Image as HdrlImage, ImageList as HdrlImageList
from pymetis.drl.lingain import correct_gain, correct_nonlinearity
from pymetis.engine.core.classes.image import EnhancedImage
from pymetis.instruments.metis.description import Metis
from pymetis.instruments.metis import qc

class MetisLmImgBasicReduceImpl(BandLmMixin, Detector2rgMixin, DarkImageProcessor, MetisRecipeImpl):
    class InputSet(DarkImageProcessor.InputSet):
        """
        The first step of writing a recipe is to define an InputSet: the one-to-one class
        that wraps all the recipe inputs. It encapsulates the entire input and
        - defines which tags to look for, optionally with placeholders like `{det}`, that can be set globally
        - which of the inputs are optional (just set `required = False`)
        - provides a mechanism for verification that the required frames are actually present

        Inputs are twofold:
        - Children of SinglePipelineInput, which expect exactly one frame to be present (or at most one if optional).
            They will warn if multiple frames are found and keep the last one.
        - Children of MultiplePipelineInput, which expect multiple frames with the same tag (usually RAWs).
            Again, the frame set may be empty if `required` is set to False.

        You may instantiate your inputs directly as SinglePipelineInput or MultiplePipelineInput with appropriate tags,
        or use or extend one of the predefined classes (see `pymetis.inputs.common`).

        The input is automatically verified (see the base InputSet class and its Single and Multiple children),
        and an exception is raised whenever something is amiss.
        """

        # This InputSet class derives from `DarkImageProcessor.InputSet`,
        # which in turn inherits from `RawImageProcessor.InputSet`.
        # It already knows that it wants a RawInput and MasterDarkInput class
        # but does not know about the tags yet. So here we define tags for the raw input:
        class RawInput(RawInput):
            Item = dataitems.ImageRaw
            # FIXME (or better, fix the DRLD): SKY is not documented, but it is requested by other recipes.
            #    See https://github.com/AstarVienna/METIS_DRLD/issues/321

        class PersistenceMapInput(OptionalInputMixin, PersistenceMapInput):
            pass

        # Also, one master flat is required. Again, we use a prefabricated class but reset the tags
        class MasterFlatInput(MasterFlatInput):
            Item = dataitems.MasterImgFlat

        raw: RawInput
        persistence_map: PersistenceMapInput
        gain_map: GainMapInput
        linearity: LinearityInput
        master_flat: MasterFlatInput

    class ProductSet(PipelineProductSet):
        BasicReduced = dataitems.BasicReduced

    class Qc(QcParameterSet):
        class Median(QcParameter):
            _name_template = "QC LM IMG MEDIAN"
            _type = float
            _unit = "counts"
            _default = None
            _description_template = "Median level of the LM image"

        class StandardDeviation(QcParameter):
            _name_template = "QC LM IMG STANDARD DEVIATION"
            _type = float
            _unit = "counts"
            _default = None
            _description_template = "Standard deviation of the LM image"

        class Peak(QcParameter):
            _name_template = "QC LM IMG PEAK"
            _type = float
            _unit = "counts"
            _default = None
            _description_template = "Peak value of the LM image"

    def process(self) -> set[DataItem]:
        """
        This is where the magic happens: all business logic of the recipe should be contained within this function.
        You can define extra private functions or use functions from the parent classes:
        for instance, `combine_images` is a helper function that takes a frameset and a method and returns
        a single combined frame that is used throughout the pipeline.
        """
        dark_sci = self.inputset.master_dark.load_data(extension='DET1.SCI') # this is a CplImage for the masterdark counts in electrons
        dark_err = self.inputset.master_dark.load_data(extension='DET1.ERR') # this is a CplImage for the masterdark count error in electrons
        dark_dq = self.inputset.master_dark.load_data(extension='DET1.DQ') # this is a CplImage with the DQ
        dark_hdrl = HdrlImage(dark_sci,dark_err) # this is an HdrlImage

        dark_bpm_bool = cpl.core.Mask((dark_dq.as_array().astype("int32") & ~(1 << 16)).astype(bool)) # this selects all DQ that is not edge
        dark_edge_bool = cpl.core.Mask((dark_dq.as_array().astype("int32") & (1 << 16)).astype(bool)) # this selects the EDGE
        dark_bpm = cpl.core.Mask(dark_bpm_bool) # this is too simple. some pixels are really bad, others can still be used if they are flagged

        dark_hdrl.reject_from_mask(dark_bpm)

        flat_sci = self.inputset.master_flat.load_data(extension='DET1.SCI') # this is a CplImage for the masterflat counts in electrons
        flat_err = self.inputset.master_flat.load_data(extension='DET1.ERR') # this is a CplImage for the masterflat counts in electrons
        flat_dq = self.inputset.master_flat.load_data(extension='DET1.DQ') # this is a CplImage with the DQ
        flat_hdrl = HdrlImage(flat_sci,flat_err) # this is an HdrlImage

        flat_bpm_bool = cpl.core.Mask((flat_dq.as_array().astype("int32") & ~(1 << 16)).astype(bool))
        flat_edge_bool = cpl.core.Mask((flat_dq.as_array().astype("int32") & (1 << 16)).astype(bool))
        flat_bpm = cpl.core.Mask(flat_bpm_bool) # this is too simple. some pixels are really bad, others can still be used

        flat_hdrl.reject_from_mask(flat_bpm)

        gain_table = self.inputset.gain_map.load_data(extension='DET1.SCI')
        gain=gain_table['gain'][0][0] # unpack value from table
        gain_err=gain_table['gain_err'][0][0] # unpack value from table

        self.gain=gain
        self.gain_err=gain_err
        self.read_noise=70. # this needs to be grabbed from somewhere. masterdark might not always be available (in case WCU is used?).
        self.ipc=1. # this needs to be grabbed from METIS description

        linearity_sci = self.inputset.linearity.load_data(extension='DET1.SCI') # this is a CplImageList with polynomial coeffs.
        linearity_err = self.inputset.linearity.load_data(extension='DET1.ERR') # this is a CplImageList with the errors
        linearity_dq = self.inputset.linearity.load_data(extension='DET1.DQ') # this is a CplImageList with the DQ
        linearity_hdrl = HdrlImageList(linearity_sci,linearity_err) # this is an HdrlImageList

        linearity_bpm_bool = cpl.core.Mask((linearity_dq.as_array().astype("int32") & ~(1 << 16)).astype(bool))
        linearity_edge_bool = cpl.core.Mask((linearity_dq.as_array().astype("int32") & (1 << 16)).astype(bool))
        linearity_bpm = cpl.core.Mask(linearity_bpm_bool) # this is too simple. some pixels are really bad, others can still be used

        for lin in linearity_hdrl:
            lin.reject_from_mask(linearity_bpm) # apply BPM of linearity DQ to all linearity components

        raw_images = self.inputset.raw.load_data(extension='DET1.DATA') # this is a CplImageList of raw images

        ndits=[]
        headers=[]
        for i_frame in range(len(raw_images)):
            header = cpl.core.PropertyList.load(self.inputset.raw.frameset[i_frame].file, 0)
            headers.append(header)
            ndits.append(header['ESO DET NDIT'].value)

        ndits=np.array(np.float64(ndits))


        raw_images_hdrl = estimate_noise_list_new(images=raw_images, gain=self.gain, read_noise=self.read_noise, ndits=ndits, ipc=1.)


        # Msg.info(self.__class__.__qualname__, "Limiting fluxes to saturation limit")
        # bpm_sats=[]
        # for i in np.arange(len(raw_images_hdrl)):
        #     raw_images_hdrl[i], bpm_sat = limit_flux_image_hdrl(raw_images_hdrl[i], satlimit=20000)
        #     bpm_sats.append(bpm_sat)

        Msg.info(self.__class__.__qualname__, "Correcting for linearity")
        raw_images_hdrl = correct_nonlinearity(raw_images_hdrl, linearity_hdrl)

        # apply gain
        Msg.info(self.__class__.__qualname__, "Applying gain")
        raw_images_hdrl = correct_gain(raw_images_hdrl, (self.gain, self.gain_err))

        raw_images_hdrl = self.subtract_dark(raw_images_hdrl)

        Msg.info(self.__class__.__qualname__, "Flat fielding")
        raw_images_hdrl.div_image(flat_hdrl)
        #raw_images_hdrl.divide_image(flat_hdrl)
        #raw_images_hdrl = correct_flat(raw_images_hdrl, flat_hdrl)


        #Msg.info(self.__class__.__qualname__, "Pretending to correct crosstalk")

        product_set: set[DataItem] = set()

        for i, raw_image_hdrl in enumerate(raw_images_hdrl):
            output = EnhancedImage.from_hdrl(
                raw_image_hdrl,
                zeros_like(raw_image_hdrl.image, cpl.core.Type.INT),
                prefix='DET1',
            )

        # get hot/cold pixels
            # mask_hot, mask_cold = calculate_outliers(mflat, kappa_low=self.kappa_low, kappa_high=self.kappa_high)
            # qcnbad = mask_hot.count() + mask_cold.count()
            #
            # Msg.info(self.__class__.__qualname__,
            #      f"Updating mask: {qcnbad} outlier pixels masked")
            #
            # output.dq.add(mask_hot, Metis.MaskFlags.HOT)
            # output.dq.add(mask_cold, Metis.MaskFlags.COLD)
            output.dq.add(linearity_edge_bool, Metis.MaskFlags.EDGE)

            output.dq.add(output.rejected(), Metis.MaskFlags.BAD)
            output.reject()

            bad_pixels = output.dq[...]
            # mflat.reject_from_mask(bad_pixels)

        # Msg.info(self.__class__.__qualname__, "Calculating QC parameters")
        #
        # qcrms = mflat.image.get_stdev()
        #
        # medians = []
        # # calculate the stats in each individual raw frame (these are not dark-subtracted)
        # for im in raw_images:
        #     im.reject_from_mask(bad_pixels)
        #     medians.append(im.get_median())
        #
        # medians = np.array(medians)
        #
        # qc = self.collect_qc_parameters(
        #     self.Qc.MFlatRms(qcrms),
        #     self.Qc.MFlatNBadPix(qcnbad),
        #     #self.Qc.FlatMean(qcmean),  #I'm not sure what these are actually supposed to be; DRLD implies per frame, which would mean N of each
        #     #self.Qc.FlatRms(qcnbad),  #TODO
        #     self.Qc.FlatMedianMin(medians.min()),
        #     self.Qc.FlatMedianMax(medians.max()),
        #     self.Qc.FlatMedianRms(medians.std())
        # )
        #
        # # FixMe: At skeleton level the primary header of the first raw serves as the
        # #        extension header, for all three layers
            primary_header = cpl.core.PropertyList.load(self.inputset.raw.frameset[i].file, 0)
            header_image = cpl.core.PropertyList.load(self.inputset.raw.frameset[i].file, 0)
            #header_image.append(qc)
            output.header_image = header_image
            output.header_error = copy.deepcopy(header_image)   # FixMe this is temporary
            output.header_dq = copy.deepcopy(header_image)      # FixMe this is temporary

            # product = self.ProductSet.MasterFlat(primary_header, *output.hdus())




            # frame = self.inputset.raw.frameset[i]
            #
            # Msg.info(self.__class__.__qualname__, f"Processing frame {frame.file}")
            #
            # primary_header = cpl.core.PropertyList.load(frame.file, i)
            #
            # Msg.info(self.__class__.__qualname__, "Pretending to calculate noise")
            #
            # a = copy.deepcopy(image)
            # noise = cpl.core.Image(image)
            # noise.copy_into(image, 0, 0)
            # noise.power(0.5)
            #
            # bmask = cpl.core.Image(a)
            # bmask.copy_into(image, 0, 0)
            # bmask.multiply_scalar(0)
            #
            # Msg.info(self.__class__.__qualname__, "Pretending to calculate bad pixels")
            # Msg.info(self.__class__.__qualname__, "Actually Calculating QC Parameters")
            # Msg.info(self.__class__.__qualname__, "Appending QC Parameters to header")
            #
            # header_reduced = create_dummy_header()
            header_image.append(self.collect_qc_parameters(
                self.Qc.Median(raw_image_hdrl.image.get_median()),
                self.Qc.StandardDeviation(raw_image_hdrl.image.get_stdev()),
                self.Qc.Peak(raw_image_hdrl.image.get_max()),
            ))

            product = self.ProductSet.BasicReduced(
                                create_dummy_header(), *output.hdus(),
            ) # if I use the primary header it crashes, CPL doesnt like the contents of the chop throw
            product_set |= {product}

        return product_set


class MetisLmImgBasicReduce(Recipe):
    """
    Apart from our own recipe implementation, we have to provide the actual recipe for PyEsoRex.
    This is very simple: just the
    - seven required attributes as below
        - copyright may be omitted as it is provided in the base class and probably will remain the same everywhere,
    - list of parameters as required (consult DRL-D for the particular recipe)
    - and finally point to the implementation class, which we have just written
    """
    # Fill in recipe information
    _name: str = "metis_lm_img_basic_reduce"
    _version: str = "0.1"
    _author: str = "Gilles Otten, Chi-Hung Yan, A*, ASIAA"
    _email: str = "chyan@asiaa.sinica.edu.tw"
    _copyright = "GPL-3.0-or-later"
    _synopsis: str = "Basic science image data processing"
    _description: str = (
        "The recipe combines all science input files in the input set-of-frames using\n"
        "the given method. For each input science image the master dark is subtracted,\n"
        "and it is divided by the master flat."
    )

    _matched_keywords: frozenset[str] = frozenset({'DET.DIT', 'DET.NDIT', 'DRS.FILTER'})
    _algorithm = """Remove crosstalk, correct non-linearity
    Analyse and optionally remove masked regions
    Subtract dark, divide by flat
    Remove blank sky pattern"""

    parameters = ParameterList([
        ParameterEnum(
            name=rf"{_name}.stacking.method",
            context=_name,
            description="Name of the method used to combine the input images",
            default="average",
            alternatives=("average", "median"),
        )
    ])

    Impl = MetisLmImgBasicReduceImpl
