(app:mf)=
# Technical implementation of `molecfit`
**COMMENT by WK:** *This section is based on the approach implemented in XShooter! Needs probably to be adapted for METIS!*\
The overall strategy for the telluric correction incorporated in the METIS pipeline is outlined in Section {ref}`ssec:tellcorr`. As sort summary here: Therre are three foreseen possibilities: (a) Path \#1 (cf. Fig. {ref}`Fig:tellcorrmethods2`): classical approach by means of determining the transmission on a standard star (for the LSS pipeline done in recipes {rec}`metis_lm_lss_std` and {rec}`metis_n_lss_std`). The actual telluric correction, i.e. the division of the science spectrum by the transmission is done in the recipes {rec}`metis_n_lss_sci`/{rec}`metis_n_lss_sci`. This means, the following recipes are not carried out anymore (**COMMENT by WK:** *We could think about shifting that part to the recipe {rec}`metis_lm_lss_mf_correct`, which aims to exactly do that step...*). (b) Path \# 2 (default for the time being): Application of molecfit on science data; (c) Path \#3: Application of molecfit on standard star and use the derived solution for thelluric corretion of the science data.\
This section is intended to be a summary on how the package `molecfit` will be used for the {ac}`METIS` pipeline. As it will be incorporated in the {ac}`IFU` and both {ac}`LSS` modes in the same way, we describe here the technical implementation only once for all pipelines. More details on the molecfit algorithm can be found in {cite}`molecfit` and references therein.

```{figure} figures/tell_corr_methods.svg
:name: Fig:tellcorrmethods2

Methods for the telluric correction to be included in the {ac}`METIS` pipeline. Comment: Same figure as Fig. {ref}`Fig:tellcorrmethods` in Section {ref}`ssec:tellcorr`, placed here again for convenience.
```

(app:mf_principles)=
## Principles
The software `molecfit` is provided by {ac}`ESO` via the `telluriccorr` package. It incorporates three individual recipes: `XXX_mf_model`, `XXX_mf_calctrans`, and `XXX_mf_correct` (being `XXX` the prefix of the respective pipelines, e.g. `met_lm_lss`). The first recipe aims at fitting telluric features visible in the spectra with the help of a radiative transfer code, a line database and an atmospheric profile. This best fit is done on small wavelength regions only, where specific features of atmospheric molecules are visible. Having this best fit at hand, the transmission curve is calculated on the whole wavelength regime of the input spectrum (recipe `XXX_mf_calctrans`). The final telluric correction is performed by the last recipe `XXX_mf_correct`. For more details on the actual algorithms in `molecfit` we refer the user to the respective User Manual {cite}`molecfit`.\

(app:mf_input)=
## Input
All three recipes require the usual `sof` file and a `.rc` file with parameters as input.

(app:mf_model_recipe)=
### `XXX_mf_model`
Following the User Manual of molecfit {cite}`molecfit` the first recipe requires a 1d-spectrum as input, either a science observation or a telluric standard star. This means that from both, {ac}`IFU`-cubes and 2d-{ac}`LSS`-data one-dimensional spectra need to be extracted beforehand. For the time being we assume that the best-fit model done on that 1d-spectrum is sufficient to correct the entire {ac}`IFU` cube. If it turns out that one of the fitting parameters shows major variations over the {ac}`FoV` (especially the the {ac}`LSF`), best-fit models need to be created for each spaxel. For the {ac}`LSS` spectra we do not assume large {ac}`LSF` variations along the slit.\

(app:mf_model_sof)=
#### `sof`-files\
The required input files for the recipe is listed in Tab. {ref}`tab:sof_mf_model`. Note that for the mandatory 1d-input spectra only one out of them is expected.

|  |  |  |  |  |
|:--:|---:|:--:|:--:|:--:|
| observing | input | `sof`-tag | mandatory$^a$ / | expected |
| mode | type | {fits}`PRO.CATG` | optional | number |
| LM LSS | science spectrum | {item}`LM_LSS_SCI_1D` | mandatory | 1 |
|  | science spectrum (flux cal.) | {item}`LM_LSS_SCI_FLUX_1D` | mandatory | 1 |
|  | telluric spectrum | {item}`LM_LSS_STD_1D` | mandatory | 1 |
| N LSS | science spectrum | {item}`N_LSS_SCI_1D` | mandatory | 1 |
|  | science spectrum (flux cal.) | {item}`N_LSS_SCI_FLUX_1D` | mandatory | 1 |
|  | telluric spectrum | {item}`N_LSS_STD_1D` | mandatory | 1 |
| LM IFU | extracted 1d science spectrum | TBD | mandatory | 1 |
|  | extracted 1d science spectrum (flux cal.) | TBD | mandatory | 1 |
| ALL modes | Atmospheric profile | TBD | optional | 1 |
|  | GDAS profile | TBD | optional | 1 |
|  | KERNEL library | TBD | optional | 1 |
|  | inclusion regions | TBD | optional | 1 |
|  | exclusion regions | TBD | optional | 1 |
|  | pixel excl. list | TBD | optional | 1 |
|  | list of molecules | TBD | optional | 1 |

(tab:sof_mf_model)=
Expected content of the `sof`-file for the recipe `XXX_mf_model`.\
$^a$Note that from the mandatory input spectra only one out of them is needed, i.e. choose one of the `sof`-tags.

(table:mfmodelsof)=

(app:mf_model_rc)=
#### `rc`-files\
Due to the complexity of molecfit a large set of parameters are required. We refer to Tab. 6.1 and App. B in {cite}`molecfit` for more details on the parameters for `XXX_mf_model` and the data types necessary to run molecfit . However, not all of them are useful to be changed by the user, so some should be "hidden" parameters. From the technical point-of-view, the majority of these parameters should have decent default values (which are to be determined beforehand).\

(app:mf_model_output)=
#### `sof`-files\
The main output of the recipe `XXX_mf_model` is the best-fit model to be used to calculate the transmission on the entire wavelength range, and some {ac}`QC` parameters. Also the {ac}`QC`-parameters listed in Tab {ref}`table:mfmodelqc` are to be derived and written into the {ac}`FITS`-header.

|                          |                                         |
|-------------------------:|:----------------------------------------|
|  {ac}`QC` |                                         |
|                parameter | meaning                                 |
|          QC.INITIAL.CHI2 | value of the initial $\chi^2$           |
|             QC.BEST.CHI2 | value of the best $\chi^2$              |
|          QC.REDUCED.CHI2 | value of the reduced $\chi^2$           |
|            QC.RMS.TO.ERR | value of rms_rel_to_mean                |
| QC.REL.MOL.COL.\<molec\> | rel_col value of the molecule \<molec\> |
|         some more follow | TBD                                     |

(table:mfmodelqc)=
Expected content of the `sof`-file for the recipe `XXX_mf_model`.\
$^a$Note that from the mandatory input spectra only one out of them is needed, i.e. choose one of the `sof`-tags.

(app:mf_calctrans_recipe)=
### `XXX_mf_calctrans`
(app:mf_calctrans_sof)=
#### `sof`-files\
(app:mf_calctrans_rc)=
#### `rc`-files\
(app:mf_calctrans_output)=
#### `sof`-files\
(app:mf_correct_recipe)=
### `XXX_mf_correct`
(app:mf_correct_sof)=
#### `sof`-files\
(app:mf_correct_rc)=
#### `rc`-files\
(app:mf_correct_output)=
#### `sof`-files\
