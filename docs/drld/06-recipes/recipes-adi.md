(ssec:ADI_postprocessing)=
# ADI post processing recipes
The following recipes can be used by astronomers in an offline way to perform basic ADI processing on data which have already undergone basic calibration, via the standard LM/N processing methods. As it relies on reduced data they will not be executed in a scheduled way at the telescope. For more detailed HCI reductions the observers will have to rely on their own more specialized code, but intermediate data products will be optionally provided in these recipes to facilitate their dedicated HCI reductions. Potentially these three recipes can be combined into one with a logical decision tree. To minimize interpolation artefacts any interpolation steps are to be combined as much as possible. Bad pixel maps and image stacks without background subtraction are available as output from the earlier science processing recipes.

(sssec:adi_img_vc)=
## {rec}`metis_img_adi_cgrph`: IMG_LM/N RAVC/CVC ADI post processing
The following recipes is applicable for ADI post processing for the LM and N band, and CVC/RAVC coronagraphs. An input set of observations consists of a time sequence of pupil-tracked images in LM or N band, which have already undergone basic calibration.

For each image, the centroid of the central source is determined (from QACITS telemetry or via cross-correlation with a template, see also Subsection {ref}`adi_center`), distortion corrections are performed, and the images are aligned on a subpixel scale. The temporal median of the coronagraphic image cube (hereafter called median PSF) is then estimated and subtracted from all images following the first step of the standard ADI technique of Marois et al (2006), which implicitly also subtracts the thermal background. Each image is then derotated using the known position angle and combined to produce the final science image. In addition, the images prior to ADI subtraction are derotated and combined to produce a second final image.

In addition to the final images, the calibrated cube is used to calculate the raw and post-ADI contrast curves as well as the ADI throughput curve. The raw contrast is the flux level in the coronagraphic image divided by the peak flux level of the star given by the unsaturated off-axis reference psf (taking into account any neutral density transmission curves). The post-ADI contrast curve is based on the statistics of the ADI processed image cube and typically calculated at a significance level of $5\sigma$. The intrinsic radial throughput of the coronagraph is taken from static calibrations while the post-processing losses are estimated from injection and retrieval of artificial companions with a known brightness and separation.

Off-axis unsaturated PSFs which are needed for the ADI process are either collected as part of the observations, static calibrations or available from the QACITS control loop. If collected as part of the OB they are processed by the regular science recipes (with compensation of any neutral density transmission).

```{recipe} metis_img_adi_cgrph

```

(rec:metis_img_adi_cgrph)=

(fig:metis_det_adi_ravc)=

(sssec:adi_img_app)=
## {rec}`metis_lm_adi_app`: IMG_LM APP ADI post processing
The following recipe is applicable for ADI post processing for the LM band, in combination with the APP coronagraph. It is very similar to the recipe for RAVC/CVC coronagraphs, with the addition of steps for merging together the two half PSFs, and of applying an angular wedge mask before the derotation and stacking, and contrast curve calculations steps. An input set of observations consists of a time sequence of pupil-tracked images in LM band, which have already undergone basic calibration.

For each image, the centroid of the central source is determined for all three PSFs and distortion corrections are performed. The PSFs are aligned at a sub-pixel scale and extracted; the extracted coronagraphic PSFs are merged to produce a complete PSF and the third PSF is used to form a cube of calibrated leakage PSFs. The median PSF is estimated and subtracted from each frame of the merged coronagraphic PSF. Each image is then derotated to place the images at the same on-sky angle and combined (median/mean/sigmaclipped...) to produce the final stacked science image. In addition, the images prior to ADI subtraction are derotated and combined to produce a second final stacked image.

In addition to the final images, the stack of derotated, PSF subtracted images are used to calculate the raw and post-ADI contrast curves as well as the ADI throughput curve and coverage map containing the effective number of included frames.

```{recipe} metis_lm_adi_app

```

(rec:metis_lm_adi_app)=

(fig:metis_lm_adi_app)=

(sssec:adi_ifu)=
## {rec}`metis_ifu_adi_cgrph`: IFU ADI post processing
The following recipe is applicable for ADI post processing for the IFU data cubes and the RAVC/CVC and APP coronagraphs. As only a single target can be targeted in the limited field of view the methods overlap between coronagraphs. For the IFU observations, the input is a set of reduced 3D (spectral and spatial) data cubes on a rectified grid. Note that the reduction steps after the square pixel reconstruction are essentially identical to the non-IFU case, except for an added dimension to loop over.

For each wavelength slice in each cube the centroid is determined by a QACITS-like algorithm in the case of the focal plane coronagraphs (RAVC/CVC) or through 2D cross-correlation with a template PSF for the APP coronagraph. This centroid information is stored in a table together with timestamps, parallactic angle and bad frame flags (based on AO loop status, AO performance, atmospheric parameters and centroid offset). As the ADI step requires square pixels following previous work on combining ADI techniques with IFUs (such as SPHERE/IFS, SINFONI), the rectangular spatial grid is interpolated or nearest neighbor filled to produce a square pixel image. It is acknowledged that one spatial dimension is undersampled which may lead to reduced performance compared to a Nyquist-sampled PSF. The mean/median/sigmaclipped PSF (in time) is estimated for each wavelength and subtracted from each image in the cube. After derotation the cubes are combined in time to give a coadded cube. For the APP a wedge shape is used. The limited field of view of the IFU means that only one APP dark hole can be centered on the IFU. The derotated cubes are also used to generate post ADI contrast curves and contrast curves with input from the radial coronagraph throughput profile and off-axis PSFs. In addition coverage maps are produced.

(rec:metis_ifu_adi_cgrph)=
````{planned-recipe} metis_ifu_adi_cgrph
:reason: no such recipe in pymetis

Name

:   {rec}`metis_ifu_adi_cgrph`

Purpose

:   Classical ADI post processing for APP/CVC/RAVC coronagraphs with IFU

Requirements

:   {req}`METIS-5989`

Templates

:   None

Type

:   Science

Input data

:   - {item}`IFU_SCI_CUBE_CALIBRATED`

    - {item}`IFU_DISTORTION_TABLE`

    - {item}`IFU_cgrph_SCI_THROUGHPUT`

    - {item}`IFU_OFF_AXIS_PSF_RAW`

    - {item}`IFU_ON_AXIS_PSF_TEMPLATE`

Matched keywords

:   {fits}`DRS.MASK`

Parameters

:   - combination method (median, mean, sigclip, …)

    - parameters for combination method

    - resampling method

    - parameters for resampling method

    - high-pass filtering method (Laplacian / median box)

    - parameters for high-pass filtering (kernel/box size)

    - start and end limit to contrast curve (in $\lambda/D$)

    - frame exclusion thresholds dependent on AO parameters and centroid offset

Algorithm

:   - call {drl}`metis_det_adi_cgrph_centroid` to determine the location of the central PSFs

    - call {drl}`metis_ifu_adi_regrid` to perform distortion correction, square pixel reconstruction and sub-pixel alignment

    - call {drl}`metis_det_adi_cgrph_psf` to determine the median PSF

    - Subtract median PSF from all frames (`hdrl_imagelist_sub_image`)

    - optionally high pass filter all frames with {drl}`metis_adi_highpass_filter`

    - call {drl}`metis_adi_derotate` to derotate both ADI subtracted and unsubtracted images

    - coadd derotated images (`hdrl_imagelist_collapse`)

    - call `det_adi_cgrph_contrast` for raw and post processed images

Output data

:   - {item}`IFU_cgrph_SCI_CALIBRATED`

    - {item}`IFU_cgrph_SCI_CENTRED`

    - {item}`IFU_cgrph_CENTROID_TAB`

    - {item}`IFU_cgrph_SCI_SPECKLE`

    - {item}`IFU_cgrph_SCI_HIFILT`

    - {item}`IFU_cgrph_SCI_DEROTATED_PSFSUB`

    - {item}`IFU_cgrph_SCI_DEROTATED`

    - {item}`IFU_cgrph_SCI_CONTRAST_RADPROF`

    - {item}`IFU_cgrph_SCI_CONTRAST_ADI`

    - {item}`IFU_cgrph_SCI_THROUGHPUT`

    - {item}`IFU_cgrph_SCI_SNR`

    - {item}`IFU_cgrph_SCI_COVERAGE`

Expected accuracies

:   n/a

QC1 parameters

:   - {qc}`QC IFU cgrph SCI NEXP`

    - {qc}`QC IFU cgrph SCI FWHM nn`

    - {qc}`QC IFU cgrph SCI SNR MEAN`

    - {qc}`QC IFU cgrph SCI SNR PEAK`

    - {qc}`QC IFU cgrph SCI CONTRAST RAW LAMD`

    - {qc}`QC IFU cgrph SCI CONTRAST ADI LAMD`

hdrl functions

:   - `hdrl_imagelist_collapse`

    - `hdrl_imagelist_sub_image`

    - `hdrl_catalogue_compute`

    - `hdrl_resample_compute`

````

```{figure} ../figures/handdrawn/metis_ifu_adi_cgrph.svg
:name: fig:metis_ifu_adi_cgrph

{rec}`metis_ifu_adi_cgrph` – IFU ADI post processing for RAVC/CVC coronagraph.
```

(adi_center)=
## Centering
To determine the derotation center of the focal plane coronagraphs (CVC/RAVC) we use the position given by the QACITS telemetry which should be precise to less than $1/100$ $\lambda/D$ ($<1/50$ by requirement) and is typically updated at a rate of 0.1 Hz. As a backup we resort to cross-correlation with a template PSF.

For the pupil plane coronagraph (APP) we cross-correlate the unsaturated parts of the PSF with a template PSF. A Gaussian centroid might not deliver an accurate derotation center because the APP PSF is not symmetric but the use of a PSF template will correct for this effect.

(adi_highfilt)=
## High-pass filtering of PSF subtracted cube
To improve the noise characteristics of the image and therefore the achievable contrast, especially in the presence of a time-variable wind driven halo, a high-pass filtering step can be optionally applied. Two options are available: a simple median filtering with an $N$ by $N$ box, and also Laplacian filtering with an odd-sized kernel of size $N$ by $N$. In the case of IFU cubes (including the spectral dimension) the filtering is done for each wavelength slice and for each timestep.
