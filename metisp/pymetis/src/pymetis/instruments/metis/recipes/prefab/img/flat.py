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

from abc import ABC

from cpl.core import Msg
from typing import Dict, Any, TYPE_CHECKING
import copy
import numpy as np

import hdrl, cpl

from hdrl.core import ImageList as HdrlImageList

from pymetis.drl.lingain import correct_gain, correct_nonlinearity
from pymetis.drl.image import zeros_like
from pymetis.drl.combine import combine_images_hdrl
from pymetis.drl.noise import estimate_noise_list_new, calculate_outliers
from pymetis.engine.core.classes.image import EnhancedImage
from pymetis.engine.qc import QcParameterSet
from pymetis.engine.dataitems import DataItem, PipelineProductSet

from pymetis.instruments.metis.description import Metis
from pymetis.instruments.metis.inputs import (RawInput, OptionalInputMixin,
                                              PersistenceMapInput, GainMapInput, LinearityInput)
from pymetis.instruments.metis.recipes.base import MetisRecipeImpl
from pymetis.instruments.metis.recipes.prefab.darkimage import DarkImageProcessor
from pymetis.instruments.metis import qc
from pymetis.instruments.metis import dataitems

if TYPE_CHECKING:
    from pymetis.engine.recipes.recipe import Recipe


class MetisBaseImgFlatTwilightImpl(DarkImageProcessor, MetisRecipeImpl, ABC):
    class InputSet(DarkImageProcessor.InputSet):
        """
        Base class for Inputs which create twilight flats. Requires a set of raw frames and a master dark.
        """
        class PersistenceMapInput(OptionalInputMixin, PersistenceMapInput):
            pass

        class RawInput(RawInput):
            Item = dataitems.FlatRaw

        persistence_map: PersistenceMapInput
        gain_map: GainMapInput
        linearity: LinearityInput
        raw: RawInput

    class ProductSet(PipelineProductSet):
        MasterFlat = dataitems.MasterImgFlat
        BadPixMap = dataitems.BadPixMap

    class Qc(QcParameterSet):
        MFlatRms = qc.flat.MFlatRms
        MFlatNBadPix = qc.flat.MFlatNBadPix
        FlatMean = qc.flat.FlatMean
        FlatRms = qc.flat.FlatRms
        FlatMedianMin = qc.flat.FlatMedianMin
        FlatMedianMax = qc.flat.FlatMedianMax
        FlatMedianRms = qc.flat.FlatMedianRms
        
    def __init__(self,
                 recipe: 'Recipe',
                 frameset: cpl.ui.FrameSet,
                 settings: Dict[str, Any]) -> None:
        super().__init__(recipe, frameset, settings)
        self.stacking_method = self.parameters[f"{self.name}.stacking.method"].value
        self.kappa_low = self.parameters[f"{self.name}.outliers.kappa_low"].value
        self.kappa_high = self.parameters[f"{self.name}.outliers.kappa_high"].value

    def process(self) -> set[DataItem]:
        """
        Do the actual processing of the images.
        Here, it means loading the input images and a master dark,
        then subtracting the master dark from every flat,
        and finally combining them into a master flat, using the HDRL flat methods.
        """
        # TODO: Detect detector
        # TODO: Lamp

        # target = self.inputset.tag_parameters['target']

        Msg.info(self.__class__.__qualname__, "Loading flat images")

        self.inputset.raw.load_structure()
        raw_images = self.inputset.raw.load_data('DET1.DATA')

        ndits=[]
        headers=[]

        for i_frame in range(len(raw_images)):
            header = cpl.core.PropertyList.load(self.inputset.raw.frameset[i_frame].file, 0)
            headers.append(header)
            ndits.append(header['ESO DET NDIT'].value)

        ndits=np.array(np.float64(ndits))
        self.ndits=ndits

        Msg.info(self.__class__.__qualname__,
                 f"Loading Gain values")

        gain_table = self.inputset.gain_map.load_data(extension='DET1.SCI')
        gain=gain_table['gain'][0][0] # unpack value from table
        gain_err=gain_table['gain_err'][0][0] # unpack value from table

        self.gain=gain
        self.gain_err=gain_err
        self.read_noise=70. # this needs to be grabbed from somewhere. masterdark might not always be available (in case WCU is used?).
        self.ipc=1. # this needs to be grabbed from METIS description

        Msg.info(self.__class__.__qualname__,
                 f"Loading Linearity Map")

        linearity_sci = self.inputset.linearity.load_data(extension='DET1.SCI') # this is a CplImageList with polynomial coeffs.
        linearity_err = self.inputset.linearity.load_data(extension='DET1.ERR') # this is a CplImageList with the errors
        linearity_dq = self.inputset.linearity.load_data(extension='DET1.DQ') # this is a CplImage with the BPM
        linearity_hdrl = HdrlImageList(linearity_sci,linearity_err) # this is an HdrlImageList

        linearity_bpm_bool = cpl.core.Mask((linearity_dq.as_array().astype("int32") & ~(1 << 16)).astype(bool))
        linearity_edge_bool = cpl.core.Mask((linearity_dq.as_array().astype("int32") & (1 << 16)).astype(bool))
        linearity_bpm = cpl.core.Mask(linearity_bpm_bool) # this is too simple. some pixels are really bad, others can still be used

        for lin in linearity_hdrl:
            lin.reject_from_mask(linearity_bpm) # apply BPM of linearity DQ to all linearity components

        # turn the raw images into HDRL ImageList with an initial noise estimate

        raw_images_hdrl = estimate_noise_list_new(images=raw_images, gain=self.gain, read_noise=self.read_noise*self.gain, ndits=self.ndits, ipc=self.ipc)

        for i,_ in enumerate(raw_images_hdrl):
            raw_images_hdrl[i].reject_from_mask(linearity_bpm)

        # correct linearity
        raw_images_hdrl = correct_nonlinearity(raw_images_hdrl, linearity_hdrl)

        # apply gain
        raw_images_hdrl = correct_gain(raw_images_hdrl, (self.gain, self.gain_err))

        #raw_images = self.correct_persistence(raw_images)

        # Subtract the master dark. `subtract_dark` works on the list in place and
        # returns it, so the master flat below is computed from dark-subtracted frames.
        raw_images_hdrl = self.subtract_dark(raw_images_hdrl)

        # FixMe: At skeleton level we just copy the header from the first raw
        primary_header = self.inputset.raw.items[0].primary_header

        # Combine the images in the image list using the image stacking option requested by the user.
        method = self.parameters[f"{self.name}.stacking.method"].value

        # create a static mask that only considers the illuminated portion of the frame
        # set this based on data

        stat_mask = cpl.core.Mask(raw_images_hdrl[0].width, raw_images_hdrl[0].height) # this needs to ignore the outer pixels and anything bad
        stat_mask[800:1200][800:1200] = True # this needs to be changed to the inverse of the BPM mask ?

        # create a method paramter for HDRL

        if(method == "median"):
            collapse = hdrl.func.Collapse.Median()
        elif(method == "average"):
            collapse = hdrl.func.Collapse.Mean()
        else:
            Msg.error(self.__class__.__qualname__,
                      f"Got unknown combination method {method!r}. Stopping right here!")
            raise ValueError(f"Unknown combination method {method!r}")

        # create the hdrl.func.Flat instance
        flat = hdrl.func.Flat(1, 1, hdrl.func.Flat.Mode.FreqLow)

        # compute the master flat with imglist being an hdrl.core.ImageList
        # holding the images to combine into the master flat

        results = flat.compute(raw_images_hdrl, collapse, stat_mask)
        mflat = results.master

        mflat_image=mflat.image.as_array() # grab cpl image, cpl error and bpm mask
        mflat_err=mflat.error.as_array()
        mflat_bpm=mflat.mask

        mflat_image[(linearity_dq.as_array().astype("int32") & (1 << 16)).astype(bool)]=1 # replace EDGE values by unity correction
        mflat_err[(linearity_dq.as_array().astype("int32") & (1 << 16)).astype(bool)]=0 # without error

        mflat_image_cpl=cpl.core.Image(mflat_image) # convert back into cpl image
        mflat_image_cpl.reject_from_mask(mflat_bpm) # reject pixels based on bpm
        mflat_error_cpl=cpl.core.Image(mflat_err)
        mflat_error_cpl.reject_from_mask(mflat_bpm)

        mflat.insert_into(image=mflat_image_cpl, error=mflat_error_cpl,ypos=0,xpos=0) # insert back into hdrl.


        # `mflat` stays the local working copy for the statistics below; `output`
        # carries the data quality layer that is saved with the product.
        output = EnhancedImage.from_hdrl(
            mflat,
            zeros_like(raw_images[0], cpl.core.Type.INT),
            prefix='DET1',
        )

        # flag deviant pixels
        # TODO this needs some more thought; if there's any global gradiants in the flat,
        # a simple RMS could exclude real parts of the flat. For now, simple rms,
        # for later, probably a rejection from the local values
        # also, maybe a coverage value?

        # get hot/cold pixels
        mask_hot, mask_cold = calculate_outliers(mflat, kappa_low=self.kappa_low, kappa_high=self.kappa_high)
        qcnbad = mask_hot.count() + mask_cold.count()

        Msg.info(self.__class__.__qualname__,
                 f"Updating mask: {qcnbad} outlier pixels masked")

        output.dq.add(mask_hot, Metis.MaskFlags.HOT)
        output.dq.add(mask_cold, Metis.MaskFlags.COLD)
        output.dq.add(linearity_edge_bool, Metis.MaskFlags.EDGE)
        # The flat combination may have rejected pixels of its own; record them
        # before `reject` overwrites the scratch masks.
        output.dq.add(output.rejected(), Metis.MaskFlags.BAD)
        output.reject()

        # Reject the same pixels on the local master flat, so that the QC
        # statistics are computed from the valid pixels only.
        bad_pixels = output.dq[...]
        mflat.reject_from_mask(bad_pixels)

        Msg.info(self.__class__.__qualname__, "Calculating QC parameters")

        qcrms = mflat.image.get_stdev()

        medians = []
        # calculate the stats in each individual raw frame (these are not dark-subtracted)
        for im in raw_images:
            im.reject_from_mask(bad_pixels)
            medians.append(im.get_median())

        medians = np.array(medians)

        qc = self.collect_qc_parameters(
            self.Qc.MFlatRms(qcrms),
            self.Qc.MFlatNBadPix(qcnbad),
            #self.Qc.FlatMean(qcmean),  #I'm not sure what these are actually supposed to be; DRLD implies per frame, which would mean N of each
            #self.Qc.FlatRms(qcnbad),  #TODO
            self.Qc.FlatMedianMin(medians.min()),
            self.Qc.FlatMedianMax(medians.max()),
            self.Qc.FlatMedianRms(medians.std())
        )

        # FixMe: At skeleton level the primary header of the first raw serves as the
        #        extension header, for all three layers
        header_image = cpl.core.PropertyList.load(self.inputset.raw.frameset[0].file, 0)
        header_image.append(qc)
        output.header_image = header_image
        output.header_error = copy.deepcopy(header_image)   # FixMe this is temporary
        output.header_dq = copy.deepcopy(header_image)      # FixMe this is temporary

        product = self.ProductSet.MasterFlat(primary_header, *output.hdus())

        return {product}

class MetisBaseImgFlatLampImpl(DarkImageProcessor, MetisRecipeImpl, ABC):
    class InputSet(DarkImageProcessor.InputSet):
        """
        Base class for Inputs which create lamp flats. Requires a set of raw frames and a set of wcu,off frames.
        """
        class PersistenceMapInput(OptionalInputMixin, PersistenceMapInput):
            pass

        class RawInput(RawInput):
            Item = dataitems.FlatRaw

        class WcuOffInput(RawInput):
            """
            WCU_OFF input illuminated by the WCU up-to and including the
            integrating sphere, but no source.
            """
            Item = dataitems.WcuOffRaw
            
        persistence_map: PersistenceMapInput
        gain_map: GainMapInput
        linearity: LinearityInput
        raw: RawInput
        wcuoff: WcuOffInput

    class ProductSet(PipelineProductSet):
        MasterFlat = dataitems.MasterImgFlat
        BadPixMap = dataitems.BadPixMap

    class Qc(QcParameterSet):
        MFlatRms = qc.flat.MFlatRms
        MFlatNBadPix = qc.flat.MFlatNBadPix
        FlatMean = qc.flat.FlatMean
        FlatRms = qc.flat.FlatRms
        FlatMedianMin = qc.flat.FlatMedianMin
        FlatMedianMax = qc.flat.FlatMedianMax
        FlatMedianRms = qc.flat.FlatMedianRms
        
    def __init__(self,
                 recipe: 'Recipe',
                 frameset: cpl.ui.FrameSet,
                 settings: Dict[str, Any]) -> None:
        super().__init__(recipe, frameset, settings)
        self.stacking_method = self.parameters[f"{self.name}.stacking.method"].value
        self.kappa_low = self.parameters[f"{self.name}.outliers.kappa_low"].value
        self.kappa_high = self.parameters[f"{self.name}.outliers.kappa_high"].value

    def process(self) -> set[DataItem]:
        """
        Do the actual processing of the images.
        Here, it means loading the input images wcu,off frames,
        creating an internal dark from the wcu,off frames
        then subtracting the internal dark from every flat,
        and finally combining them into a master flat, using the HDRL flat methods.
        """
        # TODO: Detect detector
        # TODO: Lamp

        # target = self.inputset.tag_parameters['target']

        Msg.info(self.__class__.__qualname__, "Loading flat images")

        self.inputset.raw.load_structure()
        raw_images = self.inputset.raw.load_data('DET1.DATA')

        ndits=[]
        headers=[]

        for i_frame in range(len(raw_images)):
            header = cpl.core.PropertyList.load(self.inputset.raw.frameset[i_frame].file, 0)
            headers.append(header)
            ndits.append(header['ESO DET NDIT'].value)

        ndits=np.array(np.float64(ndits))
        self.ndits=ndits

        Msg.info(self.__class__.__qualname__,
                 f"Loading Gain values")

        gain_table = self.inputset.gain_map.load_data(extension='DET1.SCI')
        gain=gain_table['gain'][0][0] # unpack value from table
        gain_err=gain_table['gain_err'][0][0] # unpack value from table

        self.gain=gain
        self.gain_err=gain_err
        self.read_noise=70. # this needs to be grabbed from somewhere. masterdark might not always be available (in case WCU is used?).
        self.ipc=1. # this needs to be grabbed from METIS description

        Msg.info(self.__class__.__qualname__,
                 f"Loading Linearity Map")

        linearity_sci = self.inputset.linearity.load_data(extension='DET1.SCI') # this is a CplImageList with polynomial coeffs.
        linearity_err = self.inputset.linearity.load_data(extension='DET1.ERR') # this is a CplImageList with the errors
        linearity_dq = self.inputset.linearity.load_data(extension='DET1.DQ') # this is a CplImage with the BPM
        linearity_hdrl = HdrlImageList(linearity_sci,linearity_err) # this is an HdrlImageList

        linearity_bpm_bool = cpl.core.Mask((linearity_dq.as_array().astype("int32") & ~(1 << 16)).astype(bool))
        linearity_edge_bool = cpl.core.Mask((linearity_dq.as_array().astype("int32") & (1 << 16)).astype(bool))
        linearity_bpm = cpl.core.Mask(linearity_bpm_bool) # this is too simple. some pixels are really bad, others can still be used

        for lin in linearity_hdrl:
            lin.reject_from_mask(linearity_bpm) # apply BPM of linearity DQ to all linearity components

        Msg.info(self.__class__.__qualname__, "Loading wcu,off images")


        raw_images_hdrl = estimate_noise_list_new(images=raw_images, gain=self.gain, read_noise=self.read_noise*self.gain, ndits=self.ndits, ipc=self.ipc)

        for i,_ in enumerate(raw_images_hdrl):
            raw_images_hdrl[i].reject_from_mask(linearity_bpm)

        # correct linearity
        raw_images_hdrl = correct_nonlinearity(raw_images_hdrl, linearity_hdrl)

        # apply gain
        raw_images_hdrl = correct_gain(raw_images_hdrl, (self.gain, self.gain_err))

        wcuoff = self.inputset.wcuoff.load_data('DET1.DATA')
        wcuoff_images_hdrl = estimate_noise_list_new(images=wcuoff, gain=self.gain, read_noise=self.read_noise*self.gain, ndits=self.ndits, ipc=self.ipc)

        for i,_ in enumerate(wcuoff_images_hdrl):
            wcuoff_images_hdrl[i].reject_from_mask(linearity_bpm)


        method = self.parameters[f"{self.name}.stacking.method"].value

        # using the same stacking paramter as the flats for now TODO update this

        wcuoff_images_hdrl = correct_nonlinearity(wcuoff_images_hdrl, linearity_hdrl)

        # apply gain
        wcuoff_images_hdrl = correct_gain(wcuoff_images_hdrl, (self.gain, self.gain_err))

        Msg.info(self.__class__.__qualname__, "Creating internal dark from wcu,off images")
        wcuoff_masterdark = combine_images_hdrl(wcuoff_images_hdrl, method)


        #raw_images = self.correct_persistence(raw_images)

        # Subtract the master dark. `subtract_dark` works on the list in place and
        # returns it, so the master flat below is computed from dark-subtracted frames.
        
        Msg.info(self.__class__.__qualname__, "subtracting internal dark")
        
        raw_images_hdrl.sub_image(wcuoff_masterdark)
        # FixMe: At skeleton level we just copy the header from the first raw
        primary_header = self.inputset.raw.items[0].primary_header

        # Combine the images in the image list using the image stacking option requested by the user.
        method = self.parameters[f"{self.name}.stacking.method"].value

        # create a static mask that only considers the illuminated portion of the frame
        # set this based on data

        stat_mask = cpl.core.Mask(raw_images_hdrl[0].width, raw_images_hdrl[0].height) # this needs to ignore the outer pixels and anything bad
        stat_mask[800:1200][800:1200] = True # this needs to be changed to the inverse of the BPM mask ?

        # create a method paramter for HDRL

        if(method == "median"):
            collapse = hdrl.func.Collapse.Median()
        elif(method == "average"):
            collapse = hdrl.func.Collapse.Mean()
        else:
            Msg.error(self.__class__.__qualname__,
                      f"Got unknown combination method {method!r}. Stopping right here!")
            raise ValueError(f"Unknown combination method {method!r}")

        # create the hdrl.func.Flat instance
        flat = hdrl.func.Flat(1, 1, hdrl.func.Flat.Mode.FreqLow) # FreqLow with a kernel of 1x1 is the complete flat component. FreqHigh with these parameters is just 1.

        # compute the master flat with imglist being an hdrl.core.ImageList
        # holding the images to combine into the master flat

        results = flat.compute(raw_images_hdrl, collapse, stat_mask) # according to the manual this unassigns the input stack
        mflat = results.master

        mflat_image=mflat.image.as_array() # grab cpl image, cpl error and bpm mask
        mflat_err=mflat.error.as_array()
        mflat_bpm=mflat.mask

        mflat_image[(linearity_dq.as_array().astype("int32") & (1 << 16)).astype(bool)]=1 # replace EDGE values by unity correction
        mflat_err[(linearity_dq.as_array().astype("int32") & (1 << 16)).astype(bool)]=0 # without error

        mflat_image_cpl=cpl.core.Image(mflat_image) # convert back into cpl image
        mflat_image_cpl.reject_from_mask(mflat_bpm) # reject pixels based on bpm
        mflat_error_cpl=cpl.core.Image(mflat_err)
        mflat_error_cpl.reject_from_mask(mflat_bpm)

        mflat.insert_into(image=mflat_image_cpl, error=mflat_error_cpl,ypos=0,xpos=0) # insert back into hdrl.

        # `mflat` stays the local working copy for the statistics below; `output`
        # carries the data quality layer that is saved with the product.
        output = EnhancedImage.from_hdrl(
            mflat,
            zeros_like(raw_images[0], cpl.core.Type.INT),
            prefix='DET1',
        )

        # flag deviant pixels
        # TODO this needs some more thought; if there's any global gradiants in the flat,
        # a simple RMS could exclude real parts of the flat. For now, simple rms,
        # for later, probably a rejection from the local values
        # also, maybe a coverage value?

        # get hot/cold pixels
        mask_hot, mask_cold = calculate_outliers(mflat, kappa_low=self.kappa_low, kappa_high=self.kappa_high)
        qcnbad = mask_hot.count() + mask_cold.count()

        Msg.info(self.__class__.__qualname__,
                 f"Updating mask: {qcnbad} outlier pixels masked")

        output.dq.add(mask_hot, Metis.MaskFlags.HOT)
        output.dq.add(mask_cold, Metis.MaskFlags.COLD)
        output.dq.add(linearity_edge_bool, Metis.MaskFlags.EDGE)
        # The flat combination may have rejected pixels of its own; record them
        # before `reject` overwrites the scratch masks.
        output.dq.add(output.rejected(), Metis.MaskFlags.BAD)
        output.reject()

        # Reject the same pixels on the local master flat, so that the QC
        # statistics are computed from the valid pixels only.
        bad_pixels = output.dq[...]
        mflat.reject_from_mask(bad_pixels)

        Msg.info(self.__class__.__qualname__, "Calculating QC parameters")

        qcrms = mflat.image.get_stdev()

        medians = []
        # calculate the stats in each individual raw frame (these are not dark-subtracted)
        for im in raw_images:
            im.reject_from_mask(bad_pixels)
            medians.append(im.get_median())

        medians = np.array(medians)

        qc = self.collect_qc_parameters(
            self.Qc.MFlatRms(qcrms),
            self.Qc.MFlatNBadPix(qcnbad),
            #self.Qc.FlatMean(qcmean),  #I'm not sure what these are actually supposed to be; DRLD implies per frame, which would mean N of each
            #self.Qc.FlatRms(qcnbad),  #TODO
            self.Qc.FlatMedianMin(medians.min()),
            self.Qc.FlatMedianMax(medians.max()),
            self.Qc.FlatMedianRms(medians.std())
        )

        # FixMe: At skeleton level the primary header of the first raw serves as the
        #        extension header, for all three layers
        header_image = cpl.core.PropertyList.load(self.inputset.raw.frameset[0].file, 0)
        header_image.append(qc)
        output.header_image = header_image
        output.header_error = copy.deepcopy(header_image)   # FixMe this is temporary
        output.header_dq = copy.deepcopy(header_image)      # FixMe this is temporary

        product = self.ProductSet.MasterFlat(primary_header, *output.hdus())

        return {product}

    
