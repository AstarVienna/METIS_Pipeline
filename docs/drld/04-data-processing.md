(sec:data_processing_overview)=
# Functional and Workflows Description
The METIS data reduction system runs in different environments and serves various purposes. According to the setting, the following pipeline levels are distinguished {cite}`1618`:

Quality Control Level 0 (QC0):

:   The QC0 pipeline runs automatically in real time on a dedicated pipeline workstation in the instrument control room at the observatory. Its purpose is to analyse every FITS file created by the instrument and produce quality control parameters that allow assessment of whether the observation and instrument performance were within specifications. The appropriate reduction recipe is triggered either when a single FITS file is delivered to the workstation or when a template is finished. The files are classified based on header keywords, grouped and associated to the necessary standard calibration files.

Quality Control Level 1 (QC1):

:   The goal of the QC1 pipeline is to produce certified calibration products from calibration observations as well as to produce QC parameters that are used to check the quality of observations and to monitor observing conditions and instrument health. The QC1 pipeline is run automatically by ESO in Garching. Calibration products and QC parameters are ingested into the ESO Science Archive.

Quality Control Level 2 (QC2):

:   The QC2 pipeline produces Science Data Products compliant with {cite}`ESO-products_standard` as well as QC parameters derived from science exposures. It runs offline in an automatic way and uses the best calibration products for the night of observation (produced by the QC1 pipeline). The QC2 pipeline is run automatically by ESO in Garching. Science data products and QC parameters are ingested into the ESO Science Archive.

Science-Grade Desktop Environment:

:   The pipeline recipes are delivered to the astronomical community to enable users to reduce data in an optimal and interactive way. Recipes can be run from the command line using the `esorex` front-end or in the context of a `Reflex`/{ac}`EDPS` workflow. While the desktop recipes are identical to those used in the QC2 pipeline, the user can change recipe parameters to optimise the reduction. Within the `Reflex`/{ac}`EDPS` environment, interactive tools are provided that allow the user to assess the quality of individual reduction steps and to repeat them with different parameters. The products of this pipeline are compliant with {cite}`ESO-products_standard`.

The rest of this document describes the recipes primarily from the perspective of the desktop pipeline. The QC0, QC1, QC2 pipelines use the subset of these recipes necessary for the goals described above. Recipes used in the QC0 environment are written such that they can be run in real time, possibly requiring different defaults for processing parameters.

(ssec:calibrations)=
## Required calibrations
Table {ref}`tab:calibrations_per_mode` (taken from {cite}`METIS-calibration_plan`) lists the main calibration steps that are required for each instrument mode.

(tab:calibrations_per_mode)=

|  | Dark / Linearity | Flat | Wave | Offset type | Telluric | Flux | Distortion | NCPA + PSF | RSRF |
|:---|:---|:--:|:--:|:---|:--:|:--:|:--:|:--:|:--:|
| `IMG_LM` | ✓ | ✓ | — | Dither | — | ✓ | ✓ | — | — |
| `IMG_LM_(RA/C)VC` | ✓ | ✓ | — | ADI | — | ✓ | ✓ | ✓ | — |
| `IMG_LM_APP` | ✓ | ✓ | — | Dither + ADI | — | ✓ | ✓ | ✓ | — |
| `SPEC_LM` | ✓ | — | ✓ | Dither along slit | ✓ | ✓ | ✓ | — | ✓ |
| `IFU` | ✓ | — | ✓ | Dither | ✓ | ✓ | ✓ | — | ✓ |
| `IFU_APP` | ✓ | — | ✓ | Dither[^1] + ADI | ✓ | ✓ | ✓ | ✓ | ✓ |
| `IFU_(RA/C)VC` | ✓ | — | ✓ | ADI | ✓ | ✓ | ✓ | ✓ | ✓ |
| `IMG_N` | ✓ | ✓ | — | chop/nod | — | ✓ | ✓ | — | — |
| `IMG_N_CVC` | ✓ | ✓ | — | three-point chopping | — | ✓ | — | ✓ | — |
| `SPEC_N_LOW` | ✓ | — | ✓ | chop/nod along slit | ✓ | ✓ | ✓ | — | ✓ |

Overview of required calibrations per instrument mode. The IFU modes refer to both the nominal configuration and to the extended wavelength configuration. From {cite}`METIS-calibration_plan`.

(ssec:overview_lm_imaging)=
## Imaging in LM and N
The purpose of the pipeline is to correct or remove contributions from the instrument, telescope, and atmosphere and produce science-grade data products. In the case of the METIS imaging modes the main contributions to correct or remove are dark current, flatfield, bad pixels, and, most importantly, thermal background emission from the sky and the telescope. Further effects include persistence, cross-talk, geometric distortions, etc. The final product of the imaging pipeline is one or more image(s) that are flux-calibrated in units of photons/s/pixel against a standard star. Several images can be stacked into a single possibly mosaiced image.

Due to the differences in characteristics between the HAWAII2RG detector used for imaging in the L and M bands and the GeoSnap detector used for the N band, the operational concept for the two imager subsystems are quite different. This induces differences in the way the data have to be reduced.

The GeoSnap detector has more stable gain than AQUARIUS detector, which was still in the baseline at PDR. Chopping is still necessary, albeit at a lower frequency of a few Hz, and a chop/nod technique, which meets the specific ELT requirements (Section {ref}`sssec:nbandsbackgroundsubtracion`), will be employed for background subtraction. As the dark signal is automatically removed when the exposures from the different chop and nod positions are combined no master dark is required for the reduction of science data. The GeoSnap data is also flat fielded.

Observations and reduction of LM band data with the HAWAII2RG detector can proceed as in the near infrared. After dark subtraction and flat-fielding, the background is estimated from a series of dithered science exposures or from exposures on a nearby blank patch of sky.

The association maps for the current designs of the imaging pipelines in LM and N are shown in Figs. {ref}`fig:IMG_LM_Assomap` and {ref}`fig:IMG_N_Assomap`, respectively.

(fig:IMG_LM_Assomap)=

```{assomap} metis_lm_img_wkf

Association map for imaging in the LM band. The figure shows only the primary product created from each recipe; for a full list of products refer to the recipe descriptions in Sect. {ref}`ssec:recipes_img_lm`. The dashed line separates calibration tasks that are done at AIT or infrequently during operations (left) from daily tasks (right).

```

(fig:IMG_N_Assomap)=

```{assomap} metis_n_img_wkf

Association map for imaging in the N band. The figure shows only the primary product created from each recipe; for a full list of products refer to the recipe descriptions in Sect. {ref}`ssec:recipes_img_n`. The dashed line separates calibration tasks that are done at AIT or infrequently during operations (left) from daily tasks (right).

```

(lss:overview)=
## Long-Slit Spectroscopy in L/M- and N-bands
(lss:cascade_overview)=
### The workflow cascades
The purpose of these workflows is to correct or remove contributions from the instrument, telescope, and atmosphere and generate science-grade data products for the L/M- and N-band {ac}`LSS` mode. Since the Geosnap detector is still not fully characterised, we currently assume basically the same reduction cascade for both spectral ranges LM and N, respectively. The major differences at the time being are the subtraction methods for the sky background (nodding in LM, chop-nodding in N band) and the absence of {ac}`WCU` laser sources in the N-band, which are only available during {ac}`AIT` phase to generate a first guess of the pixel-to-wavelength relation. Therefore the first guess wavelength solution in the N-band will be based on that {ac}`AIT` data. As we assume the instrument to be very stable, that approach should be sufficient for the low-resolution N-band spectroscopy. In the LM range, two fixed-frequency lasers ($@3.39$µm and $@5.26$µm) and one tuneable ($4.68....4.78$µm) are foreseen in the {ac}`WCU` to be taken on daily basis (cf. {cite}`METIS-calibration_plan`). Although mainly foreseen to be used for the high-resolution spectroscopy {ac}`IFU` mode, we can use these laser sources for the LM-band {ac}`LSS` as well.

Special emphasis has to be drawn to the effects of the Earth’s atmosphere in several respects:

- Wavelength calibration: Absorption/emission features are intended to be used for the wavelength calibration. Thus, a good knowledge on / identification of these features is crucial for the accuracy of the wavelength calibration.

- Telluric correction: In the MIR regime telluric absorption is one of the most dominant effects visible in spectra. Modelling approaches like `molecfit` heavily rely on accurate atmospheric input profiles, which represent the actual state and composition of the Earth’s atmosphere. This especially applies to the {ac}`PWV` content since this is the most dominant and most variable species. We also include the classical approach for the telluric correction (i.e. deriving the Earth’s atmosphere transmission by means of standard stars) to be able to achieve a good removal of sky emission in case `molecfit` appears to be insufficient.

- Atmospheric dispersion: {ac}`METIS` will have {ac}`ADC`s compensating the effect of atmospheric dispersion. However, for technical reasons there are two fixed ADCs per waveband optimized for two distinct airmasses. This means that the compensation is only partially, leading to two practical effects: (a) wavelength-dependent slit losses, and (b) distortions in both, the spatial and the spectral direction (see {cite}`METIS-ADC_study` for more details). For both, the pipeline needs to correct for. It is foreseen to determine these slitlosses on yearly basis with a separate calibration task (cf. {cite}`METIS-calibration_plan`) and create a slit-loss table to be included in the static calibration database.

Figures {ref}`Fig:LMLssAssomap1` and {ref}`Fig:LMLssAssomap2` show the reduction cascade and the association map for the recipes handling L/M-long-slit spectroscopy data. For the N-band {ac}`LSS` mode the cascade and the data processing table is given in Figs. {ref}`Fig:NLssAssomap1` and {ref}`Fig:NLssAssomap2`.

In general, there are four major steps in each of the two cascades:

- **Preparation steps:** This part contains the recipes which are invoked only rarely, e.g. after major instrument interventions, or on monthly/yearly basis to update the static calibration database. These recipes are therefore not shown in the cascade in Figs. {ref}`Fig:LMLssAssomap1`/{ref}`Fig:LMLssAssomap2` and {ref}`Fig:NLssAssomap1`/{ref}`Fig:NLssAssomap2` and the corresponding data processing tables. In case of the {ac}`LSS` pipeline this concerns the creation of the gain maps/linearity checks (see Section {ref}`sssec:metis_det_lingain`), the determination of the throughput as function of the source position in the across-slit direction (cf. Section {ref}`sssec:adc_slitlosses` and Section "Calibration of slit losses" in Calibration plan {cite}`METIS-calibration_plan`) and the zero position of the chopping mirror (see Section {ref}`sssec:metiscalchophome` and Section “Chopper Home Position” in {cite}`METIS-calibration_plan` for more details).

- **Basic steps**: The basic steps aim for correcting the detector influence, in particular the correction of the dark (if necessary) and the {ac}`RSRF`. Special cases are the linearity correction and (optionally) the persistence subtraction, which are done consecutively in the individual recipes as first two reduction steps on the corresponding raw data.

- **Calibration/correction steps**: This is the main part which incorporates the order trace detection, distortion, wavelength and absolute flux calibration. In case a dedicated {ac}`STD` star is provided, a transmission curve is created for the telluric correction.

- **Post-calibration steps**: After having calibrated spectra at hand, the last step is the telluric absorption correction with `molecfit`, which is the baseline for the time being. This step is omitted in case the user decided not to use the classic approach with a standard star.

```{figure} figures/legend.svg
:name: Fig:LSScascadelegend

Legend of the coloured boxes in the {ac}`LSS` cascades.
```

(Fig:LMLssAssomap1)=

```{assomap} metis_lm_lss_wkf
:part: calib

Part 1 of the reduction cascade and association map for long-slit spectroscopy in the LM bands.

```

(Fig:LMLssAssomap2)=

```{assomap} metis_lm_lss_wkf
:part: science

Part 2 of the reduction cascade and association map for long-slit spectroscopy in the LM bands.

```

(Fig:NLssAssomap1)=

```{assomap} metis_n_lss_wkf
:part: calib

Reduction cascade and association map for long-slit spectroscopy in the N bands.

```

(Fig:NLssAssomap2)=

```{assomap} metis_n_lss_wkf
:part: science

Reduction cascade and association map for long-slit spectroscopy in the N bands.

```

(lss:static_calib)=
### Static calibration database
The static calibration database comprises several data sets, some are updated from time to time:

- {item}`GAIN_MAP_2RG`, {item}`GAIN_MAP_GEO`: These are the detector gain maps of the detectors (2RG=Hawaii2RG, LM-band; GEO=Geosnap, N-band), which are created by the recipe {rec}`metis_det_lingain` (see Section {ref}`sssec:metis_det_lingain`). This recipe is carried out every once in a while (see {cite}`METIS-calibration_plan`) as we assume the detectors to be fairly stable.

- {item}`LINEARITY_2RG`, {item}`LINEARITY_GEO`: These are the coefficients for the correction of the linearity of the individual pixels. Also created by the recipe {rec}`metis_det_lingain` (see Section {ref}`sssec:metis_det_lingain`).

- {item}`LASER_TAB`: The {ac}`WCU` provides laser sources for the first guess of the wavelength solution. The main laser frequencies are fixed ({cite}`METIS-calibration_plan`) and given in a static table.

- {item}`ATM_LINE_CAT`: The main wavelength calibration will be done by means of atmospheric lines, most probably based on the {ac}`HITRAN`[^2]. They are given in a static catalogue. This database is also required by the telluric correction package `molecfit`.

- {item}`LM_SYNTH_TRANS`/{item}`N_SYNTH_TRANS`: For the determination of the continuum of flux standard stars a rough telluric correction is needed. We intend to also offer the possibility to apply static transmission curves for that purpose for performance reasons. These static transmission curves will be determined during commissioning via `molecfit` or by means of the ESO SkyCalc Tool[^3].

- {item}`AO_PSF_MODEL`: Due to the broad wings of the {ac}`PSF` there might be a fraction of the flux falling outside the long slits, leading to some losses. Depending on the stability of the {ac}`AO` performance, these losses might be non-constant and maybe need some correction by estimating width of the {ac}`PSF`. One idea is to incorporate a static {ac}`PSF` model, which is scaled by some {ac}`AO` telemetry data. However, many details on that topic are still unclear. We therefore keep it as placeholder for the time being until it is clarified whether such a correction is necessary.

- {item}`REF_STD_CAT`: Catalogue of standard stars used for the absolute flux calibration and (optionally) the telluric correction. This catalogue contains theoretical models of a set of standard stars (cf. Section {ref}`ssec:tellcorr`).

- {item}`LM_ADC_SLITLOSS`/{item}`N_ADC_SLITLOSS`: It is expected that the fixed positions of the {ac}`ADC` will lead specific slit losses, which also depend on the object’s position in the slit. The throughput as function of the across-slit position of the source is determined in the recipes {rec}`metis_lm_adc_slitloss` and {rec}`metis_n_adc_slitloss` (see Section {ref}`sssec:adc_slitlosses` and {cite}`METIS-calibration_plan`). As these losses are assumed to be very stable, these recipes will be carried out only rarely.

- {item}`ATM_PROFILE` and {item}`LSF_KERNEL`: The telluric correction package `molecfit` requires an atmospheric profile incorporating height information of the temperature, pressure and molecular abundances as input. Currently we use a static profile (equatorial `equ.atm`[^4]) as starting point of the fit of the molecular column densities. In addition, a kernel for the {ac}`LSF` is provided. We intend to determine the kernel during commissioning and use this as input. However, it is still unclear in how far the {ac}`AO` influences that kernel. The current baseline is to use the static {item}`LSF_KERNEL` as starting point for fitting the line spread function.

- {item}`N_LSS_DIST_SOL`/{item}`N_LSS_WAVE_GUESS`: First guess solutions of the N-band LSS mode are static due to the absence of laser sources after {ac}`AIT`. As the instrument is expected to be very stable, these calibration files will be created only once and kept static.

(ssec:overview_ifu)=
## LM IFU: integral-field spectroscopy
In general, the workflow is similar to the {ac}`LSS` mode, except the extensive post-processing stage. The main difference arises from the need to co-add multiple exposures to achieve the full resolution, since pixel scales are different:

- in the along-slice direction, the sampling is sufficient, ie. above the Nyquist rate; at $8.2$ mas per pixel;

- in the across-slice direction, the sampling is below the Nyquist rate at $20.7$ mas per pixel, and dithering/co-adding of multiple exposures is needed.

The ratio of these resolutions shows that at least three exposures shifted by one third of the pixel size are required. The image is then reconstructed on a square pixel grid of $8.2 \times 8.2 \text{mas}^2$.

The exposures are taken in two perpendicular field rotations, so that full resolution is obtained naturally in the along-slice direction and by dithering in the across-slice direction; in the other sequence of three exposures these directions are swapped.

The association map is shown in Fig. {ref}`Fig:IfuAssomap`.

(Fig:IfuAssomap)=

```{assomap} metis_ifu_wkf

Association map for {ac}`IFU` spectroscopy in L- and M-band. The figure shows only the primary products created by each recipe; for a full list of products refer to the recipe descriptions in Sect. {ref}`ssec:IFU_recipes`. The dashed line separates calibration tasks that are done at AIT or infrequently during operations from tasks done daily.

```

(ssec:combinedmodes)=
## Parallel Observing Modes
There are three parallel observing modes:

- Parallel observing mode IMG-LM and IMG-N (Section {ref}`sssec:parallellmnimg`)

- Parallel observing mode LSS-LM and LSS-N (Section {ref}`sssec:parallellmnspec`)

- Parallel observing mode IMG-LM and IFU (Section {ref}`sssec:parallellmnspec`)

The respective templates corresponding to these modes will produce raw data files that can be processed independently by the relevant workflows. That is, the templates will trigger two different recipe cascades, and there are no specific recipes for any of the parallel observing modes.

(sssec:parallellmnimg)=
### Parallel observing mode IMG-LM and IMG-N
There are two specific templates for parallel imaging observations in the LM-band and N-band:

- {tpl}`METIS_img_lmn_obs_AutoChopNod`

- {tpl}`METIS_img_lmn_obs_GenericChopNod`

These templates produce two kind of raw images that are processed independently in either the LM-band or N-band imaging workflow. This fulfills {req}`METIS-7244`.

(sssec:parallellmnspec)=
### Parallel observing mode LSS-LM and LSS-N
There is one specific template for parallel LSS observations in the LM-band and N-band:

- {tpl}`METIS_spec_lmn_obs_AutoChopNodOnSlit`

These templates produce two kind of raw images that are processed independently in either the LM-band or N-band LSS workflow. This fulfills {req}`METIS-7245`.

(sssec:parallellmifu)=
### Parallel observing mode IMG-LM and IFU
Parallel observing mode IMG-LM and IFU is also needed to perform non-common path pointing and aberration correction in {ac}`HCI` modes: real-time monitoring of non-common path aberrations between the {ac}`SCAO` {ac}`WFS` and the {ac}`HCI` elements cannot be performed with the {ac}`IFU` due to slicing and sampling issues.

The IFU pickoff optic is a beamsplitter with a transmission of  10% to the LM imager and a reflectivity of  90% to the IFU. LM-band images can therefore be taken in parallel with the IFU exposures, for any of the IFU templates. The LM-band images and IFU exposures are processed independently. This fulfills {req}`METIS-6072`.

## Workflows

The association matrices described in the previous sections will be converted one-to-one into Reflex or {ac}`EDPS` workflows.

Any interactivity in the workflows is described with the individual recipes.

## Matched FITS keywords

The workflow management system (e.g. {ac}`EDPS`) uses the ‘matched keywords’ to find calibration data when processing data. That is, the system will compare the FITS keywords of the primary input, to the FITS headers of the pool of possible calibration files to use, in order to decide what data to use.

For example, most calibration data has to be taken with the same {fits}`DET.DIT` and {fits}`DET.NDIT` combination as the science data. Several calibration products also need to use the same filter, or the same mask, or the same grism as the science data.

All selections are done on equality. That is, no interpolation between, e.g., {fits}`DET.DIT`, will be done if only an approximate matching data product is found.

The following two tables provide an overview of the matched FITS keywords. Table {ref}`tab:fitskeywordaliasses` defines several high level keyword aliases used for convenience when there are several combinations of instrumental keywords (INS.) which are needed to match with the correct calibration files. These keywords are used in the Matched Keyword descriptions in the recipes in Chapter {ref}`sec:pipeline_recipes`. Table {ref}`tab:fitsmatchedkeywordssummary` summaries the input data, calibration files, and the FITS keyworlds needed to match them for all the recipes listed in Chapter {ref}`sec:pipeline_recipes`. The second defines various high level aliases used for convenience when there are several combinations of instrumental keywords which are needed to match with the correct calibration files.

(tab:fitskeywordaliasses)=

| **Alias** | **Description** | **FITS keywords** |
|:---|:---|:---|
| {fits}`DRS.FILTER` | Filter Information (LM or N) | value of {fits}`INS.OPTI10.NAME` or {fits}`INS.OPTI13.NAME` |
| {fits}`DRS.NDFILTER` | ND Filter information | value of {fits}`INS.OPTI11.NAME` or {fits}`INS.OPTI13.NAME` |
| {fits}`DRS.SLIT` | Slit Information (LM or N) | value of {fits}`INS.OPTI3.NAME` and {fits}`INS.OPTI12.NAME` or {fits}`INS.OPTI9.NAME` |
| {fits}`DRS.MASK` | Mask information for Coronagraphy | value of {fits}`INS.OPTI1.NAME`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI5.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI12.NAME` |
| {fits}`DRS.PUPIL` | Pupil information | value of {fits}`INS.OPTI15.NAME` or {fits}`INS.OPTI16.NAME` |

FITS keyword aliases

(tab:fitsmatchedkeywordssummary)=

```{matched-keywords}

```

[^1]: Dithering for background subtraction + IFU_APP will not be practical due to AO halo.

[^2]: <https://hitran.org/>

[^3]: <https://www.eso.org/observing/etc/bin/gen/form?INS.MODE=swspectr+INS.NAME=SKYCALC>

[^4]: <https://eodg.atm.ox.ac.uk/RFM/atm/>
