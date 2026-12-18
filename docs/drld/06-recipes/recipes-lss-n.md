(ssec:recipes_lss_n)=
# N-band long-slit spectroscopy recipes
A draft of the reduction cascade is shown in Figs. {ref}`Fig:NLssAssomap1` and {ref}`Fig:NLssAssomap2`. The first part aims to update the static calibration database, in particular the creation of the gain map ({rec}`metis_det_lingain`) and the determination of the {ac}`ADC` slitlosses ({rec}`metis_n_adc_slitloss`). Both are executed only when an update is required, e.g. after a major instrument interention or on yearly basis. The second part comprises the basic calibrations, e.g. the dark correction and the spectroscopic flatfielding via {ac}`RSRF`, followed by the third part, the main calibration steps, incorporating the wavelength calibration (by means of atmospheric lines visible in the respective spectra and the first guess wavelength solution created during {ac}`AIT`) and the determination of the response curve for the flux calibration. Therefore the main step of the wavelength calibration is carried out in the recipes {rec}`metis_n_lss_std` and {rec}`metis_n_lss_sci`. Finally, the telluric absorption correction is applied using the modelling approach with `molecfit`.

These recipes aim for detector-specific calibrations and are therefore the same as in the imaging pipeline. Common detector calibrations are described in Section {ref}`Sec:detector_calibration`.\
Note that the list of {ac}`QC` parameters in the recipe descriptions will be extended whenever necessary.\

## {rec}`metis_det_lingain` and {rec}`metis_det_dark`: Linearity/Gain

These recipes aim for detector-specific calibrations and are therefore the same as in the imaging pipeline. Common detector calibrations are described in Section {ref}`Sec:detector_calibration`.

## {rec}`metis_n_adc_slitloss`: Slit loss determination

The recipe {rec}`metis_n_adc_slitloss` aims to determine the slit losses induced by atmospheric refraction. The recipe aims to create a table with slitlosses ({item}`N_ADC_SLITLOSS`), which is added to the static database and used in the recipes {rec}`metis_n_lss_std`. This recipe is to be carried out only when an update of the database is needed. The algorithm and the workflow of the recipe to determine the slitlosses is given in Section {ref}`sssec:adc_slitlosses`, more information can be found in Section "Calibration of slit losses" in the Calibration Plan {cite}`METIS-calibration_plan`.

(rec:metis_n_lss_rsrf)=
## {rec}`metis_n_lss_rsrf`: Flatfielding
The recipe {rec}`metis_n_lss_rsrf` aims to create a spectroscopic master flatfield for determining the pixel-to-pixel sensitivity and to enable the order location algorithm ({rec}`metis_n_lss_trace`).

```{figure} ../figures/metis_n_lss_rsrf_v0.84.svg
:name: Fig:rec_n_lss_rsrf

{rec}`metis_n_lss_rsrf` – Spectroscopic faltfielding with {ac}`RSRF`.
```

```{recipe} metis_n_lss_rsrf

```

(rec:metis_n_lss_trace)=
## {rec}`metis_n_lss_trace`: Order detection
The recipe {rec}`metis_n_lss_trace` aims at detecting the order and a polynomial fitting of the order location (see {cite}`pis02` and {cite}`pis21` for details on the algorithms). The detection and polynomial fitting is based on flatfield frames taken through a pinhole mask, which leads to individual pinhole traces along the entire dispersion direction.

```{figure} ../figures/metis_n_lss_trace_v0.84.svg
:name: Fig:rec_n_lss_wave

{rec}`metis_n_lss_trace` – Detection and polynomial fitting of the order location.
```

```{recipe} metis_n_lss_trace

```

(rec:metis_n_lss_std)=
## {rec}`metis_n_lss_std`: Standard star processing
This recipe aims at processing standard stars used for the absolute flux calibration and (optionally) for the telluric feature removal: As first step the detector master calibration files derived previously are applied followed by the background subtraction, if needed the distortion correction ({item}`N_LSS_DIST_SOL`), and the wavelength calibration by means of the first guess solution ({item}`N_LSS_WAVE_GUESS`) and the telluric sky lines (c.f. Sect. 8.5 in {cite}`DRLS`). Then the recipe removes sky background, extracts the standard star spectrum object and collapses the 2D to 1D spectra. In case the {ac}`STD` is used only for the flux calibration, a telluric correction is required to better compare the corresponding model spectrum. This is done by means of the standard star observations itself or (optionally) with a synthetic transmission curve (either a standard curve derived by the ESO Skycalc Tool[^1], a standard curve ({item}`N_SYNTH_TRANS`) or `molecfit`. It is on the user’s decision whether the standard star is used for the absolute flux calibration only, or also used for the telluric correction of the science target. The response function is then calculated as ratio of the measured 1d-{ac}`STD` spectrum and a detailed model containing absolute flux information.

Please note that the procedure of the {ac}`STD` handling changes when the classical method for the telluric correction is chosen. The reason is that in the response function, also the telluric features of the {ac}`STD` star have to be present to be able to apply a combination of the telluric absorption removal and the conversion towards physical flux units (cf. Section {ref}`ssec:tellcorr`). In the case of using `molecfit`, a telluric correction is applied to the {ac}`STD` spectrum to better determine the response function and only the response is delivered to the science recipes. In case of the classical approach with a {ac}`STD`, the response function will also contain the telluric features of the {ac}`STD`, and therefore a telluric correction beforehand is counterproductive.\
```{figure} ../figures/metis_n_lss_std_v0.83.svg
:name: Fig:rec_n_lss_flux

{rec}`metis_n_lss_std` – Standard star calibration recipe.
```

```{recipe} metis_n_lss_std

```

(rec:metis_n_lss_sci)=
## {rec}`metis_n_lss_sci`: Science reduction
The science calibration recipe comprises the extraction of the object (i.e. separation of object/sky pixels), removing the sky lines, the application of the response curve previously defined. In case of a point/compact source, the 2D to 1D collapse is also done, otherwise 2D products are delivered. Finally, the spectra are coadded. The recipe also applies an absolute flux calibration (optionally with the telluric correction in one step, cf. Section {ref}`ssec:tellcorr`).

```{figure} ../figures/metis_n_lss_sci_v0.83.svg
:name: Fig:rec_n_lss_sci

{rec}`metis_n_lss_sci` – Science reduction recipe.
```

```{recipe} metis_n_lss_sci

```

(rec:metis_n_lss_mf_model)=
## {rec}`metis_n_lss_mf_model`: Telluric correction
The telluric correction will be done with the package `molecfit`[^2]. It is realised in three individual recipes, {rec}`metis_n_lss_mf_model`, which calculates the best-fit model, {rec}`metis_n_lss_mf_calctrans`, which creates a synthetic transmission curve, and {rec}`metis_n_lss_mf_correct`, which performs the actual telluric correction by means of the synthetic transmission.

```{figure} ../figures/metis_n_lss_mf_model_v0.84.svg
:name: Fig:rec_n_lss_mf_model

{rec}`metis_n_lss_mf_model` – Recipe to achieve the best-fit for the calculation of the synthetic transmission curve for the telluric correction.
```

```{recipe} metis_n_lss_mf_model

```

(rec:metis_n_lss_mf_calctrans)=
## {rec}`metis_n_lss_mf_calctrans`: Telluric correction
```{figure} ../figures/metis_n_lss_mf_calctrans_v0.83.svg
:name: Fig:rec_n_lss_mf_calctrans

{rec}`metis_n_lss_mf_calctrans` – Recipe to calculate the synthetic transmission to be applied as telluric correction.
```

```{recipe} metis_n_lss_mf_calctrans

```

(rec:metis_n_lss_mf_correct)=
## {rec}`metis_n_lss_mf_correct`: Telluric correction
```{figure} ../figures/metis_n_lss_mf_correct_v0.83.svg
:name: Fig:rec_n_lss_mf_correct

{rec}`metis_n_lss_mf_correct` – Recipe to apply the telluric correction.
```

```{recipe} metis_n_lss_mf_correct

```

[^1]: <https://www.eso.org/observing/etc/bin/gen/form?INS.MODE=swspectr+INS.NAME=SKYCALC>

[^2]: <https://www.eso.org/sci/software/pipelines/molecfit/molecfit-pipe-recipes.html>
