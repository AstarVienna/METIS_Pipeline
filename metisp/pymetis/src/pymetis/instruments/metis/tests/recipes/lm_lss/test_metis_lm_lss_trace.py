"""Unit tests for `_process_raw_frames`."""
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest

import cpl

from pymetis.instruments.metis.recipes.prefab.lss.trace import MetisLssTraceImpl  # <-- adjust: class with _process_raw_frames

SIGCLIP_PARAMS = {'kappalow': 3.0, 'kappahigh': 3.0, 'keepfrac': 0.9, 'mode': 'MEAN'}


def make_inputset(*frames):
    """
    A fake inputset: each frame is a list of extension names. `load_structure`
    is a mock, so tests can check it is called.
    """
    items = [SimpleNamespace(filename=f"raw_{i}.fits", hdus=list(hdus))
             for i, hdus in enumerate(frames)]
    return SimpleNamespace(items=items, load_structure=MagicMock())


get_det = MetisLssTraceImpl._get_det_number

class TestValidInput:
    """Inputs from which a detector number is returned."""
    def test_single_frame(self):
        assert get_det(make_inputset(["PRIMARY", "DET1.DATA"])) == 1

    def test_several_frames_same_detector(self):
        inputset = make_inputset(["PRIMARY", "DET2.DATA"],
                                 ["PRIMARY", "DET2.DATA"],
                                 ["PRIMARY", "DET2.DATA"])
        assert get_det(inputset) == 2

    def test_other_extensions_of_the_detector_are_ignored(self):
        inputset = make_inputset(["PRIMARY", "DET3.DATA", "DET3.ERR", "DET3.DQ"])
        assert get_det(inputset) == 3

    @pytest.mark.parametrize("name", ["DET1.DATA.OLD", "XDET1.DATA", "DET1.DATAX",
                                      "DETA.DATA", "det1.data", "DET.DATA"])
    def test_names_that_are_not_exactly_det_n_data_are_ignored(self, name):
        assert get_det(make_inputset(["PRIMARY", name, "DET4.DATA"])) == 4


class TestInvalidInput:
    """Inputs that raise an error."""
    def test_frame_without_det_extension(self):
        inputset = make_inputset(["PRIMARY", "DET1.DATA"], ["PRIMARY"])
        with pytest.raises(cpl.core.BadFileFormatError, match="raw_1.fits"):
            get_det(inputset)

    def test_frame_with_two_det_extensions(self):
        inputset = make_inputset(["PRIMARY", "DET1.DATA", "DET2.DATA"])
        with pytest.raises(cpl.core.BadFileFormatError, match="raw_0.fits"):
            get_det(inputset)

    def test_frames_from_different_detectors(self):
        inputset = make_inputset(["DET1.DATA"], ["DET1.DATA"], ["DET2.DATA"])
        with pytest.raises(cpl.core.IllegalInputError, match="same detector"):
            get_det(inputset)

    def test_no_frames(self):
        with pytest.raises(cpl.core.BadFileFormatError, match="frames found"):
            get_det(make_inputset())