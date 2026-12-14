import os

from adari_core.data_libs.master_orderdef import MasterOrderdefReport
from adari_core.plots.text import TextPlot

from .metis_utils import MetisReportMixin, MetisSetupInfo, data_ifu_extensions


class MetisIfuDistortionReport(MetisReportMixin, MasterOrderdefReport):
    # Extension names in the product and in the raw frame
    product_extensions = data_ifu_extensions  # DET1.DATA .. DET4.DATA
    raw_extensions = data_ifu_extensions

    def __init__(self):
        super().__init__("metis_ifu_distortion")

    def parse_sof(self):
        dist_map = None
        dist_raw = None

        for filename, catg in self.inputs:
            if catg.startswith("IFU_DIST_REDUCED"):
                dist_map = filename
            elif catg.startswith("IFU_DISTORTION_RAW") and dist_raw is None:
                dist_raw = filename  # keep only the first raw frame

        # Need both the distortion map and the raw frame to generate the report
        if dist_map is None or dist_raw is None:
            return []
        
        return [{"order_table": dist_map, "order_def": dist_raw}]

    def generate_panels(self, **kwargs):
        panels = {}
        if not self.hdus:
            return panels

        prod_names = [hdu.name for hdu in self.hdus[0]["order_table"]]
        raw_names = [hdu.name for hdu in self.hdus[0]["order_def"]]

        for prod_ext, raw_ext in zip(self.product_extensions, self.raw_extensions):
            if prod_ext not in prod_names or raw_ext not in raw_names:
                continue

            new_panels = super().generate_panels(
                master_im_ext=prod_ext,
                raw_im_ext=raw_ext,
                **kwargs,
            )

            for panel, descr in new_panels.items():
                hdul = self.hdus[descr["hdus_i"]]["order_table"]

                t2 = TextPlot(columns=1, v_space=0.3, xext=1)
                t2.add_data(MetisSetupInfo.distortion_ifu(hdul))
                panel.assign_plot(t2, 2, 0, xext=1)

                descr["report_name"] = f"metis_ifu_distortion_{prod_ext.lower()}"
                descr["report_description"] = (
                    f"METIS IFU distortion panel - "
                    f"{os.path.basename(descr['order_table'])}, {prod_ext}"
                )

            panels.update(new_panels)

        return panels


rep = MetisIfuDistortionReport()