(ssec:IFU_recipes)=
# LM integral-field spectroscopy (IFU) recipes
(sssec:ifu_wavecal)=
(rec:metis_ifu_wavecal)=
## {rec}`metis_ifu_wavecal`: IFU wavelength calibration

This recipe processes daytime wavelength calibration images to derive the pixel-to-wavelength relation for the LM integral-field spectrograph.

The calibration template will use the lasers in the warm calibration unit to finely sample the desired wavelength range. The {ac}`WCU` has three lasers {cite}`METIS-calibration_plan`: (1) a fixed laser at 3.39 μm, (2) the {ac}`QCL`, a laser tuneable from at least 4.68 μm to 4.78 μm), and (3) a fixed laser at 5.26 μm. The tuneable laser can be tuned so quickly during a long exposure with the long-slit spectrograph or the LMS such that a single exposure with multiple lines is created.

The image will consist of lines for each wavelength and slice. The solution will have to provide for each detector pixel $(x,y)$ the slice number $i$, the spatial position $\xi$ along the slice and the wavelength in the dispersion correction. As the slices and wavelength lines may be tilted with respect to the detector columns and rows, a combined solution is required

$$
\begin{align} \xi &= f_{i}(x, y) \\
  \lambda &= g_{i}(x, y)
\end{align}
$$ (eq:wavelength_solution)

The functions $f_{i}$ and $g_{i}$ are expected to be sufficiently accurately described by low-order polynomials.

In principle we know this relation from our optical models, but we expect small deviations ($\lesssim$ 1 px) because e.g. the main dispersion grating mechanism in the {ac}`LMS` did not come back to exactly to the nominal position. We expect the offset from the optical model to be well represented either by a simple linear function or a low-order polynomial. The exact shape of the wavelength-to-pixel relation will be determined during {ac}`AIT`.

The wavelength range of the LM band is only partially covered by the lasers. The model will therefore be calibrated only on the part of the range covered by the lasers and subsequently extrapolated to the whole image. This calibrated optical model is then used by the other recipes as a first guess for the wavelength solution.

The boundaries of the slice image on the detector are obtained by measuring the left and right edges of the wavelength lines. The slice number is then obtained by counting the slices according to the optical design of the spectrograph. The wavelength of each line is known from the settings of the {ac}`QCL`, the $x$ coordinate is obtained by

using the distortion table from {rec}`metis_ifu_distortion`.

The recipe produces a multi-extension FITS file with an image extension mapping wavelength across each detector in the array. A table extension holds the polynomial coefficients.

```{recipe} metis_ifu_wavecal

```

(fig:metis_ifu_wavecal)=

(sssec:ifu_rsrf)=
(rec:metis_ifu_rsrf)=
## {rec}`metis_ifu_rsrf`: IFU relative spectral response function

This recipe creates a spectroscopic master flat and determines the relative spectral response function (RSRF) for the four HAWAII2RG detectors of the LM spectrograph. The input data are obtained by illuminating the field of view with the black-body calibration lamp at a selected temperature and subtracting a combinded "background" frame obtained by taking exposures with the {ac}`WCU` input aperture closed (`WCU_OFF` frames). The RSRF is then determined by dividing the image by the known lamp continuum shape for the respective temperature. We refer to the two-dimensional image obtained by this division as {item}`MASTER_FLAT_IFU` and the one-dimensional reponse function obtained by averaging along the spatial direction the {item}`RSRF_IFU`. The bad pixel mask can be updated by identifying pixels that deviate strongly from their neighbours.

```{recipe} metis_ifu_rsrf

```

(fig:metis_ifu_rsrf)=

(sssec:ifu_sci_process)=
(rec:metis_ifu_sci_process)=
(sssec:ifu_reduce)=
(rec:metis_ifu_reduce)=
## {rec}`metis_ifu_reduce`: IFU basic data reduction

This recipe performs basic reduction of raw science exposures or IFU observations of a spectroscopic flux standard star, applying dark and RSRF correction on each exposure individually, but no flux calibration (i.e. conversion of pixel values to physical units). The recipe will be able to process data from either the nominal or the extended wavelength mode. For the nominal mode, all slices belong to the same echelle order. For the extended mode, slices belonging to the same echelle order are grouped and processing is iterated over the echelle orders.

For the LM band detectors in the IFU, the pixels on the edges of the detectors will be masked with the following widths {cite}`matisse_minutes` ({req}`METIS-9141`) (Fig. {ref}`fig:ifu_detector_masking`):

- 64 columns on each “outside” of the 2x2 detector array in the dispersion direction

- 0 columns on each “inside” of the 2x2 detector array in the dispersion direction

- 32 rows at the top and bottom of each of the 4 detectors.

Note: We define rows and columns in the H2RG detector as follow:

- A row is readout by 32 outputs

- A column is readout by 1 output

```{figure} ../figures/LMS_detector_masking.png
:name: fig:ifu_detector_masking

The IFU masking scheme. Masked regions are in light blue.
```

The level of stray light is estimated in the dark areas between the spectra and subtracted from the entire frame. The distribution of stray light across the field can only be characterised once the instrument is built. It is to be hoped that subtraction of a constant or a low-level 2D polynomial fit will be sufficient.

The sky and thermal background, as well as residual straylight, is estimated from blank sky observations if these are available in the sequence of input frames or by combining (dithered) science frames. The initial wavelength solution is taken from the daylight calibration. It may be checked and corrected by measuring atmospheric lines if a sufficient number is available in the limited wavelength range.

The recipe produces the following (intermediate) data products:

- Reduced 2D detector images. These are accompanied by additional information describing the geometry of the slice layout, target position and wavelength calibration to the extent that the exposure can be combined with other exposures into a single rectified spectral cube. This information can be stored in the FITS header or a table extension.

- A rectified spectral cube for each exposure with a linear wavelength grid, constructed by resampling each spectral slice onto a spatial-wavelength grid common to all slices. The spatial pixels are rectangular with along-slit pixel scale given by the detector pixel scale and the across-slit pixel scale given by the slice width.

- A spectral cube obtained by combining all exposures taken within a template. This step involves the image reconstruction discussed in Section {ref}`ssec:image_reconstruction`.

For the nominal mode, each output is a single-extension FITS file corresponding to one echelle order. For the extended mode, each of the echelle orders results in an extension in a multi-extension FITS file.

The LM-band images that are taken in parallel with the IFU exposures are processed with {rec}`metis_lm_img_basic_reduce`.

```{recipe} metis_ifu_reduce

```

(fig:metis_ifu_reduce)=

(sssec:ifu_telluric)=
(rec:metis_ifu_telluric)=
## {rec}`metis_ifu_telluric`: IFU telluric absorption correction (OUTDATET!)

This recipe derives calibration products from either a reduced science observation, or a reduced standard star observation. For standard star observations the recipe derives the flux calibration and the telluric absorption correction. For science observations, the recipe only derives the telluric absorption correction.

The preferred approach to correct for the telluric absorption is to derive the correction directly from the science data. However, deriving the telluric absorption correction from the standard star is more conventional, and will be used if the telluric absorption cannot be determined from the science data. The resolution of the {ac}`IFU` is higher than the {ac}`LSS`, so it might be less relevant to use the standard star for the telluric correction.

A telluric correction is determined by this recipe by automatically extracting a 1D spectrum from “object” pixels identified by a thresholding algorithm. `molecfit` is applied to this spectrum and the correction is mapped back to the reduced 2D images or 3D cubes using the wavelength images.

In an interactive environment the telluric correction may be improved by asking the user to define an extraction aperture adapted to the target structure.

The actual calibration through the application of these corrections is done in {rec}`metis_ifu_calibrate`. The workflow orchestration rules will prefer the telluric correction from the science data if both are available and of sufficient quality.

```{recipe} metis_ifu_telluric

```

(fig:metis_ifu_telluric)=

(sssec:ifu_telluric_new)=
(rec:metis_ifu_telluric_new)=
## {rec}`metis_ifu_telluric`: IFU telluric absorption correction (NEW!)
 To Be adapted to the telluriccorr package of ESO –\> WK to make 3 recipes out of it

(rec:metis_ifu_calibrate)=
(sssec:ifu_calibrate)=
## {rec}`metis_ifu_calibrate`: calibrate IFU science data

This recipe applies the calibrations from {rec}`metis_ifu_telluric` to an {ac}`IFU` science observation. In particular, the recipe will apply a telluric absorption correction and it will perform flux calibration (that is, conversion of pixel values to physical units).

The telluric correction could be derived through different means, e.g. from the science data itself or from a standard star. The workflow orchestration system will perform the selection of the best calibration data to use; this recipe simply performs the calibration.

```{recipe} metis_ifu_calibrate

```

(fig:metis_ifu_calibrate)=

(sssec:ifu_sci_postprocess)=
(sssec:ifu_postprocess)=
(rec:metis_ifu_postprocess)=
## {rec}`metis_ifu_postprocess`: IFU science postprocessing

This recipe combines a number of reduced IFU exposures covering a different spatial and wavelength ranges into a single data cube. The positions and orientations of the exposures may differ as follows (cf. {cite}`METIS-operational_concept`):

Spatial dithering:

:   The target is placed at different positions along and across the slice. Along-slice dithering aids in background subtraction, across-slice dithering is necessary image reconstruction given that the slice width undersamples the PSF.

Field rotation:

:   The field is rotated by 90 degrees between exposures. The cube of a single exposure has different pixel scales along and across the slice. The goal of combining exposures at different rotation angles is to reconstruct images on a square grid with pixel scale given by the detector scale (8.2 mas). The exact procedure remains to be investigated; one of the major challenges is to find the exact centre of rotation (Sect. 8.9 of {cite}`DRLS`).

Spectral dithering:

:   Sequences of exposures are taken at various echelle angles in order to cover an increased contiguous wavelength range. In the extended mode, such a sequence may cover the wavelength gaps between echelle order coverage.

In order to allow co-addition of data from separate OBs, possibly taken months apart, the wavelengths will be corrected to the heliocentric reference system before co-addition.

The recipe is only used in the science-grade pipelines, not at the observatory.

```{recipe} metis_ifu_postprocess

```

(fig:metis_ifu_sci_postprocess)=

(sssec:ifu_distortion)=
(rec:metis_ifu_distortion)=
## {rec}`metis_ifu_distortion`: IFU distortion calibration

Calibration of the geometric distortion of the IFU is done by observing a pin hole mask located in a focal plane within the instrument. The distortion is described in terms of a polynomial model whose coefficients can be used to map positions in the detector array to sky positions. Measurement of the FWHM of the spots gives an indication of the variation of spectral resolution across the field of view.

```{recipe} metis_ifu_distortion

```

(fig:metis_ifu_distortion)=
