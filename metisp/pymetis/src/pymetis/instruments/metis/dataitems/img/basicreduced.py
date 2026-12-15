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

import cpl
from cpl.core import Image

from pymetis.engine.dataitems import ImageDataItem
from pymetis.instruments.metis.mixins import TargetSciMixin, TargetStdMixin, TargetSkyMixin, BandLmMixin, BandNMixin


class BasicReduced(ImageDataItem, abstract=True):
    _name_template = r'{band}_{target}_BASIC_REDUCED'
    _title_template = "{band} {target} basic reduced"
    _description_template = "Detrended {target} exposure of the {band} image mode."
    _frame_group = cpl.ui.Frame.FrameGroup.CALIB
    _frame_level = cpl.ui.Frame.FrameLevel.FINAL
    _oca_keywords = frozenset({'PRO.CATG', 'INS.OPTI3.NAME', 'INS.OPTI9.NAME', 'INS.OPTI10.NAME', 'DRS.FILTER'})

    _schema = ImageDataItem.EMPTY_PRIMARY | {
        'DET1.SCI': Image,
        'DET1.ERR': Image,
        'DET1.DQ': Image,
    }


class LmBasicReduced(BandLmMixin, BasicReduced, abstract=True):
    pass


class LmStdBasicReduced(TargetStdMixin, LmBasicReduced):
    pass


class LmSciBasicReduced(TargetSciMixin, LmBasicReduced):
    pass


class LmSkyBasicReduced(TargetSkyMixin, LmBasicReduced):
    """ The SKY leaf of the same template: a hand-written unrelated class with the literal
    name used to be refused at promotion ('LM_SKY_BASIC_REDUCED is owned by an unrelated class'). """
    _description_template = "Detrended exposure of the sky in the LM image mode."


class Calibrated(ImageDataItem, abstract=True):
    _name_template = r'{band}_{target}_CALIBRATED'
    _title_template = '{band} {target} calibrated'
    _description_template = 'Calibrated {band} {target}'
    _frame_type = cpl.ui.Frame.FrameType.IMAGE
    _frame_level = cpl.ui.Frame.FrameLevel.INTERMEDIATE
    _frame_group = cpl.ui.Frame.FrameGroup.PRODUCT
    _oca_keywords = frozenset({'PRO.CATG', 'DRS.FILTER'})

    _schema = ImageDataItem.EMPTY_PRIMARY | {
        'DET1.SCI': Image,
        'DET1.ERR': Image,
        'DET1.DQ': Image,
    }


class SciCalibrated(TargetSciMixin, Calibrated, abstract=True):
    """ Calibrated science image of either band: the input of the band-generic ADI recipes. """

    _schema = ImageDataItem.EMPTY_PRIMARY | {
        'DET1.SCI': Image,
        'DET1.ERR': Image,
        'DET1.DQ': Image,
    }


class LmStdCalibrated(BandLmMixin, TargetStdMixin, Calibrated):

    _schema = ImageDataItem.EMPTY_PRIMARY | {
        'DET1.SCI': Image,
        'DET1.ERR': Image,
        'DET1.DQ': Image,
    }


class LmSciCalibrated(BandLmMixin, SciCalibrated):
    _description_template = "LM band image with flux calibration, WC coordinate system and distortion information"


class NStdCalibrated(BandNMixin, TargetStdMixin, Calibrated):
    
    _schema = ImageDataItem.EMPTY_PRIMARY | {
        'DET1.SCI': Image,
        'DET1.ERR': Image,
        'DET1.DQ': Image,
    }



class NSciCalibrated(BandNMixin, SciCalibrated):
    _description_template = "N band image with flux calibration and distortion information"


class NSciRestored(BandNMixin, ImageDataItem):
    _name_template = r'N_SCI_RESTORED'
    _title_template = "N science restored"
    _description_template = "N band image with a single positive beam restored from chop-nod image"
    _frame_group = cpl.ui.Frame.FrameGroup.CALIB
    _frame_type = cpl.ui.Frame.FrameType.IMAGE
    _frame_level = cpl.ui.Frame.FrameLevel.INTERMEDIATE
    _oca_keywords = frozenset({'PRO.CATG', 'DRS.FILTER'})

    _schema = ImageDataItem.EMPTY_PRIMARY | {
        'DET1.SCI': Image,
        'DET1.ERR': Image,
        'DET1.DQ': Image,
    }
