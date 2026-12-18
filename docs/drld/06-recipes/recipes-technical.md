(ssec:recipes_technical)=
# Recipes for engineering templates
The CLC coronagraph was removed from the baseline coronagraphic modes before FDR however the coronagraph would be technically available during engineering. At this stage the DRL will not have the corresponding recipes to use the CLC. However, if the need arises during commissioning or after to make the CLC mode available, its DRL recipe can be adapted from the baseline RAVC/CVC coronagraph recipes as it is related in design and usage.

(rec:metis_pupil_imaging)=
(sssec:pupil_imaging)=
## {rec}`metis_pupil_imaging`: Pupil imaging

This recipe refers to pupil imaging using the science detectors. Pupil imaging is needed to verify the alignment and illumination of the pupil masks (part of the HCI coronagraphs) with the telescope beam. It is not foreseen to be used by scientists in regular operation.

```{recipe} metis_pupil_imaging

```

(sssec:metiscalchophome)=
(sssec:metis_cal_chophome)=
(metis_cal_chophome)=
(rec:metiscalchophome)=
(rec:metis_cal_chophome)=
## {rec}`metis_cal_chophome`: Chopper home position recipe

The recipe {rec}`metis_cal_chophome` aims to detect chopper mirror zero positions. It is foreseen to be carried out on a daily basis; at the very least it is necessary after changes that possibly affect the absolute chopper position, e.g. after instrument interventions or unforeseen events like earthquakes (cf. Section “Chopper Home Position” in {cite}`METIS-calibration_plan`).

The procedure consists in measuring the position of a point source from the {ac}`WCU`, which has been centred on the {ac}`WFS` pyramid (in the K-band), in the `IMG_LM` mode. The recipe measures the position of the point source on the LM detector and derives a coordinate offset between the {ac}`WFS` Pyramid focal plane and the science focal planes by comparing to the respective positional metrology values of the {ac}`WFS` field selector and the chopper.

The offset in $x$ and $y$ is delivered as QC parameters in the header of the {item}`LM_CHOPHOME_COMBINED` product.

```{recipe} metis_cal_chophome

```

(fig:metis_cal_chophome)=

(sssec:adc_slitlosses)=
## {rec}`metis_lm_adc_slitloss` and {rec}`metis_n_adc_slitloss`: Slit loss determination
The recipes {rec}`metis_lm_adc_slitloss` (Fig. {ref}`Fig:rec_lm_adc_slitloss`) and {rec}`metis_n_adc_slitloss` (Fig. {ref}`Fig:rec_n_adc_slitloss`) aims to determine the throughput as function of the object position along the across-slit direction. It is expected that the usage of the fixed positioned {ac}`ADC` will introduce flux losses (cf. Section "Calibration of slit losses" in {cite}`METIS-calibration_plan`). For the determination, the point sources (i.e. mask of the {ac}`WCU`) is placed on several positions (distance $\sim\frac{1}{10}\lambda/D$) across the slit (cf. Fig. {ref}`Fig:slitloss`), and measure the wavelength dependent flux changes with respect to the respective positions. Finally, a simple model is determined to be able to correct for the flux losses (see Section "Calibration of slit losses" in the Calibration Plan {cite}`METIS-calibration_plan` for more details). This recipe is to be carried out once in a while to update the static calibration database.

```{figure} ../figures/slitloss_det.svg
:name: Fig:slitloss

Algorithm for the slit-loss determination in recipe {rec}`metis_lm_adc_slitloss`
```

```{figure} ../figures/metis_lm_adc_slitloss_v0.83.svg
:name: Fig:rec_lm_adc_slitloss

{rec}`metis_lm_adc_slitloss` – Recipe workflow to determine the {ac}`ADC` induced slit losses.
```

```{recipe} metis_lm_adc_slitloss

```

(rec:metislmadcmslitloss)=
(rec:metis_lm_adc_slitloss)=

```{figure} ../figures/metis_n_adc_slitloss_v0.83.svg
:name: Fig:rec_n_adc_slitloss

{rec}`metis_n_adc_slitloss` – Recipe workflow to determine the {ac}`ADC` induced slit losses.
```

```{recipe} metis_n_adc_slitloss

```

(rec:metisnadcmslitloss)=
(rec:metis_n_adc_slitloss)=

(rec:metis_fringing_correction)=
## Fringing correction
It is unclear for the time being how much of a problem will be with the METIS detectors, and what the best strategy will be to tackle it. Therefore, the method to use will be chosen based on AIT results ({req}`METIS-9151`, for rationale and basic method description see Ch. 3.12 in the Calibration Plan {cite}`METIS-calibration_plan`).

Whether a stand-alone recipe will be required, or if the fringe-map will become part of another recipe, is part of that uncertainty. If needed, the design of said recipe will be minimal work and is thus omitted in this document.
