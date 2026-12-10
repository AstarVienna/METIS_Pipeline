from .metis_utils import MetisSetupInfo
from adari_core.data_libs.master_raw_cuts import MasterRawCutsReport
from adari_core.data_libs.master_sky_flat import MasterSkyFlatReport
from adari_core.plots.panel import Panel
from adari_core.plots.text import TextPlot
from adari_core.plots.images import ImagePlot
from .metis_utils import sci_img_extensions

import os

from .metis_utils import MetisReportMixin


class MetisImgFlatReport(MetisReportMixin, MasterRawCutsReport, MasterSkyFlatReport):
    def __init__(self):
        super().__init__("metis_img_flat")
        self.files_needed = [
            "MASTER_IMG_FLAT_LAMP_LM",
            "MASTER_IMG_FLAT_TWILIGHT_LM",
            "MASTER_IMG_FLAT_LAMP_N",
            "MASTER_IMG_FLAT_TWILIGHT_N",
        ]
        self.center_size = 200

    def parse_sof(self):
        master_flat = None
        for filename, catg in self.inputs:
            if catg in self.files_needed:
                master_flat = filename

        # Build and return the file name list
        file_lists = []
        if master_flat is not None:
            file_lists.append(
                {
                    "master_im": master_flat,
                }
            )

        return file_lists

    def generate_first_panel(self, **kwargs):
        panels = {}
        ext = sci_img_extensions[0]
        vspace = 0.3
        new_panels = super().generate_panels(
            master_im_ext=ext,
            interpolation="nearest",
        )

        for i, (panel, panel_descr) in enumerate(new_panels.items()):
            panel_descr["report_description"] = (
                f"METIS img flat panel - {os.path.basename(panel_descr['master_im'])}, {panel_descr['master_im_ext']}"
            )

            master_im = self.hdus[i]["master_im"]
            hdr = master_im["PRIMARY"].header
            procatg = str(hdr.get("HIERARCH ESO PRO CATG"))

            # Text Plot
            fname = os.path.basename(str(master_im.filename()))
            t1 = TextPlot(columns=1, v_space=vspace)

            col1 = (
                str(master_im["PRIMARY"].header.get("INSTRUME")),
                "EXTNAME: " + ext,
                "PRO CATG: " + procatg,
                "FILE NAME: " + fname,
                "RAW1 NAME: " + str(master_im["PRIMARY"].header.get("HIERARCH ESO PRO REC1 RAW1 NAME")),
            )
            t1.add_data(col1)
            panel.assign_plot(t1, 0, 0, xext=2)

            t2 = TextPlot(columns=1, v_space=vspace, xext=1)
            col2 = MetisSetupInfo.flat(master_im)
            t2.add_data(col2)
            panel.assign_plot(t2, 2, 0, xext=1)

            collapse = panel.retrieve(3, 2)
            collapse.y_label = "ADU"

        panels = {**panels, **new_panels}
        return panels

    def generate_extra_panel(self, **kwargs):
        panels = {}

        p = Panel(2, 3, height_ratios=[1, 4, 4])
        master_im = self.hdus[0]["master_im"]

        hdr = self.hdus[0]["master_im"]["PRIMARY"].header
        # Text Plot
        px, py = 0, 0
        # which hdul and ext to use
        vspace = 0.3
        t1 = TextPlot(columns=1, v_space=vspace)
        fname = os.path.basename(str(self.hdus[0]["master_im"].filename()))
        extensions = [hdu.name for hdu in self.hdus[0]["master_im"]]

        col1 = (
            str(hdr.get("INSTRUME")),
            "EXTNAME: " + str(hdr.get("EXTNAME", "N/A")),
            "PRO CATG: " + str(hdr.get("HIERARCH ESO PRO CATG")),
            "FILE NAME: " + fname,
            "RAW1 NAME: " + str(hdr.get("HIERARCH ESO PRO REC1 RAW1 NAME")),
        )
        t1.add_data(col1)
        p.assign_plot(t1, px, py, xext=1)

        px = px + 1
        t2 = TextPlot(columns=1, v_space=vspace, xext=1)
        col2 = MetisSetupInfo.flat(self.hdus[0]["master_im"])
        t2.add_data(col2)
        p.assign_plot(t2, px, py)

        master_procatg = str(hdr.get("HIERARCH ESO PRO CATG"))
        xpos = [0, 1, 0, 1]
        ypos = [1, 1, 2, 2]

        im1 = ImagePlot(
            self.hdus[0]["master_im"][1].data,
            title=extensions[1],
            interpolation="nearest",
        )
        p.assign_plot(im1, xpos[0], ypos[0], xext=1)

        im2 = ImagePlot(
            self.hdus[0]["master_im"][2].data,
            title=extensions[2],
            interpolation="nearest",
        )
        p.assign_plot(im2, xpos[1], ypos[1], xext=1)

        im3 = ImagePlot(
            self.hdus[0]["master_im"][3].data,
            title=extensions[3],
            v_clip="val",
            v_clip_kwargs={"low": 0, "high": 1},
        )
        p.assign_plot(im3, xpos[2], ypos[2], xext=1)
        input_files = [master_im.filename()]

        report_name = f"{hdr.get('INSTRUME', 'INSTRUMENT')}_{master_procatg.lower()}_2"
        report_description = "METIS img flat panel sci err dq"

        panels[p] = {
            "master_im": self.hdus[0]["master_im"].filename(),
            "master_im_ext": "DATA",
            "master_procatg": master_procatg,
            "report_name": report_name,
            "report_description": report_description,
            "report_tags": [],
            "input_files": input_files,
        }

        return panels

    def generate_panels(self, **kwargs):
        panels = {
            **self.generate_first_panel(),
            **self.generate_extra_panel(),
        }

        return panels


rep = MetisImgFlatReport()
