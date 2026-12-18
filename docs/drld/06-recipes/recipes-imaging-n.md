(ssec:recipes_img_n)=
# N-band imaging recipes
(n_img_flatfield)=
(rec:n_img_flatfield)=
(sssec:n_img_flatfield)=
(n_img_flat)=
(rec:n_img_flat)=
(sssec:n_img_flat)=
(metis_n_img_flat)=
(rec:metis_n_img_flat)=
(sssec:metis_n_img_flat)=
## {rec}`metis_n_img_flat`: Flatfielding

The purpose of the flat-field calibration is to determine pixel-to-pixel gain variations and large scale illumination variations (due to inhomogeneities of optical elements in the telescope or instrument). Calibration frames are obtained either during day time using the black-body lamp of the {ac}`WCU` (internal flats) or by taken images of the twilight sky (twilight flats). Advantages and disadvantages of the two types of flat are discussed in {cite}`METIS-calibration_plan`.

MIR detectors are typically unstable in that they show gain fluctuations on rather short time scales, hence science exposures may have a different flat-field structure from those captured by the calibration flats. The GeoSnap detector is more linear than the H2RG detectors, but should be flat-fielded anyway. N-band flat fields will also be taken for quality control and monitoring purposes.

Since the operational concept for twilight flats needs to be refined during commissioning at the telescope, the current recipe design is primarily valid for internal flats.

This recipe creates a master flat for the GeoSnap detector (N-band imaging) from lamp or sky images matched by various setup parameters as detailed below. A set of internal flats includes a number of exposures with `LAMP OFF`, which will be used for dark subtraction. For twilight flats a master dark will be subtracted. The master flat is obtained by the slope of a linear fit of the pixel values against the illumination level of the exposures.

The quality control parameters give various statistics for each input frame (mean, standard deviation, etc.), the standard deviation of the normalised master flat and the number of bad pixels identified by the recipe. If a bad-pixel map is provided on input, it is updated, otherwise a new one is created.

```{recipe} metis_n_img_flat

```

(fig:metis_n_img_flat)=

(img_n_chopnod)=
(rec:img_n_chopnod)=
(rec:metis_n_img_chopnod)=
(sssec:img_n_chopnod)=
## {rec}`metis_n_img_chopnod`: Chop-nod combination

This recipe combines a set of exposures taken at all positions of a defined chop-nod pattern and adds/subtracts them into a single chop/nod difference image. Depending on the actual chop-nod pattern, this image will contain one or more positive and negative beams. See Section {ref}`sssec:nbandsbackgroundsubtracion` for more information on the background subtraction.

The GeoSnap detectors will have a substantial number of bad pixels. The N-band observations therefore require extensive dithering to mitigated bad pixels. The master flat will have to be divided into the chop half-cycle images before the dither correction is applied.

This recipe analyses the masked detector regions for channel offset correction, crosstalk (see Section {ref}`ssec:criticaldetetctormasks`) and removal of detector artefacts (electronic ghosts). The edges of the N-band detector will be behind a cold mask on all four sides.

```{recipe} metis_n_img_chopnod

```

(fig:metis_n_img_chopnod)=

(n_img_std_process)=
(rec:n_img_std_process)=
(ssec:n_img_std_process)=
(sssec:n_img_std_process)=
(metis_n_img_std_process)=
(rec:metis_n_img_std_process)=
(sssec:metis_n_img_std_process)=
## {rec}`metis_n_img_std_process`: Photometric standard analysis

This recipe determines the conversion from ADU to physical units from a chop-nod difference image of a photometric standard star. The flux of the standard star is measured in each of the beams of the chop-nod difference image, averaged and normalised to an exposure time of 1 second. Comparison to the tabulated brightness of the star in the observing filter yields the conversion factor from $\mathrm{ADU}\,\mathrm{s}^{-1}$ to $\mathrm{photons}\,\mathrm{s}^{-1}\,\mathrm{cm}^{-2}$.

QC parameters will include estimates of the sensitivity for the detection of point sources and surface brightness sensitivity following {cite}`visir_manual`.

```{recipe} metis_n_img_std_process

```

(fig:metis_n_img_std_process)=

(n_img_calibrate)=
(rec:n_img_calibrate)=
(sssec:n_img_calibrate)=
(rec:metis_n_img_calibrate)=
## {rec}`metis_n_img_calibrate`: Image calibration

This recipe applies the flux calibration to the chop-nod difference image. A unique geometric calibration is not possible at this point, although one could take one of the beams (e.g. the positive beam in a parallel two-point chop-nod pattern) as reference for a WCS. Distortion information can be added without a reference point as it pertains to the detector/focal plane, not to the field.

The products of this recipe is the fully calibrated chop-nod difference image.

The image is multiplied by the conversion factor such that pixel values are in units of photons per second per centimetre squared. The header receives the keyword {fits}`BUNIT` with value `'photon.s**(-1).cm**(-2)'`.

```{recipe} metis_n_img_calibrate

```

(fig:metis_n_img_calibrate)=

(n_img_restoration)=
(rec:n_img_restoration)=
(sssec:n_img_restoration)=
(rec:metis_n_img_restore)=
## {rec}`metis_n_img_restore`: Image restoration

This recipe attempts to combine the positive and negative beams of the chop-nod difference image into a single positive image of the source. For compact sources with a size smaller than half the distance between the beams, it suffices to cut out small regions around the source images and add the with the appropriate signs to obtain a single image. Extended sources, that is, sources larger than the chop offset, are beyond the scope of the pipeline. For more information see Section {ref}`ssec:criticalnbandimagerestoration`.

```{recipe} metis_n_img_restore

```

```{figure} ../figures/metis_n_img_restore.png
:name: fig:metis_n_img_restore

{rec}`metis_n_img_restore` – Create a single positive image from chop-nod difference image
```

(rec:metis_n_img_distortion)=
(n_img_distortion)=
(rec:n_img_distortion)=
(sssec:n_img_distortion)=
## {rec}`metis_n_img_distortion`: Distortion calibration

Calibration of the imaging distortion is done on an image of a pin hole mask located in a focal plane within the instrument. The distortion is described in terms of a polynomial model whose coefficients can be transformed to WCS keywords and applied to any other pipeline product. In addition to the distortion table, a map of pixel scale across the detector will be created.

```{recipe} metis_n_img_distortion

```

(fig:metis_n_img_distortion)=
