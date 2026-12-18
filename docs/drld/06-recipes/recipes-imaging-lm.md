(ssec:recipes_img_lm)=
# LM-band imaging recipes
(lm_img_flatfield)=
(rec:lm_img_flatfield)=
(sssec:lm_img_flatfield)=
(metis_lm_img_flat)=
(rec:metis_lm_img_flat)=
(sssec:metis_lm_img_flat)=
## {rec}`metis_lm_img_flat`: Flatfielding

The purpose of the flat-field calibration is to determine pixel-to-pixel gain variations and large scale illumination variations (due to inhomogeneities of optical elements in the telescope or instrument). Calibration frames are obtained either during day time using the black-body lamp of the {ac}`WCU` (internal flats) or by taken images of the twilight sky (twilight flats). Advantages and disadvantages of the two types of flat are discussed in {cite}`METIS-calibration_plan`. Since the operational concept for twilight flats needs to be refined during commissioning at the telescope, the current recipe design is primarily valid for internal flats.

This recipe creates a master flat for the HAWAII2RG detector (LM-band imaging) from lamp or sky images matched by various setup parameters as detailed below. A set of internal flats includes a number of exposures with `LAMP OFF`, which will be used for dark subtraction. For twilight flats a master dark will be subtracted. The master flat is obtained by the slope of a linear fit of the pixel values against the illumination level of the exposures.

The quality control parameters give various statistics for each input frame (mean, standard deviation, etc.), the standard deviation of the normalised master flat and the number of bad pixels identified by the recipe. If a bad-pixel map is provided on input, it is updated, otherwise a new one is created.

```{recipe} metis_lm_img_flat

```

(fig:metis_lm_img_flat)=

(lm_img_basic)=
(rec:lm_img_basic)=
(sssec:lm_img_basic)=
(metis_lm_img_basic_reduce)=
(rec:metis_lm_img_basic_reduce)=
(sssec:metis_lm_img_basic_reduce)=
## {rec}`metis_lm_img_basic_reduce`: Basic reduction

This recipe performs the basic reduction of raw exposures from the LM-band imager, i.e. dark subtraction, flat fielding and removing other instrumental signals. It is used for both standard and science exposures.

This recipe analyses the masked detector regions for channel offset correction, crosstalk (Section {ref}`ssec:criticaldetetctormasks`) and removal of detector artefacts (electronic ghosts). In the horizontal dimension, the masked pixels are used to correct for each channel offset. In the vertical dimension, the masked pixels are used to correct for cross-talk.

Basic statistics of the images can be used to screen for saturation.

```{recipe} metis_lm_img_basic_reduce

```

(fig:metis_lm_img_basic_reduce)=

(lm_img_background)=
(rec:lm_img_background)=
(sssec:lm_img_background)=
(metis_lm_img_background)=
(rec:metis_lm_img_background)=
(sssec:metis_lm_img_background)=
## {rec}`metis_lm_img_background`: Background subtraction

This recipe estimates and subtracts the background from LM-band imaging data. Thermal background emission from the atmosphere, telescope and warm parts of the instrument dominate the photon count in mid-infrared observations. Accurate determination and removal of background counts is therefore crucial to make MIR data scientifically usable.

A set of observations will consist of a number of exposures of the field, where the offsets are achieved by either using the internal chopper of METIS or by telescope nodding. For extended objects, the telescope will be used to perform “out-of-field nodding”, i.e. observe nearby blank patches of sky interlaced with the target observations. Imaging observations are performed in pupil-tracking mode, hence angular offsetting of the field is automatic.

For in-field-offset exposures, all offset exposures will be averaged to obtain the background estimate. In order to only average the background contribution, an iterative procedure of object detection and masking will be employed. Averaging will be done using a robust estimator of the mean (e.g. median).

For extended objects, all out-of-field exposures will be averaged (with object rejection) and subtracted off the in-field exposures.

For more information see Section {ref}`sssec:lmbandsbackgroundsubtracion`.

```{recipe} metis_lm_img_background

```

(fig:metis_lm_img_background)=

(lm_img_photstd)=
(rec:lm_img_photstd)=
(sssec:lm_img_photstd)=
(rec:metis_lm_img_std_process)=
## {rec}`metis_lm_img_std_process`: Photometric standard analysis

This recipe determines the conversion from ADU to physical units from a set of reduced exposures of a photometric standard star. The flux of the star is measured in each exposure in ADU, normalised to an exposure time of 1 second and averaged over all exposures. In addition, the exposures are stacked (after recentering on the standard star, but without derotation) and the flux is measured in the combined image. Comparison to the tabulated brightness of the star in the observing filter yields the conversion factor from $\mathrm{ADU\,s^{-1}}$ to $\mathrm{photons\,\,s^{-1}\,cm^{-2}}$.

QC parameter will include estimates of the sensitivity for the detection of point sources and surface brightness sensitivity following {cite}`visir_manual`.

```{recipe} metis_lm_img_std_process

```

(fig:metis_lm_img_std_process)=

(lm_img_calibrate)=
(rec:metis_lm_img_calibrate)=
(rec:lm_img_calibrate)=
(sssec:lm_img_calibrate)=
## {rec}`metis_lm_img_calibrate`: Image calibration

This recipe applies the flux calibration to the reduced science images and adds geometric calibration data to the FITS header. The products of this recipe are fully calibrated individual exposures.

Each image is multiplied by the conversion factor such that pixel values are in units of photons per second per centimetre squared. The header of each file receives keyword {fits}`BUNIT` with value `'photon.s**(-1).cm**(-2)'`.

LM-band imaging observations will be performed in pupil-tracking mode {cite}`METIS-operational_concept`, which means that the field rotates from exposure to exposure. The information about the field orientation along with target coordinates, pixel scale and higher-order polynomial distortion coefficients is written to the FITS header. The images are not resampled by this recipe, this is left to {rec}`metis_lm_img_sci_postprocess`.

```{recipe} metis_lm_img_calibrate

```

(fig:metis_lm_img_calibrate)=

(lm_img_postprocess)=
(rec:lm_img_postprocess)=
(sssec:lm_img_postprocess)=
(rec:metis_lm_img_sci_postprocess)=
## {rec}`metis_lm_img_sci_postprocess`: Image post-processing

This recipe coadds a sequence of flux-calibrated, background-subtracted images (possibly from several observing blocks) after resampling the images on a common pixel grid defined by a standard sky projection.

The alignment of the images is done through by using the position of the {ac}`WFS-FS` mirror.

The number of input images contributing to any pixel in the output image (variable due to offsets and bad pixels) will be documented in a contribution map.

The output files fulfill the {ac}`SDP` criteria and are compliant with {req}`METIS-6104`.

```{recipe} metis_lm_img_sci_postprocess

```

(fig:metis_lm_img_sci_postprocess)=

(rec:metis_lm_img_distortion)=
(lm_img_distortion)=
(rec:lm_img_distortion)=
(sssec:lm_img_distortion)=
## {rec}`metis_lm_img_distortion`: Distortion calibration

Calibration of the imaging distortion is done on an image of a pin-hole grid mask located in the {ac}`WCU`. The distortion is described in terms of a polynomial model whose coefficients can be transformed to WCS keywords and applied to any other pipeline product. In addition to the distortion table, a map of pixel scale across the detector will be created.

```{recipe} metis_lm_img_distortion

```

(fig:metis_lm_img_distortion)=
