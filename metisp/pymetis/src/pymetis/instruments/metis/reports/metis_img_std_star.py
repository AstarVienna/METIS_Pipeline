from .metis_utils import MetisSetupInfo
from adari_core.data_libs.master_std_star_img import MasterStdStarImg
from adari_core.plots.text import TextPlot

from .metis_utils import MetisReportMixin
from .metis_utils import sci_img_extensions


class MetisImgStdReport(MetisReportMixin, MasterStdStarImg):
    def __init__(self):
        super().__init__("metis_img_std_star")

    def parse_sof(self):

        reduced = None
        for filename, catg in self.inputs:
            if catg == "LM_STD_COMBINED" or catg == "N_STD_COMBINED":
                reduced = filename
        file_lists = []
        if reduced is not None:
            file_lists.append(
                {
                    "calib_std": reduced,
                }
            )

        return file_lists

    def generate_panels(self, **kwargs):
        panels = {}
        vspace = 0.3
        ext = ext = sci_img_extensions[0]

        new_panels = super().generate_panels(
            im_ext=ext,
            im_clipping="mad",
            im_n_clipping={"nmad": 10},
            hist_raw=False,
            hist_clipping="val",
            hist_n_clipping={"low": -5000.0, "high": 70000.0},
        )

        for i, (panel, panel_descr) in enumerate(new_panels.items()):
            calib_std = self.hdus[i]["calib_std"]
            t2 = TextPlot(columns=1, v_space=vspace, xext=1)
            col2 = MetisSetupInfo.img(calib_std)
            t2.add_data(col2)
            panel.assign_plot(t2, 2, 0, xext=1)

        panels = {**panels, **new_panels}

        return panels


rep = MetisImgStdReport()
