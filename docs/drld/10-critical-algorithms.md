(sec:critical_algorithms)=
# Critical algorithms
This section summarizes the status of the critical algorithms that were identified in the Data Reduction Library Specifications document {cite}`DRLS` at PDR. Note that ‘critical’ in this context stands for ‘needs prototyping’, and ‘non-critical’ below does not mean ‘unimportant’, just that there is a reason for not needing a prototype.

1.  Persistence correction ({ref}`ssec:criticalpersistencecorrection`)

    - *Reason at PDR*: Persistence is a major issue in modern IR detectors, and the determination of this pattern relies on observations previously done, which might arise from completely other observing runs and are therefore proprietary.

    - *Status at FDR*: The persistence correction algorithm will be developed by ESO, making the part in the Data Reduction Library non-critical.

    - *Prototype delivery*: None

2.  Detector Masks ({ref}`ssec:criticaldetetctormasks`)

    - *Reason at PDR*: Reason unknown.

    - *Status at FDR*: Standard procedures apply, therefore not critical.

    - *Prototype delivery*: None.

3.  Bad pixel determination ({ref}`ssec:criticalbadpixeldetermination`)

    - *Reason at PDR*: Reason unknown.

    - *Status at FDR*: Standard procedures apply, therefore not critical.

    - *Prototype delivery*: None.

4.  Background subtraction ({ref}`ssec:criticalbackgroundsubtraction`)

    - *Reason at PDR*: A proper background correction is essential to ensure accurate photometric and spectroscopic analysis of the observed sources because observations in the mid-infrared are affected by the high sky and telescope background.

    - *Status at FDR*: Standard subtraction techniques (dithering, chopping and nodding) will be used, which do not require prototyping. More complex algorithms that would have required prototypes, e.g. involving principal component analysis, have been ruled out since PDR.

    - *Prototype delivery*: None

5.  LSS Wavelength calibration and distortion correction ({ref}`ssec:criticalwavelengthanddistortionlss`)

    - *Reason at PDR*: A new algorithm is necessary for wavelength calibration and distortion correction for LSS.

    - *Status at FDR*: We will use the algorithms from PyReduce.

    - *Prototype delivery*: An adaptation of the PyReduce package.

6.  {ac}`IFU` Wavelength calibration and distortion correction ({ref}`ssec:criticalwavelengthanddistortionifu`)

    - *Reason at PDR*: A new algorithm is necessary for wavelength calibration and distortion correction for IFU.

    - *Status at FDR*: Use the same algorithms as for LSS (PyReduce), but via their incarnation in the CRIRES pipeline.

    - *Prototype delivery*: A JuPyter-notebook with instructions to call the CRIRES pipeline and example input/output files.

7.  Telluric correction ({ref}`ssec:criticaltelluriccorrection`)

    - *Reason at PDR*: Telluric correction, i.e. the removal of absorption features arising in the Earth’s atmosphere, is a critical issue as the imprint of molecular species present in our air may vary on different timescales down to minutes due to changes in their composition and their amount.

    - *Status at FDR*: We either use molecfit or a telluric standard star. Both ways are well proven, and therefore we will not deliver a prototype.

    - *Prototype delivery*: None.

8.  Error propagation ({ref}`ssec:criticalerrorpropagation`)

    - *Reason at PDR*: Error propagation is important.

    - *Status at FDR*: The {ac}`HDRL` provides standardized mechanisms for error propagation; prototyping is therefore not necessary.

    - *Prototype delivery*: None.

9.  N-band image restoration ({ref}`ssec:criticalnbandimagerestoration`)

    - *Reason at PDR*: There is no standard algorithm for extended sources.

    - *Status at FDR*: The science drivers (AGN and circumstellar disks) are compact enough to treat as point-like, using the VISIR algorithm for compact sources. Extended diffuse objects will be observed with large chop-offset for background subtraction and thus no specific algorithm is necessary.

    - *Prototype delivery*: None.

10. IFU image and cube reconstruction ({ref}`ssec:criticalifuimageandcubereconstruction`)

    - *Reason at PDR*: Due to the width of the slices in the LM integral-field spectrograph of $20.7\,\mathrm{mas}$, the PSF is undersampled in the across-slice direction, and there is no known cube reconstruction algorithm.

    - *Status at FDR*: A prototype algorithm is implemented in Python.

    - *Prototype delivery*: Python package.

11. IFU data rate ({ref}`ssec:criticalifudatarate`)

    - *Reason at PDR*: For very bright sources, short exposures result in high data rates which may present a problem for the observatory pipeline which has to deal with the data in real time.

    - *Status at FDR*: The data rate is under control and does not require prototyping.

    - *Prototype delivery*: None.

The following additional critical algorithms were identified in the period between PDR and FDR:

1.  ADI algorithm ({ref}`ssec:criticaladialgorithm`)

    - *Reason at FDR*: Considering many of the science cases for METIS are focusing on direct imaging / high contrast imaging we deem it critical that we demonstrate that METIS-like data can be ADI-reduced without major issues.

    - *Status at FDR*: ADI algorithms for all HCI observing modes are known from literature, however considering many METIS science cases fall under HCI we demonstrate prototype ADI algorithms for the focal-plane and pupil-plane coronagraphs as well ADI+SDI for the partially undersampled {ac}`IFU` with METIS-like simulated data.

    - *Prototype delivery*: Python package.

(ssec:criticalpersistencecorrection)=
(sec_persistence_correction)=
## Persistence correction
 Persistence is a major issue in modern IR detectors, in particular in the Hawaii2RG devices (HgCdTe based, see Fig. {ref}`fig:h2rg_persistence` \[taken from LBT website[^1]\]). This detector type also shows significant differences between the individual chips. Fortunately, this pattern can be corrected via simple subtraction as a very first step. The calculation of the peristence correction is implemented in {rec}`metis_det_persistence`. The GeoSnap detector is expected to not suffer from persistence (see {cite}`Leisenring_2023`).

```{figure} figures/L2persistence.png
:name: fig:h2rg_persistence

Example for the persistence effect (Courtesy of LBT website^{ref}`fn:persistence`^)
```

However, since the determination of this pattern relies on observations previously done, this approach requires access to these data, which might arise from completely other observing runs and are therefore proprietary. Therefore, the avoidance of persistence, i.e. a sophisticated planning / persistence management should be one of the major goals for the planning of the observations and the operational concept. In case a persistence correction is required, a subtraction of a persistence map ({item}`PERSISTENCE_MAP`) is foreseen in any individual recipe. This map is created by the recipe {rec}`metis_det_persistence` (cf. Section {ref}`rec:metis_det_persistence`) , which is carried out by {ac}`ESO` and relies on the algorithm provided by {ac}`ESO`.

Calibration data where the flux is controlled (e.g. dark and flat) can be taken such that they should not be affected by persistence. It should therefore under normal circumstances not be necessary to correct the persistence in those observations. However, the persistence correction algorithm will indeed not perform any correction if it determines that an exposure is not affected by persistence. It is therefore harmless to include the persistence correction anyway. All recipes that have raw data as input include a persistence correction step for consistency and flexibility.

(ssec:criticaldetetctormasks)=
## Crosstalk Correction via Detector Masks
In METIS, H2RG detectors are used as system detectors. However, H2RG systems are known to produce crosstalk (or ghost signal) in a readout image. In MATISSE, a physical 32-pixel wide mask was installed at the edge of its Aquarius detector (see Figure on page 8 in {cite}`matisse_minutes`). For the METIS detectors similar masks (Fig. {ref}`fig:detmasks`) as in MATISSE are foreseen in order to correct for crosstalk (cf. Polarion {req}`METIS-3091`, {req}`METIS-3093` and {req}`METIS-9194`).

Crosstalk arises from the shared series buses in the detector readout electronics (see Fig. {ref}`fig:crosstalk2` and Figure on page 8 in {cite}`matisse_minutes`).

In {cite}`matisse_minutes`, the correction is described as follows:

> Cross-talk correction is done in two steps using the masked pixels in the vertical direction, which are equivalent to two masked outputs.
>
> - Step 1 : Use the masked pixels to correct bias offsets between series buses.
>
> - Step 2 : Pixels are corrected using the corresponding masked pixels in terms of raw number in the two vertical masked outputs.

Fig. {ref}`fig:detmasks` taken from {cite}`matisse_minutes`, the minutes of a detector meeting between the METIS and MATISSE consortia held in May 2017 in Bonn.

```{figure} figures/detmasks.png
:name: fig:detmasks

Aquarius detector masks as realised in MATISSE ({cite}`matisse_minutes`, courtesy of S. Mouzali).
```

```{figure} figures/crosstalk2.png
:name: fig:crosstalk2

Correction for the crosstalk ({cite}`matisse_minutes`, courtesy of S. Mouzali).
```

The {req}`METIS-3093` mentioned the detector artifacts in general and the masked regions can be also used to correct those artifacts. MATISSE has dealt with the detector masks adequately and the same procedures will be used for  METIS; a prototype is therefore not made.

(ssec:criticalbadpixeldetermination)=
## Bad pixel determination
Bad pixels are an issue in any detector and have to be monitored and stored. This is usually done with the help of DARK and FLATFIELD frames. Cold/hot pixels can be identified by using DARKS since they have pixel values which are far from an expected values (e.g. median value). Non-linear pixels can be detected with illumination flats, that is, the detector is illuminated uniformly by a flatfield source. Using several exposure times / flux levels, non-linearities in pixels can be found by fitting polynomials to each individual pixel.

Each processed data product will contain a data quality extension for each data extension (Section {ref}`sssec:processeddataextensions`), including calibration data products. Note that every science product will need its own bad pixel map, to keep track of pixels affected by persistence. Having an extra data quality extension will therefore not significantly affect the data volume.

It is therefore not necessary to have a dedicated data product for the bad pixels; the propagation of bad pixels through the pipeline can be done by copying (XOR-ing) the bits of the data quality layer of the calibration data into the data quality layer of the data that is being processed. Nevertheless, it can be useful to have such a data product, and several recipes can therefore have a {item}`BADPIX_MAP_det` as output or input anyway.

We will use a bad pixel classification similar to the convention introduced in the X-Shooter Pipeline Manual (cf. Section 11.3 in {cite}`xshooter_manual`), adapted to our needs.

(ssec:criticalbackgroundsubtraction)=
## Background subtraction
Observations in the mid-infrared are affected by the high sky background, the telescope background, and detector variations and non-linearities. A proper background correction is thus essential to ensure accurate photometric and spectroscopic analysis of the observed sources. As METIS will face an unprecedented level of complexity in the background subtraction due to

1.  the high background dominated by the large number of warm mirrors,

2.  the internal chopping, and

3.  the complexities of nodding with an AO-corrected instrument,

a dedicated research project has been started to better understand the origin of chop-residuals and to evaluate chop-only background removal strategies.

Nevertheless, standard subtraction techniques (dithering, chopping and nodding) will be used, which do not require prototying. More complex algorithms that would have required prototyping, e.g. involving principal component analysis, have been ruled out since {ac}`PDR`.

(sssec:lmbandsbackgroundsubtracion)=
### LM bands
Small ($< 5 ″$) and slow (1 min timescale) dithered offsets of the field with respect to the LM IMG or {ac}`IFU` detector are expected to be performed by the METIS-internal chopper mirror. The pipeline will determine the sky background from the dithered images and produce background maps without the sources and background-subtracted versions of the maps with the sources. For In-field-dithering, this is done by determining a flux scaling factor for each “dither” position, aligning the exposures (by either using a 2d cross-correlation routine on bright sources or by using the offset values applied to the chopper), scaling the frames to a common median and removing objects by rejecting the highest and lowest pixels. The remaining pixels are then averaged, or medianed, to produce the sky frame which is then scaled to match the median of the object frame before being subtracted. The sky subtraction is further improved by following the previous steps to produce the combined image to locate all the sources. Then the background frames are combined again while excluding the sources positions. The best approach to determine the flux scaling factor of each dither exposure is yet to be determined (e.g. by median scaling or by a 2D/PCA approach based on {cite}`Hunziker2018`). The pipeline would also support sky subtraction using separate sky images for out-of-field dithering modes, i.e. when the observed field is crowded or full of extended emission. The background determination is implemented in {rec}`metis_lm_img_background`.

(sssec:nbandsbackgroundsubtracion)=
### N bands
To ensure proper background sampling at the longer wavelengths, small ($< 5 ″$) and fast ($\approx 10 \mathrm{Hz}$) chopping offsets of the field with respect to the N IMG detector are expected to be performed by the METIS-internal chopper mirror. The chopping residuals from the previous step will be corrected by nodding the telescope to a different position and repeating the same chopping procedure.

A 3-point parallel nodding sequence is followed, which should give a higher {ac}`SNR` than the 2 point pattern used in e.g. VISIR (cf. {cite}`METIS-operational_concept`).

The pipeline will determine the sky background from the chopped and nodded images and produce background maps without the sources and background-subtracted versions of the maps with the sources. For each nodding cycle the subsequent chop-cycle frames are subtracted from each other (mean of on-source frames minus mean of off-source frames) resulting in a single chop-difference frame, i.e. nod half-cycle frame. Then for subsequent nodding cycles the nod half-cycle frames are subtracted from each other resulting in a nod-difference frame. The mean of all nod-difference frames is the final background-subtracted image. Additionally, the optimal extraction (PSF-weighting) will be used to subtract the positive/negative source images from the final background-subtract image (2/3/4 depending on the relative chopping/nodding directions) to produce a single stacked image of the sources of interest.

There might be extensive spatial modulation (dithering) within a nod half cycle. That is, the 3-point chop pattern is repeated a few times, then the central position is moved slightly after which the 3-point chop pattern is repeated. This is done several times in a nod-half cycle, and then repeated in the same pattern in the other nod position after the nod is performed. This is to mitigate the (many) bad/hot pixels in the GeoSnap array, therefore chop-cycle frames will be subtracted such that the bad pixels can be worked around.

The algorithm is implemented in {rec}`metis_n_img_chopnod`.

(ssec:criticalwavelengthanddistortion)=
## Wavelength calibration and distortion correction
The wavelength calibration and distortion correction critical algorithm is split in a LSS part (Section {ref}`ssec:criticalwavelengthanddistortionlss`) and an IFU part (Section {ref}`ssec:criticalwavelengthanddistortionifu`).

(ssec:criticalwavelengthanddistortionlss)=
### LSS Wavelength calibration and distortion correction
The {ac}`MIR` range is dominated by thermal and line emission in the Earth’s atmosphere. These emission lines can be used to determine both the curvature/tilt-distortion of the LSS spectrograph and subsequently the wavelength calibration. We adapt the PyReduce package {cite}`pis21` employing state-of-the-art functions for optimal extraction of echelle spectra. The package works successfully on several ESO instruments and has been adopted for the CRIRES+ pipeline. In the following sections we assess its functionality on simulated {ac}`METIS`  spectroscopic data.

(sec:pyred_mic)=
#### Implementing METIS in PyReduce
PyReduce {cite}`pis21` is an open source Python implementation[^2] (with some C components) of the IDL-based REDUCE pipeline {cite}`pis02`. The package supports data reduction of several echelle spectrographs, e.g. CRIRES+, HARPS, and can be optimized to work on any instrument, also on a long slit spectrograph as in the case of {ac}`METIS`. In order to adapt PyReduce to work on simulated {ac}`METIS` {ac}`LSS` data, we created a custom instrument class and defined all the needed parameters to run PyReduce within a single script (Method 1[^3]). This provided a quick way to finding the needed settings to run the package successfully on {ac}`METIS` data before a complete implementation is done following Method 2. The full implementation requires several configuration files:

- Custom instrument class (`metis.py`) serving several functions such as loading a json file (`load_info`) with FITS header information, finding and sorting files (`sort_files`) for the different reduction steps, modifying fits header information (`add_header_info`), finding the wavelength calibration guess file (`get_wavecal_filename`) etc.

- Header keyword map (`metis.json`).

- PyReduce runtime configuration file (`settings_metis.json`).

- Wavelength calibration initial guess file (e.g. `metis_lss_m_2D.npz`) containing a numpy recarray called `cs_lines` which includes information on the detector positions of the wavelength calibration lines.

  More details in Sect. {ref}`sec:critalg_wavecal`.

- PyReduce runtime script (`metis_example.py`), in which the user defines where the data are located, which {ac}`METIS` {ac}`LSS` mode to use ($L$, $M$, or $N$-band), PyReduce steps to run, and where they could change any parameter pertaining to PyReduce steps before inserting them into the file `settings_metis.json`.

Placing the above files in their respective PyReduce folders enables PyReduce to run {ac}`METIS` ScopeSim simulated files as any other instrument. PyReduce performs many functions when reducing spectroscopic data including basic data reduction like bias determination, flatfielding, continuum fitting. Here we investigate mainly the steps relevant to the mentioned critical algorithms: `"curvature", and "wavecal"`.

#### Simulated input ‘raw’ data

To demonstrate the feasibility of adopting PyReduce algorithms to {ac}`METIS` purposes we use data simulated with ScopeSim for all three {ac}`LSS` modes ($L$, $M$, or $N$-band) for the $8000~\mathrm{mas} \times 19~\mathrm{mas}$ slit (see Fig. {ref}`fig:lmn_layout`).

Then header keywords of the simulated data were added/modified to enable PyReduce to sort the individual files according to `metis.json`. Here we list the files - listed here for the case of $L$-band but similarly for the $M$ and $N$-bands - that are used to operate PyReduce, which can be downloaded from[^4]:

- `lss_l_thermal.fits`: spectroscopic flat field (Fig. {ref}`fig:ff`)

- `lss_l_pinholes.fits`: pinhole frame with the flat field (Fig. {ref}`fig:pinh`)

- `lss_l_sky.fits`: sky emission line spectrum covering the full slit (Fig. {ref}`fig:sky`)

```{figure} figures/LSS_CrtAlg_files/METIS_LSS_SpectralLayout_px.png
:name: fig:lmn_layout

**Spectral layout of the METIS LSS mode of all three supported bands**: The spectral layout is shown here for all three {ac}`LSS` bands as taken from the corresponding trace files - after transforming from mm to px coordinates- from the {ac}`METIS` IRDB for a slit length of 8 arcsec.
```

:::{figure-md} fig:ff
![](figures/LSS_CrtAlg_files/lss_l_thermal.fits.png) ![](figures/LSS_CrtAlg_files/lss_m_thermal.fits.png) ![](figures/LSS_CrtAlg_files/lss_n_thermal.fits.png)

Long-slit spectroscopic flat field frames for {ac}`LSS` $L$-, $M$-, and $N$-bands.
:::

:::{figure-md} fig:pinh
![](figures/LSS_CrtAlg_files/lss_l_pinholes.fits.png) ![](figures/LSS_CrtAlg_files/lss_m_pinholes.fits.png) ![](figures/LSS_CrtAlg_files/lss_n_pinholes.fits.png)

Pinholes with the flat field frames for {ac}`LSS` $L$-, $M$-, and $N$-bands.
:::

:::{figure-md} fig:sky
![](figures/LSS_CrtAlg_files/lss_l_sky.fits.png) ![](figures/LSS_CrtAlg_files/lss_m_sky.fits.png) ![](figures/LSS_CrtAlg_files/lss_n_sky.fits.png)

Sky emission line spectrum frames for {ac}`LSS` $L$-, $M$-, and $N$-bands.
:::

(sec:pryred_install)=
#### Installing and running PyReduce
For the purpose of this report, we set up a git repository of a version of PyReduce adapted to work on simulated {ac}`METIS` data. This package can be downloaded from <https://github.com/nadsabha/PyReduce_ELT> or installed via Python 3 pip command:\
`pip install git+https://github.com/nadsabha/PyReduce_ELT`\
The package includes a README file with instructions pertaining to running PyReduce on {ac}`ELT` data and links to the needed input data (`README.md`).

(sec:critalg_orderdet)=
#### Order detection
```{figure} figures/LSS_CrtAlg_files/Figure_4.png
:name: fig:fig3

**PyReduce output**: Slit traces. Left panel: The fitted order polynomials overlaid on the image of the spectroscopic flat field with the pinholes. Right: The fitted order polynomials overlaid on the detected clusters for the order traces. For {ac}`METIS` data, only the central polynomial fit, corresponding to the center or mid-line of the trace, is returned and used in the subsequent steps. Shown here for the case of {ac}`LSS` $M$-band.
```

The details of how PyReduce handles the detection of the spectroscopic orders is described in Sect. {ref}`ssec:orderhandling` and {cite}`pis02,pis21`. PyReduce rotates the images by 90 degrees counter clockwise to align the wavelength dispersion direction along the x-axis and performs the order detection on the pinhole frame with the flat field lamp. Clusters of neighboring pixels belonging to an order trace are identified and merged together according to predefined criteria. In the case of {ac}`METIS`, a total of thirty three polynomials (one per each pinhole) are fitted as order traces for each slit trace on the detector. These correspond to the pinhole positions of the flat field frame, see Fig. {ref}`fig:fig3`. To correctly extract the slit trace, the main routine `reduce.py` is modified to return only the polynomial fit of the central pinhole as the slit trace on the detector, i.e. fit number 17 (or 16 as per Python convention counted from bottom to up). This allowed a correct extraction of the traces in preparation for the curvature determination step. The order trace fits are stored in the PyReduce output file `metis_lss_m.ord_default.npz` under `orders` and `column_range` recarrays.

(sec:critalg_orderrect)=
#### Slit curvature
PyReduce determines the slit curvature by identifying wavelength calibration spectral lines in the extracted order trace and fits the tilt and shear of each order along the image (1st order curvature and 2nd order curvature, respectively). More details on how the package handles slit curvature is discussed in Sect. {ref}`ssec:orderhandling` and {cite}`pis21`.

Figures {ref}`fig:fig10` & {ref}`fig:fig10_z` shows the spectral lines used for the curvature determination overlaid by the fitted tilt and shear marked in red lines. The x-axis corresponds to the y-axis on the original fits images (Fig {ref}`fig:sky`), while the y-axis of Fig. {ref}`fig:fig10` refers to the order trace number on the detector as PyReduce extracted it. Order 0 is the slit trace of the long slit. The order curvature polynomial fits are stored in the PyReduce output file `metis_lss_m.shear.npz` under `tilt` and `shear` recarrays.

```{figure} figures/LSS_CrtAlg_files/Figure_10.png
:name: fig:fig10

**PyReduce output**: Slit curvature determination. The spectral lines used for the curvature determination are overlaid by the extracted tilt and shear fits marked in red lines. Shown here for the case of {ac}`LSS` $M$-band.
```

```{figure} figures/LSS_CrtAlg_files/Figure_10_z.png
:name: fig:fig10_z

**PyReduce output**: Zoomed in version of Fig. {ref}`fig:fig10`.
```

(sec:critalg_wavecal)=
#### Wavelength calibration
The algorithm for the wavelength calibration strategy is described in Sect. {ref}`ssec:wavecal` and in {cite}`pis02,pis21`. Here we describe and assess the performance of PyReduce.

```{figure} figures/LSS_CrtAlg_files/Figure_12.png
:name: fig:fig9

**PyReduce output**: Wavelength calibration extracted spectrum. Shown here for the case of {ac}`LSS` $M$-band.
```

After the order tracing, extraction and curvature (tilt and shear) determination, PyReduce can proceed with extracting a wavelength calibration spectrum for each order (here only one since we have an {ac}`LSS` mode) from the wavelength calibration frame (`lss_m_sky.fits`, Fig. {ref}`fig:fig9`). The order spectrum is then compared to the wavelength calibration guess file `metis_lss_m_2D.npz` of the {ac}`LSS` $M$-band. The `npz` file includes a numpy recarray called `cs_lines` which lists mainly the wavelengths of the calibration reference lines, the x-pixel positions for start, center, and the end of each of the line traces on the detector, and the corresponding order as per PyReduce detection convention (here is zero in the case of {ac}`METIS` {ac}`LSS`). The list of reference lines and their positions on the detector was obtained by cross-matching their wavelengths with the optical design spectral layout of {ac}`METIS` {ac}`LSS` for each band as obtained from the {ac}`METIS` IRDB[^5] and implemented in ScopeSim (e.g. `TRACE_LSS_M.fits`, see also Figure {ref}`fig:lmn_layout`). PyReduce then performs a cross-correlation to determine any offset between the reference (green lines) and the observation (red lines) as shown in PyReduce intermediate output file in Fig. {ref}`fig:fig13_lines`.

```{figure} figures/LSS_CrtAlg_files/Figure_13.png
:name: fig:fig13_lines

**PyReduce output**: Lines used for the wavelength calibration. The reference lines (green) and the observed lines (red) are aligned to each other for each order, where the green reference lines are shown to the top of the red observed line. Shown here for the case of {ac}`LSS` $M$-band.
```

Wavelength calibration residuals are then calculated for matching lines and a wavelength solution is found. The wavelength solution for {ac}`METIS` {ac}`LSS` is found by fitting a 2D polynomial, with degrees of 4 and 4 in the dispersion and the spatial direction, respectively. Figure {ref}`fig:fig12` bottom panel shows the 2D wavelength solution of the extracted slit trace where it can be seen that the wavelength range and increment of the trace match the spectral layout on detector one as seen in Fig. {ref}`fig:lmn_layout`. The wavelength calibration spectrum is shown in the top panel of Fig. {ref}`fig:fig12`. The wavelength calibration spectrum is stored in the PyReduce output file `metis_lss_m.thar_master.fits` and the corresponding wavelength solution in `metis_lss_m.thar.npz` recarrays `wave` and `coef`, while a modified list of the wavelength calibration lines is returned in `linelist` indicating which line was used in the fitting procedure.

```{figure} figures/LSS_CrtAlg_files/Figure_15.png
:name: fig:fig12

**PyReduce output**: Top: Wavelength calibration spectrum for {ac}`LSS` $M$-band. Bottom: 2D wavelength solution of PyReduce order 0 ({ac}`LSS` slit trace). The x-axis (Column) refers to the y pixel of the detector image in Fig. {ref}`fig:lmn_layout`.
```

```{figure} figures/LSS_CrtAlg_files/SKYCALC_LSS_override.fits.png
:name: fig:sky_spec

**Input sky spectrum over the wavelength range covered by {ac}`METIS` {ac}`LSS` modes**: The sky spectrum is taken from {ac}`METIS` IRDB file `SKYCALC_LSS_override.fits`.
```

```{figure} figures/LSS_CrtAlg_files/Residuals_m.png
:name: fig:r_m

Residuals of the wavelength calibration for {ac}`LSS` $M$-band. The top panel displays the input sky spectrum. The extracted wavelength calibration spectrum is shown in the middle panel. The bottom panel shows the residuals of the wavelength calibration divided by the $FWHM$ of each respective line. The vertical dotted lines are the reference wavelengths of the input sky emission lines.
```

```{figure} figures/LSS_CrtAlg_files/Residuals_m_z.png
:name: fig:r_m_z

Zoomed in version of Fig. {ref}`fig:r_m`.
```

##### Wavelength calibration accuracy

(sec:critalg_wavecal_acc)=

To assess the accuracy of the wavelength solution, the extracted wavelength calibration spectrum is compared to the input sky spectrum `SKYCALC_LSS_override.fits` from {ac}`METIS` IRDB (see Figure {ref}`fig:sky_spec`). The sky spectrum is based on Skycalc, which is in turn based on HITRAN[^6]. Figures {ref}`fig:r_m` & {ref}`fig:r_m_z` middle panel show the spectrum extracted by PyReduce. The vertical dashed lines indicate the reference wavelength of each detected calibration sky line. The bottom panel shows the residuals between the reference wavelength and fitted wavelength (line center) of each detected calibration line divided by its $FWHM$. As can be seen, the calculated residuals are within $\pm 0.1 \times~FWHM$ for most lines.

#### Summary

We showed that the PyReduce package (currently part of CRIRES+ pipeline) can be adapted to work on simulated {ac}`METIS` {ac}`LSS` data in all bands by creating the needed PyReduce files and tweaking the parameters used for each of the reduction steps (see linked package). All three steps of order detection, curvature determination, and wavelength calibration are successfully implemented. Further tweaking of certain parameters may be needed to improve the individual steps.

(ssec:criticalwavelengthanddistortionifu)=
### IFU distortion correction
The following is a summary of the steps that were taken to apply the CRIRES+ data reduction to simulation the METIS LMS IFU.

- ScopeSim runs

- Insert data into CRIRES frames

- Order tracing

- Tilt determination

- Extracting 1D spectra

- Assigning Wavelength and spatial scale to pixels in 2D spectra

#### ScopeSim

As of April 2022, when these simulations were carried out, the release-version of the simulator did not support the IFU mode of METIS. Therefore a development version of the LMS-branch was installed, after instructions from the team. The script that creates the frame with the sky spectrum is called `lms_sky.py` and does very little besides calling the simulator with default arguments, and instructing it to set the central wavelength of the spectrograph to arbitrary $3.55$ micron. In addition, it retrieves the wavelength scale from one of the slices, in order to later ingest it into the CRIRES-pipeline.

#### CRIRES DRS

The upgraded CRIRES is a cross-dispersed echelle slit-spectrograph for the near-infrared bands YJHKLM. It uses three of the same HAWAII2RG detectors that METIS will use four of. The fact that CRIRES images several spectral orders while METIS does slices of spatial regions, is no hindrance to applying the same methods for finding the location and shape of each order/slice in the detector grid, and to determine the orientation of the “slit”.

The CRIRES DRS is a standard ESO-pipeline that was developped from scratch for the upgraded instrument and is in operation since late 2021. It can be installed from the usual sources for ESO pipelines on their website, no particular version is needed for this exercise since the basic algorithms have not changed.

ScopeSim produces frames for all four of the LMS detectors. Simply ignoring the fourth, the pixel values were copied into a raw frame CRIRES, thus preserving its headers and replacing the data.

#### Order tracing

By “trace” we mean the polynomial in detector coordinates (x,y) that describes the mid-line of the spectral order. This is done by smoothing and thresholding the sky frame (which has enough continuum) in order to distinguish in-order from inter-order pixels. Continuous clusters of in-order pixels are then fitted with a second-degree polynomial. The command executed was

    # esorex cr2res_util_trace trace_sky.sof

where `trace_sky.sof` contains only one line, pretending the sky frame is a FLAT (which is what is usually used for tracing)

    CIRES_sky.fits FLAT

The output file is `CIRES_sky_tw.fits` which is a table that now has the traces for each slice. In addition to the mid-line, it also has the polynomials for the upper and lower edges of each slice.

#### Slit tilt

Next up is measuring the orientation of the “slit” in each slice, i.e. the tilt of spectral lines w.r.t. the detector columns. Using the trace from the previous step, each slice gets rectified by shifting columns by integer values according to the trace.

Then a peak-finder is run on each row to find spectral lines, which are then fitted with Gaussians to determine their line centers. Comparing how the line-centers change with detector rows, allows us to fit the slit tilt as a polynomyal P(y). In order to reject outliers and ensure a smooth change in the tilt, the *coefficients* of the tilt polynomials are then each fit as P(x).

These coefficients are saved in an updated FITS-table, called `CIRES_sky_tw_tw.fits`. Using the included script that evaluates the polynomials and plots them on top of the sky frame, we can have a look at the result.

    %run show_trace_curv.py CIRES_sky_tw_tw.fits CIRES_sky.fits
    # (This plots only the top row of two detectors)

![](figures/LMS_distortion_files/LMS_distortion_7_0.png)

\

    # Zooming in allows to perceive the tilt in the regularly plotted vertical lines that align with the data.
    from IPython.display import Image, display
    display(Image(filename='lms_sky_tracetilt_zoom.png'))

![](figures/LMS_distortion_files/LMS_distortion_8_0.png)

\

    tilts = fo('CIRES_sky_tw_tw.fits')[1].data['SlitPolyB']
    tilts

    array([[-1.45030918e-02,  4.97644175e-06, -8.81093015e-10],
           [-1.71465266e-02,  1.19526702e-05, -4.11230539e-09],
           [-1.60470680e-02,  9.62834066e-06, -2.46179182e-09],
           [-1.56843290e-02,  1.04739179e-05, -3.39557250e-09],
           [-9.89049691e-03, -7.80064422e-07,  1.55907143e-09],
           [-1.37041189e-02,  7.36109573e-06, -1.76092183e-09],
           [-1.21335419e-02,  3.73431498e-06,  3.62338925e-10],
           [-9.88651568e-03,  1.90595104e-06,  9.70922842e-10],
           [-1.25626738e-02,  9.42000943e-06, -3.06478176e-09],
           [-1.23701034e-02,  4.81279417e-06,  6.75878571e-10],
           [-1.30267035e-02,  9.46268944e-06, -2.61068479e-09],
           [-9.47728454e-03,  3.20871517e-06,  1.27630431e-09],
           [-1.29999200e-02,  1.02179873e-05, -1.89150864e-09],
           [-1.04358752e-02,  2.52729614e-06,  1.30881039e-09]])

When we evaluate one of the polynomials at the detector edges and center, we find that the slit angle varies between 0.5 and 0.9 degrees.

    dx=np.polyval(tilts[3][::-1],[1,1024,2048]) # reverse order of coeffs in python
    dx

    array([-0.01567386, -0.00851955, -0.00847581])

    np.degrees(np.arctan(dx)) # Tilt angles

    array([-0.89797241, -0.48812261, -0.48561642])

    dx*80 # pixel difference between top and bottom of a slice, ~80pix high

    array([-1.25390868, -0.68156423, -0.67806467])

#### Extracting into 1D spectra

Before we use the “TW”-table from above to extract 1D-spectra, we need to fix the wavelength scale that is also part of the table (TW stands for TraceWave-table in CRIRES-lingo), because otherwise the spectra would have a totally wrong wavelengh scale. For simplicity, the numbering of the METIS slices was not matched with the CRIRES numbering of orders, instead we set the wavelength of one slice (saved into `lam_1.npy` by the script above) for all spectra of the same detector.

    tw=fo('CIRES_sky_tw_tw.fits')
    for detec in [1,2]:
        lam=np.load('lam_%d.npy'%detec)
        x=np.arange(len(lam))+1 
        p=np.polyfit(x,lam,2)[::-1]
        print(p)
        for row in tw['CHIP%d.INT1'%detec].data:
            row['Wavelength']=p
    tw.writeto(tw.filename(),overwrite=True)

    [ 3.55110788e+00  1.28761289e-05 -5.17343629e-11]
    [ 3.52304458e+00  1.29677244e-05 -2.01943107e-11]

The following command runs the optimal extraction which collapses the full height of each slice into a 1D-spectrum, taking the trace and slit tilt into account and iterating to minimize the residual error. (We arbitrarily select “order \#3”; again this is CRIRES-numbering and has no meaning for the purpose of this exercise.)

    # esorex cr2res_util_extract --detector=1 --order=3 --trace=1 extract_sky.sof

Now we can plot the spectrum from SkyCalc, that was used by ScopeSim, against the our extracted spectrum. For size considerations, the input sky spectrum is not included in this package and we display the pre-made figure here.

    display(Image(filename='lms_skyrecover.png'))

![](figures/LMS_distortion_files/LMS_distortion_17_0.png)

\

In blue the input spectrum, in orange and green the spectra from the two detectors that cover the slice. Vertical offset and scaling are arbitrary. The slight offset in wavelength is due to the mismatch in slice number between the assigned wavelength and the one that got extracted. This nicely illustrates the task of the wavelength calibration, namely to determine this shift by cross-correlation, but this in not part of the current exercise.

(d-spectra)=
#### 2D spectra
Collapsing slices (or parts of one) into 1D spectra is certainly useful, not the least for calibrations. But METIS is all about spatial resolution, of course, so this whole exercise would be incomplete without assigning to each pixel a wavelength and a speatial coordinate along the slice. Luckily, this is quite straight-forward from the information in the TW-table. The polynomials for the slice edges and mid-line, together with the known on-sky length of the slice, define the position of each pixel on the sky. To arrive at the correct wavelenth, one evaluates the slit-tilt polynomial at the current pixel’s distance from the mid-line, to get the displacement in dispersion direction. Then this delta-x gets converted to delta-lambda using the wavelength solution.

    # plot missing, due to technical difficulties, this is a stand-in from CRIRES-data.
    display(Image(filename='crires_2d_rect.png'))

![](figures/LMS_distortion_files/LMS_distortion_20_0.png)

\

Any non-linear spatial distortion along the slice, as measured from the full field-of-view of the LM-Imager, or by illuminating the IFU slices with the grid of the pin-hole mask in the WCU, can be added to the spatial scale as a last step.

(ssec:criticaltelluriccorrection)=
## Telluric correction
Telluric correction, i.e. the removal of absorption features arising in the Earth’s atmosphere, is a critical issue as the imprint of molecular species present in our air may vary on different timescales down to minutes, as the composition of the atmosphere may change over time. In particular the {ac}`MIR` range is affected (see App {ref}`app:atmo_trans`).

There are two well established ways to correct for these absorptions:

- *Classical approach*: A telluric standard star ({ac}`TSS`) spectrum is taken ideally directly before/after the science observations at the same airmass. This {ac}`TSS`-spectrum is processed in the same way as the science spectrum (except the absolute flux calibration) and finally its continuum is normalised to unity. In addition, a model of this specific {ac}`TSS` spectrum is used to remove intrinsic spectral features. The remaining normalised spectrum (ideally) only contains the fingerprint of the Earth’s atmospheric absorptions and can be used for the telluric correction. In case the model spectrum also contains absolute flux values, this star could also be appropriate for the absolute flux calibration.

- *Modelling approach*: In the last years a new method has evolved which is based on radiative transfer modelling of the Earth’s atmosphere ({cite}`mf1,mf2,molecfit`[^7]). A model of the Earth’s atmosphere (probably refined with on-site measurements, e.g. with a radiometer measuring the {ac}`PWV` profile along the line-of-sight) in combination with a radiative transfer model and a molecular line list containing lines of various species is used to determine the transmission of the Earth’s atmosphere at the time of observations by fitting specific molecular absorption features in the science spectra. The best-fit transmission function is finally used for the telluric correction.

These two methods can also be combined in the way that the modelling approach is applied to a {ac}`TSS` spectrum, and the resulting transmission function is then applied to the science spectrum. This combination is specifically useful if the science target continuum is too weak to use the absorptions for a fit.\
For the {ac}`METIS` pipelines we intend to incorporate both ways (including their combination). A detailed description is given in Section {ref}`ssec:tellcorr`. As both methods are well established, we deem a dedicated prototyping not necessary.

(ssec:criticalerrorpropagation)=
(Sec:critalg_errorprop)=
## Error propagation

All data products from the pipeline will be accompanied by an estimate of the uncertainty in the derived values in the data products, in compliance with {req}`METIS-6681`.

Error estimates are necessary for the scientific exploitation of the data. They make it possible to assign significances to detections and to estimate errors on photometric and other measurements in the course of the scientific analysis of the images. The uncertainties include noise contributions from photon noise associated with the photon counting process over the integration time of an exposure, dark current noise, detector read-out noise, digitization noise, and possibly other sources.

The basic reduction procedures, such as dark subtraction and flat-field correction, add the noise from calibration images to the noise of the science exposures. These noise contributions need to be tracked through the reduction process by applying standard error propagation algorithms.

For this purpose, the DRS will make extensive use of {ac}`HDRL` data structures. These include built-in error propagation, for example HDRL-images have separate layers for pixel values, their error and a mask. These are used automatically when performing operations on images, such that the result has the propagated error attached. In cases where this is not sufficient, errors will be calculated manually.

Photon noise is the major noise component of mid-infrared data. The number of electrons, $N_{e}$ libreated in a detector pixel over the exposure time follows a Poisson distribution with variance $\sigma^{2}
= \langle N_{e}\rangle$, where $\langle N_{e}\rangle$ is the expected number of electrons.

Pixel values $F$ in a raw image are given in ADU and are related to the number of electrons via the gain factor $g$ (in $\mathrm{e}^{-}/\mathrm{ADU}$):

$$
F = g N_{e}.
$$ (eq:gain_def)

The expected noise in the image is thus

$$
\sigma_{F} = g\sqrt{\langle N_{e}\rangle} = \sqrt{g \langle F\rangle}.
$$ (eq:noise_adu)


It is a mistake to estimate the expected count rate $\langle F\rangle$ by the actual count rate $F$ for each pixel. For a flux constant in space and time this method would give a different estimate $\sigma_{F}$ for each pixel in the same exposure, and also for the same pixel in different exposures. This in turn leads to the undesirable result that the weighted mean of several exposures $i = 1,\dots, N$ is biased low as pixel values (drawn from a Poisson distribution) lower than the expectation are systematically given larger weight than high pixel values:

$$
\overline{F} = \frac{\sum_{i=1}^{N}
    F_{i}/\sigma_{i}^{2}}{\sum_{i=1}^{N} 1/\sigma_{i}^{2}} =
  \frac{N}{\sum_{i=1}^{N}1/F_{i}} < \langle F\rangle
$$ (eq:weighted_mean)


Photon noise from thermal or sky background is therefore estimated from a constant or low-order polynomial fit of the background estimate in order to suppress random pixel fluctuations.

Pixel-wise modulation is introduced by the master flat field as this quantifies the response of pixels to a constant background flux.

(ssec:criticalnbandimagerestoration)=
(ssec:image_restoration)=
## N-band image restoration

Images in the N band are taken in a sequence of chopped and nodded exposures. The combination of these exposures results in an image with one or more positive and negative images (“beams”) of the target source, depending on the pattern of chops and nods. Image restoration refers to an algorithm to process the chop-nod difference image into an image where the various beams are combined into a single beam, providing an increased signal-to-noise ratio.

The VISIR pipeline employs a shift-and-add algorithm with proper inversion of the negative beams that works well for compact sources. More elaborate algorithms have been described that are also claimed to work for extended sources.

However, ‘extended’ is here taken to mean ‘larger than the chop offset’, and those sources have been excluded from the scope of the pipeline. No prototype is therefore provided, because only sources smaller than the chop throw will be supported. Large sources can be accomodated with a larger chop-offset to benefit the background subtraction.

The algorithm is implemented in {rec}`metis_n_img_restore`.

(ssec:criticalifuimageandcubereconstruction)=
(ssec:image_reconstruction)=
## IFU image and cube reconstruction

Due to the width of the slices in the LM integral-field spectrograph of 20.7 mas, the PSF is undersampled in the across-slice direction. In order to fully sample the PSF, the following observing sequence is envisaged:

- Take three exposures, each offset perpendicular to the slice by a third of the slice width.

- Rotate the field by 90 degrees (with the derotator).

- Take three more exposures with the same across-slice dither pattern.

The pattern is visualised in Fig. {ref}`fig:ifu_pattern`. In principle, this pattern yields a sampling of the field at a third of the slice width (i.e. 7 mas) in both spatial directions, which would be sufficient for a full sampling of the PSF. How to implement this reconstruction and to what extent the information can be recovered from real data needs to be investigated.

The image reconstruction algorithm is implemented in {rec}`metis_ifu_reduce`. The baseline is to reuse the implementation already present in HDRL with minor modifications. Alternative approaches are derived from variable-pixel linear reconstruction (also colloquially known as ‘drizzle’) that was successfully employed on HST; and a full linear image reconstruction technique based on minimization of a system of linear equations that is described in this section.

```{figure} figures/PSF_IFU_slices.png
:name: fig:ifu_pattern

IFU observation pattern overlaid on a METIS SCAO PSF (by Markus Feldt, MPIA). Red horizontal lines mark the IFU slices of a first exposure. The following exposures are spatially offset by a third of the slice width up and down, indicated by the green and cyan dashed lines. The field is then rotated by 90 degrees and three more exposures are taken with the slices marked by the vertical red and dashed green and cyan lines. The result is a regular sampling on a grid of width $1/3$ the slice width, i.e. 7 mas.
```

For the purposes of this prototype, we start from *rectified* data, i. e. a data cube with two spatial axes $x$ and $y$ and a wavelength axis $\lambda$, which is orthogonal to the spatial slices. The data are linearly sampled on all three axes. The field of view is shown in Fig. {ref}`fig:op_concept`.

```{figure} figures/op_concept.svg
:name: fig:op_concept

The figure shows a basic IFU data set consisting of six exposures. First three are taken with the slices aligned in the $x$-direction; the light red and blue grids are offset wrt the black one by $\pm 6.9\,$mas in the $y$-direction. The rectangular pixels (8.2 mas and 20.7 mas in the $x$- and $y$-directions, or along- and across slices, respectively) can be seen in the black grid. After rotation by 90 degrees the slices are aligned in the $y$-direction and offsets are applied in the $x$-direction. The overlaid cyan grid shows the area covered by all six exposures. This area is to be reconstructed on square pixels of 8.2 mas as shown.
```

The algorithm described here is inspired by the spectro-perfectionism of Bolton & Schlegel (2010, {cite}`bs10`).

We start with a forward model

$$
\vec{d} = \mat{A}\vec{m} + \vec{e},
$$ (eq:forward_model)

where $\vec{d}$ and $\vec{m}$ are the data images and the model image, respectively, both written as one-dimensional arrays (the six data images are collated into one array $\vec{d}$).[^8] The vector $\vec{e}$ is the irreducible noise vector. The data $\vec{d}$ are sampled on rectangular pixels $8.2 \times 20.7\,\mathrm{mas^{2}}$, while the model $\vec{m}$ is constructed to be sampled on square pixels $8.2 \times 8.2\,\mathrm{mas^{2}}$ and aligned with the short side of the data pixels. The model matrix $\mat{A}$ describes how the model flux is distributed onto the data grid.

A matrix element $\mat{A}_{ij}$ thus gives the geometric fraction of model pixel $j$ that overlaps with the data pixel $i$. Fig. {ref}`fig:pixel_overlap` shows the situation for pixels that overlap completely in the $x$-direction. In the code, we allow for partial overlap in the $x$-direction as well, so that the matrix element is

$$
\mat{A}_{ij} = f(\delta x_{ij}; D_{dx}, D_{mx}) f(\delta y_{ij}; D_{dy}, D_{my}),
$$ (eq:model_matrix_element)

where $\delta x_{ij}$ and $\delta y_{ij}$ are differences in horizontal and vertical positions of the data and model pixels and $D_{dx}$, $D_{dy}$, $D_{mx}$ and $D_{my}$ are the width and height of the pixels in the data and model grids, respectively.

The function $f$ is given by

$$
f(\delta; D_{d}, D_{m}) =
        \begin{cases}
            \quad 1,
                & \text{if}\quad\abs{\delta} \leq \frac{D_{d} - D_{m}}{2} \\
            \frac{D_{d} + D_{m}}{2D_{m}} - \frac{1}{D_{m}}\abs{\delta},\quad
                & \text{if}\quad\frac{D_{d} - D_{m}}{2} < \abs{\delta} < \frac{D_{d} + D_{m}}{2} \\
            \quad 0,
                & \text{if}\quad\lvert{\delta} \geq \frac{D_{d} + D_{m}}{2}
        \end{cases}
$$ (eq:overlap)


```{figure} figures/pixel_overlap.svg
:name: fig:pixel_overlap

The left panel shows a data pixel of size $D_{m}\times D_{d}$, overlapping with three model pixels of size $D_{m}\times D_{m}$. The pixels are aligned in the $x$-direction, so the overlap (which gives the matrix element of the model matrix $\mat{A}$) depends only on the distance $\delta = y_{\mathrm{data}} - y_{\mathrm{model}}$ of the pixel centres through a stepwise linear function as shown on the right and given in Eq. {eq}`eq:overlap`.
```

In the case if there is significant field rotation during the observation and the data and model pixel grids are not aligned, a more complex algorithm for determination of overlap must be used:

1.  For each pair of data and model pixels, the distance between their centres is computed. If it is larger than $\frac{1}{2}\sqrt{\left(D_{dx} + D_{mx}\right)^2 + \left(D_{dy} + D_{my}\right)^2}$, there is certainly no overlap and the computation may proceed with the next pair.

2.  Otherwise, the overlap is computed as follows: Since both pixels are rectangles, the overlap is guaranteed to be a convex polygon with at most eight distinct vertices, including degenerate cases with zero area: no overlap, a single point or a line segment.

3.  For each pair of rectangular pixels there are a total of 24 candidate vertices:

    - Each vertex of a data pixel is also a vertex of the overlap polygon, if and only if it lies within the model pixel (4 candidate vertices).

    - Each vertex of a model pixel is also a vertex of the overlap polygon, if and only if it lies within the data pixel (4 candidate vertices).

    - Each intersection of an edge of a data pixel with an edge of a model pixel is necessarily a vertex of the overlap polygon ($4 \times 4 = 16$ candidate vertices).

4.  The coordinates of the barycentre of the vertices are found as the arithmetic mean of their $x$ and $y$ coordinates.

5.  The vertices are ordered by their azimuth from the barycentre, in order to ensure that the resulting shape is a simple polygon.

6.  The area of the polygon $S$ is found as the sum of area of all triangles formed by the barycentre and all consecutive pairs of vertices using the shoelace formula or its equivalent, namely $$2S = \sum\limits_{i = 0}^{n - 1} x_i \left(y_{i - 1} - y_{i + 1}\right),$$ where all indices are mod $n$, the number of vertices in the polygon.

Due to the presence of noise $\vec{e}$ in Eq. {eq}`eq:forward_model`, a solution through direct inversion of the model matrix $\mat{A}$ is not possible. A solution can, however, be obtained through $\chi^{2}$ minimisation:

$$
\chi^{2} = (\vec{d} - \mat{A}\vec{m})^{\mathrm{T}}\mat{C}^{-1}(\vec{d} - \mat{A}\vec{m}) \stackrel{!}{=} \mathrm{min}
$$ (eq:chi2_minimisation)

Here, $\mat{C}$ is the covariance matrix, which describes the noise properties of the data. The minimisation problem is solved analytically by

$$
\vec{\hat{m}} = (\mat{A}^{\mathrm{T}}\mat{C}^{-1}\mat{A})^{-1}\mat{A}^{\mathrm{T}}\mat{C}^{-1}\vec{d} \equiv \mat{S}\vec{d}
$$ (eq:chi2_solution)


In the case of the METIS IFU the data vector $\vec{d}$ has $6 \times 100 \times 28 = 16800$ components. The model has $68\times 68 = 4624$ components (the blue grid in Fig. {ref}`fig:op_concept`), so the matrix $\mat{A}$ has $16800 \times 4624$ components. The $4628 \times 16800$ solution matrix $S$ depends on the data through the covariance matrix $\mat{C}$. Since the reconstruction operates on rectified IFU cubes, i.e. data that have been resampled from the raw data, the pixel noises are correlated and $\mat{C}$ is non-diagonal.

As an approximation, the pixel noises could be treated as uncorrelated, in which case $\mat{C}$ would be diagonal. If $\mat{C}$ were further approximated by the unit matrix (giving an unweighted least-squares reconstruction), $\mat{S}$ would be independent of the data and could be reused and even be provided as a static calibration in the METIS pipeline.

Alternatively, the reconstruction algorithm can operate directly on unrectified detector data, producing the entire model cube in one pass, at the cost of having to work with significantly larger data and model vectors. This has an advantage of eliminating the first resampling, thus avoiding the need for the covariance matrix altogether. In this case the size of the data vector is $6 \times 4096 \times 4096 \approx 10^8$ and the size of the model vector increases to $68 \times 68 \times 4096 \approx 2 \cdot 10^7$. The size of $\mat{A}$ is then enormous – however as each detector pixel contributes to at most a small constant number of output voxels, it is also extremely sparse.

Furthermore, as long as the distortion and the angle between the data pixels and across-slice direction is sufficiently small, it is possible to process the detector data in layers in the $\lambda$ direction separately with negligible loss of precision, as shown by {cite}`Law+2023` for the MIRI instrument at JWST. The exact position of each detector pixel is translated directly to the output cube space, affecting at most a small constant number of layers in the $\lambda$ direction.

### Precision of positions

The described algorithm does not assume that exact positions of exposures are equidistant and the differences in orientation of the exposure sets are exactly 90 degrees. However, it assumes that the positions and rotations of the individual exposures are *known* with sufficient precision and stored in the corresponding FITS headers.

If this is not the case, repeated runs of the entire algorithm are required, with relative positions and rotations of individual exposures varied by small values on the order of a fraction of pixel size. The solution for which the $\chi^2$ error (see equation {ref}`eq:chi2_minimisation`) is minimal is then declared to be the best estimate of the original model image.

(ssec:criticalifudatarate)=
(ssec:ifu_data_rate)=
## Data rates

(tab:data_rates)=

|  |  |  |  |  |
|:---|---:|---:|:--:|:--:|
| **Observing mode** | **Max. rate** | **Max. volume** | **Night fraction** | **Exp. volume** |
|  | \[MiB s$^{-1}$\] | \[TiB\] | \[per 10h night\] | \[TiB\] |
| **Imager** |  |  |  |  |
| IMG_LM (burst mode) | 200 | 5.49 | 0.10 | 0.55 |
| IMG_N (burst mode) | 182 | 4.99 | 0.10 | 0.50 |
| IMG_N (half-cycle average) | 32 | 0.88 | 0.00 | 0.00 |
| IMG_LMN (parallel mode) | 382 | 10.49 | 0.10 | 1.05 |
| **Spectroscopy** |  |  |  |  |
| SPEC_LM | 200 | 5.49 | 0.05 | 0.27 |
| SPEC_N | 182 | 4.99 | 0.05 | 0.25 |
| SPEC_LMN (parallel mode) | 382 | 10.49 | 0.06 | 0.63 |
| IFU + IMG_LM parallel (IFU) | 64 | 1.76 | 0.54 | 1.25 |
| IFU + IMG_LM parallel (IMG) | 200 | 5.49 | 0.54 | 2.67 |

METIS Data Rates\
The exposures in the IMG_N burst mode will by default be averaged to $10\mathrm{Hz}$; the numbers given in this table for the IMG_N burst mode assume an averaging to 44 ms, $\approx 25\mathrm{Hz}$.

Observing with the shortest possible exposure times, for bright targets, results in high data rates (cf. Table {ref}`tab:data_rates`, values taken from {cite}`METIS-data_rates`). This is a potential problem for the observatory pipeline which has to deal with the data in semi-real time, meaning that no backlog of pending data reductions should accumulate.

However, the maximum estimated data rate for a single mode has decreased by a factor of four between PDR and FDR because the rate by which the IFU detectors can be read out has been decreased. This helps ameliorate the issue. The fastest frame rate will be 1 Hz. Sources that would need faster frame rates will be observed with a coronagraph and/or a ND filter.

In addition, the observatory pipeline does not have to perform a full data reduction as described in Sect. {ref}`sssec:ifu_sci_process`, but foremost compute a number of quality control parameters to assess the quality of the data and a "quick-look" at the data for the observers. In the course of the development of the observatory recipes, the details on how individual parts of the pipeline perform will become clear and there will be enough freedom in the choice of parameters to, if necessary, reduce the performance of the recipe if a high data stream is to be expected. Another option might be to compute QC parameters only on a subset of incoming frames.

This is in compliance with {req}`METIS-6075`.

(ssec:criticaladialgorithm)=
## ADI algorithm
Considering many of the science cases for METIS are focusing on direct imaging / high contrast imaging we deem it critical that we demonstrate that METIS-like data can be ADI-reduced without major issues. ADI reduction with focal plane and pupil plane coronagraphs is therefore demonstrated. It is recognized that the required techniques are already known from earlier publications of data collected with high contrast imagers and AO-fed IFUs. This study allows the PIP team to become more familiar with them and to present prototype algorithms in a centralized location.

### Generation of representative set of IMG_LM data: planetary system

Using a combination of the HEEPS code {cite}`HEEPS` and the ScopeSim code with the METIS package we have performed simulations of a star and a point source companion in order to test critical algorithms for high contrast imaging on simulated data of METIS. Using the HEEPS code we simulate a sequence of up to 12000 PSFs of an unresolved star behind the RAVC coronagraph and of an unresolved companion sufficiently far away from the coronagraph to be considered off-axis, with each PSF corresponding with an integration time of 300 milliseconds for a total of 3600 seconds of observing time. Each PSF is generated with a (SCAO-only) wavefront sampled every 300 ms (comparable to the coherence time t0 at L-band), thereby effectively time sampling the atmospheric wavefront aberrations. Both PSFs are scaled to the magnitude of the parent star ($L=3.5$). For this demonstration we use a time sequence of 12000 PSFs but will apply some windowing and temporal binning to increase execution speed on a laptop. The two PSFs are combined together with an offset of 100 mas, an additional delta magnitude ($\Delta L=7.7$) for the companion and field rotation over 1 hour (corresponding with 30 degrees change in position angle). The system could be described at Beta Pic b orbiting at 100 mas around its host star. A second source is added at opposite position angle to see the symmetry of the reduction (of use for the APP coronagraph which only has one dark hole). This combined source is fed into ScopeSim as a fits file with the WCS information conveying the spatial extent. The coronagraphic transmissions are transferred to ScopeSim as well during this process. In the ScopeSim step the instrumental noise and background expected from both METIS and ELT is injected and the source flux reduced according to system transmission. After these processing steps we are left with a large 3D cube of a star (x, y, time) with two planets undergoing field rotation which we use for the ADI processing step using the VIP_HCI package. For this example, the output images have been truncated to 201x201 pixels and the images have been binned to 30 seconds exposure time ($N_\mathrm{bin}=100$) to further reduce execution time. Figures {ref}`fig:adi_1` and {ref}`fig:adi_2` show the instantaneous on-axis (with AO residuals and detector noise) and off-axis PSFs (noiseless).

### Demonstration of ADI algorithm on simulated IMG_LM data

The most basic PSF subtraction of VIP_HCI is the standard ADI algorithm from Marois et al 2006, where the median of the cube is first subtracted and (optionally) in a second step optimally-scaled time-localized medians are subtracted in annular rings. An instantaneous frame with the median subtracted is shown in Fig. {ref}`fig:adi_3` representing this phase. Afterwards each image in the cube is derotated with the known position angle. Subsequently the derotated and PSF subtracted images are median combined to give a final stacked version (see Fig. {ref}`fig:adi_4`). When the second annular optimized subtraction step is skipped this procedure is equal to the one described in the PIP Spec. For the IFU, this ADI procedure can similarly be followed for each wavelength in the reduced cubes. In VIP_HCI it is possible to do a two-step (first ADI then SDI) or single-step reduction, in which rescaled images from other wavelength slices are used to provide additional PSF reference material.

```{figure} figures/onaxis_psf.png
:name: fig:adi_1

On-axis coronagraphic PSF with instrumental noise injected and with corrected atmospheric turbulence. The circular control region from the AO system is clearly visible.
```

```{figure} figures/offaxis_psf.png
:name: fig:adi_2

Off-axis PSF without instrumental noise.
```

```{figure} figures/adi_meansub.png
:name: fig:adi_3

Single frame of image stack with median PSF subtracted.
```

```{figure} figures/adi_derotstack.png
:name: fig:adi_4

Derotated stack of ADI reduced images.
```

Additionally, the contrast curves can be extracted (see Fig. {ref}`fig:adi_5`; raw contrast over time-medianed cube, 5 sigma contrast after ADI processing). Please note that the plotted contrast is dependent on the assumptions made for this demonstration (SCAO-only effects, no additional jitter / pupil drifts / no residual atmospheric dispersion, 120 binned frames with each 100 frames of 0.3s integration time, 30 degrees image rotation). Injection and retrieval of point sources of known intensity is performed to calculate the efficiency or throughput of the ADI post-processing technique . Closer to the star the same amount of position angle movement will be seen as an increasingly smaller physical movement. Therefore, self-subtraction of a point source signal will be more pronounced and increased losses are seen close to the star. Figure {ref}`fig:adi_6` shows the post-processing only component of the ADI reduction losses. The radial coronagraphic throughput losses due to partial suppression of off-axis sources will be provided separately (and is not included in these sensitivity plots for this example).

Following the SNR definitions of Mawet et al 2014 the noise is calculated in annular rings and corrected for the relatively low number of effective samples. A 5-sigma sensitivity curve is produced by injection and retrieval of sources. In addition, a post-ADI SNR map is generated (see Fig. {ref}`fig:adi_7`). Note that the two injection planets are so bright that an unmasked SNR map gives an underestimated SNR as their presence strongly alters the local noise estimate. Nonetheless they are both recognized as significant detections. If needed, the optimal approach to producing these contrast and SNR maps can be adjusted if the standard used in the field changes significantly before PAE (in agreement with HCI and Operations teams). The baseline in this work will be the definitions of Mawet et al. 2014.

```{figure} figures/adi_contrast.png
:name: fig:adi_5

Achievable contrast for the $L=3.5$ target in 1 hour integration time as a function of angular separation. Note, this contrast is dependent on the assumption made here in this simplified study and may not be representative of a more realistic scenario.
```

```{figure} figures/adi_throughput.png
:name: fig:adi_6

Efficiency of ADI algorithm in retrieving inserted point sources as a function of angular separation.
```

```{figure} figures/adi_snrmap.png
:name: fig:adi_7

Two dimensional ADI map of post ADI signal to noise of point sources. Two point sources that were inserted at 100 mas are seen.
```

(fn:persistence)=
[^1]: <https://sites.google.com/a/lbto.org/luci/instrument-characteristics/detector#TOC-Persistence>

[^2]: <https://github.com/AWehrhahn/PyReduce>

[^3]: <https://pyreduce-astro.readthedocs.io/en/latest/instruments.html>

[^4]: <https://www.dropbox.com/sh/h1dz80vsw4lwoel/AAAqJD_FGDGC-t12wgnPXVR8a?dl=0>

[^5]: Instrument Reference Database, <https://github.com/AstarVienna/irdb/tree/dev_master/METIS>

[^6]: [www.hitran.org](www.hitran.org)

[^7]: <https://www.eso.org/sci/software/pipelines/skytools/molecfit>

[^8]: The mapping from two-dimensional to one-dimensional arrays is in principle arbitrary and can be chosen such that the model matrix $\mat{A}$ has a convenient form. For the time being, the code uses the numpy method `flatten()`, which returns the array as it is stored in computer memory.
