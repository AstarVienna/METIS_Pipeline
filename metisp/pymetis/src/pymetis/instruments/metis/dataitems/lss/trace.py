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
from cpl.core import Image, Table

from pymetis.engine.dataitems import TableDataItem, ImageDataItem
from pymetis.instruments.metis.mixins import BandLmMixin, BandNMixin


class LssTrace(TableDataItem, abstract=True):
    """
    Final trace table
    """
    _name_template = r'{band}_LSS_TRACE'
    _title_template = r"{band} LSS trace"
    _description_template = "Tables, one with polynomials describing the location of the traces on the detector, another with 2D slit model."
    _frame_group = cpl.ui.Frame.FrameGroup.CALIB  # TBC
    _frame_level = cpl.ui.Frame.FrameLevel.FINAL
    _oca_keywords = frozenset({'PRO.CATG', 'DRS.SLIT'})
    _schema = {
        'PRIMARY': None,
        'SLIT': Table,
        'SLIT_MODEL': Table,
    }

class LmLssTrace(BandLmMixin, LssTrace):
    pass


class NLssTrace(BandNMixin, LssTrace):
    pass

class LssTraceFlatImage(ImageDataItem, abstract=True):
    """
    Master trace flat image
    """
    _name_template = r'MASTER_LSS_TRACE_FLAT_{band}'
    _title_template = r"Master LSS trace flat {band}"
    _description_template = "Master trace"
    _frame_group = cpl.ui.Frame.FrameGroup.CALIB  # TBC
    _frame_level = cpl.ui.Frame.FrameLevel.FINAL
    _oca_keywords = frozenset({'PRO.CATG', 'DRS.SLIT'})

    _schema = {
        'PRIMARY': None,
        'DET1.DATA': Image,
    }

class LmLssTraceImage(BandLmMixin, LssTraceFlatImage):
    pass


class NLssTraceImage(BandNMixin, LssTraceFlatImage):
    pass

class LssTracePinhImage(ImageDataItem, abstract=True):
    """
    Master trace pinhole image
    """
    _name_template = r'MASTER_LSS_TRACE_PINH_{band}'
    _title_template = r"Master LSS trace pinh {band}"
    _description_template = "Master trace"
    _frame_group = cpl.ui.Frame.FrameGroup.CALIB  # TBC
    _frame_level = cpl.ui.Frame.FrameLevel.FINAL
    _oca_keywords = frozenset({'PRO.CATG', 'DRS.SLIT'})

    _schema = {
        'PRIMARY': None,
        'DET1.DATA': Image,
    }

class LmLssTracePinhImage(BandLmMixin, LssTracePinhImage):
    pass


class NLssTracePinhImage(BandNMixin, LssTracePinhImage):
    pass

class LssTracePinhTable(TableDataItem, abstract=True):
    """
    Traces of all pinholes.
    """
    _name_template = r'{band}_LSS_TRACE_PINH'
    _title_template = r"{band} LSS trace pinh"
    _description_template = "Table with polynomials describing the location of the pinhole traces on the detector"
    _frame_group = cpl.ui.Frame.FrameGroup.CALIB  # TBC
    _frame_level = cpl.ui.Frame.FrameLevel.FINAL # ALSO TBC
    _oca_keywords = frozenset({'PRO.CATG', 'DRS.SLIT'})
    _schema = {
        'PRIMARY': None,
        'TABLE': Table,
    }

class LmLssTracePinhTable(BandLmMixin, LssTracePinhTable):
    pass


class NLssTracePinhTable(BandNMixin, LssTracePinhTable):
    pass