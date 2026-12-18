(sec:drl_functions_img)=
# IMG observing mode
(drl:metis_img_detrend)=
## Detrending
Name

:   {drl}`metis_img_detrend`

Purpose

:   Remove detector signals

Used in recipes

:   {rec}`metis_lm_img_basic_reduce`

Input

:   - `metis_image *input`

    - `const metis_image *dark` ({item}`MASTER_DARK_det`)

    - `const metis_image *flat` ({item}`MASTER_IMG_FLAT_LAMP_LM`, {item}`MASTER_IMG_FLAT_LAMP_N`, {item}`MASTER_IMG_FLAT_TWILIGHT_LM`, {item}`MASTER_IMG_FLAT_TWILIGHT_N`)

Outputs

:   - `metis_image *output` ({item}`LM_SCI_BASIC_REDUCED`, {item}`LM_STD_BASIC_REDUCED`)

    - `cpl_error_code`

General description

:   Subtract dark and divide by flat field

Mathematical description

:   See Section {ref}`rec:metis_lm_img_basic_reduce`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_img_skybackground_build)=
## Building sky background
Name

:   {drl}`metis_img_skybackground_build`

Purpose

:   Building thermal background signals

Used in recipes

:   {rec}`metis_lm_img_background`

Input

:   `metis_imagelist *input`

Outputs

:   - `metis_image *sky` ({item}`LM_SCI_BKG`, {item}`LM_STD_BKG`)

    - `cpl_error_code`

General description

:   Create sky background frame from input images thorough averaging and object rejection

Mathematical description

:   See Section {ref}`rec:metis_lm_img_background`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_img_skybackground_removal)=
## Remove sky background
Name

:   {drl}`metis_img_skybackground_removal`

Purpose

:   Remove sky background signals

Used in recipes

:   {rec}`metis_lm_img_background`

Input

:   - `metis_image *input`

    - `const metis_image *sky` ({item}`LM_SCI_BKG`, {item}`LM_STD_BKG`)

Outputs

:   - `metis_image *output` ({item}`LM_SCI_BKG_SUBTRACTED`,{item}`LM_STD_BKG_SUBTRACTED` )

    - `cpl_error_code`

General description

:   Subtract calculated sky backround from images

Mathematical description

:   See Section {ref}`rec:metis_lm_img_background`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:lm_img_flat)=
(drl:metis_lm_img_flat)=
## Create master LM flat

Name

:   {drl}`metis_lm_img_flat`

Purpose

:   Create master flat field for the LM-band imaging detector

Used in recipes

:   {rec}`metis_lm_img_flat`

Input

:   `metis_imagelist *input`

Other inputs

:   - combination method (`median`, `mean`, `sigclip`,…)

    - parameters for combination method

QC outputs

:   QC LM MFLAT RMS

Outputs

:   - `metis_image *flat` ({item}`MASTER_IMG_FLAT_LAMP_LM`, {item}`MASTER_IMG_FLAT_TWILIGHT_LM`)

    - `cpl_error_code`

General description

:   Create a master flat field from a sequence of images

Mathematical description

:   Combine images with the same DIT, fit slope of pixels against illumination level

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:n_img_flat)=
(drl:metis_n_img_flat)=
## Create master N flat

Name

:   {drl}`metis_n_img_flat`

Purpose

:   Create master flat field for the N-band imaging detector

Used in recipes

:   {rec}`metis_n_img_flat`

Input

:   `metis_imagelist *input`

Other inputs

:   - combination method (`median`, `mean`, `sigclip`,…)

    - parameters for combination method

QC outputs

:   QC N MFLAT RMS

Outputs

:   - `metis_image *flat` ({item}`MASTER_IMG_FLAT_LAMP_N`, {item}`MASTER_IMG_FLAT_TWILIGHT_N`)

    - `cpl_error_code`

General description

:   Create a master flat field from a sequence of images

Mathematical description

:   Combine images with the same DIT, fit slope of pixels against illumination level

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:update_lm_flat_mask)=
(drl:metis_update_lm_flat_mask)=
## Flag deviant pixels in LM flat field

Name

:   {drl}`metis_update_lm_flat_mask`

Purpose

:   Flag deviant pixels in the LM master flat and update the image mask

Used in recipes

:   {rec}`metis_lm_img_flat`

Input

:   - `const metis_image *input`

    - Threshold(s) for deviant pixel detection

QC outputs

:   - QC LM FLAT NBADPIX

    - QC LM FLAT MEAN

    - QC LM FLAT RMS

Outputs

:   - `metis_image *mask` ({item}`MASTER_IMG_FLAT_LAMP_N`, {item}`MASTER_IMG_FLAT_TWILIGHT_N`)

    - `cpl_error_code`

General description

:   Flag deviant pixels in master flat and update image quality mask

Mathematical description

:   flag pixels outside the provided threshold(s)

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:update_n_flat_mask)=
(drl:metis_update_n_flat_mask)=
## Flag deviant pixels in N flat field

Name

:   {drl}`metis_update_n_flat_mask`

Purpose

:   Flag deviant pixels in the N master flat and update the image mask

Used in recipes

:   {rec}`metis_n_img_flat`

Input

:   flat `const metis_image *input`

Other Inputs

:   Threshold(s) for deviant pixel detection

QC outputs

:   - QC N FLAT NBADPIX

    - QC N FLAT MEAN

    - QC N FLAT RMS

Outputs

:   - `metis_image *mask` ({item}`MASTER_IMG_FLAT_LAMP_N`, {item}`MASTER_IMG_FLAT_TWILIGHT_N`)

    - `cpl_error_code`

General description

:   Flag deviant pixels in master flat and update image quality mask

Mathematical description

:   flag pixels outside the provided threshold(s)

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_derive_gain)=
## metis_derive_gain
Name

:   {drl}`metis_derive_gain`

Purpose

:   Determine the gain.

Used in recipes

:   {rec}`metis_det_lingain`

Input

:   $n\times$ `const double *means`

Outputs

:   - double \*gain (gain \[e/adu\])

    - `cpl_error_code`

General description

:   Determine the gain as the slope of variance against mean of detlin images.

Mathematical description

:   See Section {ref}`sssec:gain`

Quality assessment

:   Through QC parameters

Error conditions

:   None.

(drl:metis_derive_nonlinearity)=
## metis_derive_nonlinearity
Name

:   {drl}`metis_derive_nonlinearity`

Purpose

:   Determine the non-linearity coefficients.

Used in recipes

:   {rec}`metis_det_lingain`

Input

:   `metis_imagelist *input` (Dark corrected non-linearity raws)

Outputs

:   - `metis_image *linearity` ({item}`LINEARITY_det`)

    - `cpl_error_code`

General description

:   Determine the non-linearity coefficients from a sequence of images

Mathematical description

:   low-order polynomial fit of the individual pixel values as function of the illumination intensity

Quality assessment

:   Through QC parameters

Error conditions

:   None.

(drl:metis_lm_calculate_std_flux)=
## Measure LM band flux of standard star
Name

:   {drl}`metis_lm_calculate_std_flux`

Purpose

:   Calculate LM band flux and position of standard star in detector units

Used in recipes

:   {rec}`metis_lm_img_std_process`

Input

:   `const metis_image *input`

QC outputs

:   - {qc}`QC LM IMG STD BACKGD RMS`

    - {qc}`QC LM STD PEAK CNTS`

    - {qc}`QC LM STD APERTURE CNTS`

    - {qc}`QC LM STD STREHL`

    - {qc}`QC LM STD AIRMASS`

Outputs

:   - `hdrl_catalogue_result *star` (position and flux of stars in detector units)

    - `cpl_error_code`

General description

:   Perform phototometry of standard star in detector units on a sequence of images

Mathematical description

:   See Section {ref}`sssec:lm_img_photstd`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:n_std_flux)=
(drl:metis_n_calculate_std_flux)=
## Measure N band flux of standard star

Name

:   {drl}`metis_n_calculate_std_flux`

Purpose

:   Calculate N band flux and position of standard star in detector units

Used in recipes

:   {rec}`metis_n_img_std_process`

Input

:   `const metis_image *input`

QC outputs

:   - {qc}`QC N IMG STD BACKGD RMS`

    - {qc}`QC N STD PEAK CNTS`

    - {qc}`QC N STD APERTURE CNTS`

    - {qc}`QC N STD STREHL`

    - {qc}`QC N STD AIRMASS`

Outputs

:   - `hdrl_catalogue_result *star` (position and flux of stars in detector units)

    - `cpl_error_code`

General description

:   Perform phototometry of standard star in detector units on a sequence of chop-nod images

Mathematical description

:   See Section {ref}`n_img_std_process`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_calculate_std_fluxcal)=
## Calculate flux calibration
Name

:   {drl}`metis_calculate_std_fluxcal`

Purpose

:   Calculate the conversion between instrumental and physical flux units

Used in recipes

:   {rec}`metis_lm_img_std_process`

Input

:   `hdrl_catalogue_result *star` (Flux of standard star in instrumental units)

Other inputs

:   `hdrl_catalogue_result *standard` (photometric standard catalogue)

Outputs

:   - `cpl_table *fluxcal` ({item}`FLUXCAL_TAB`)

    - `cpl_error_code`

General description

:   Calculate conversion of flux from instrumental to physical flux units

Mathematical description

:   See Section {ref}`sssec:lm_img_photstd`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_calculate_detection_limits)=
## Calculate detection limits
Name

:   {drl}`metis_calculate_detection_limits`

Purpose

:   Calculate Detection Limits

Used in recipes

:   {rec}`metis_lm_img_std_process`

Input

:   `const metis_image *input`

Other Inputs

:   `const cpl_table *fluxcal` ({item}`FLUXCAL_TAB`)

QC outputs

:   - QC det LM SENSITIVITY

    - QC det LM AREA SENSITIVITY

Outputs

:   - `double *detlim` (detection limit for standard star)

    - `cpl_error_code`

General description

:   Calculate detection limit of a standard star

Mathematical description

:   See Section {ref}`sssec:lm_img_photstd`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:img_peakcentroid)=
(drl:metis_detect_centroid_peak)=
## Detect peak centroid location

Name

:   {drl}`metis_detect_centroid_peak`

Purpose

:   Detect the location of a source peak by a centroid

Used in recipes

:   - {rec}`metis_cal_chophome`

    - {rec}`metis_lm_adc_slitloss`

    - {rec}`metis_n_adc_slitloss`

Input

:   `metis_imagelist *input`

Outputs

:   - `cpl_table *centroid` (Location of detected peak in pixels)

    - `cpl_error_code`

 

:   General description: Calculate the centroid of a detected source

Mathematical description

:   standard method

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_scale_image_flux)=
## Convert LM image to physical flux
Name

:   {drl}`metis_lm_scale_image_flux`

Purpose

:   Calculate the conversion between instrumental and physical flux units

Used in recipes

:   {rec}`metis_lm_img_calibrate`

Input

:   - `metis_image *input`

    - `const cpl_table *fluxcal` ({item}`FLUXCAL_TAB`)

Other inputs

:   None

QC outputs

:   None

Outputs

:   `metis_image *output` ({item}`LM_SCI_CALIBRATED`)

General description

:   Convert instrumental flux to ph/s

Mathematical description

:   See Section {ref}`sssec:lm_img_calibrate`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_update_header_distortion)=
## Add LM calibration information to header
Name

:   {drl}`metis_lm_update_header_distortion`

Purpose

:   Update the FITS header with calibration data (WCS, distortion, units)

Used in recipes

:   {rec}`metis_lm_img_calibrate`

Input

:   - `metis_image *input`

    - `const cpl_table *disttab` ({item}`LM_DISTORTION_TABLE`)

QC outputs

:   None

Outputs

:   - `metis_image *output` ({item}`LM_SCI_CALIBRATED`)

    - `cpl_error_code`

General description

:   Add disortion, WCS and BUNIT information to FITS header

Mathematical description

:   See Section {ref}`sssec:lm_img_calibrate`

Quality assessment

:   None

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_n_scale_image_flux)=
## Convert N image to physical flux
Name

:   {drl}`metis_n_scale_image_flux`

Purpose

:   Calculate the conversion between instrumental and physical flux units

Used in recipes

:   {rec}`metis_n_img_calibrate`

Input

:   - `metis_image *input`

    - `cpl_table *fluxcal` ({item}`FLUXCAL_TAB`)

Other inputs

:   None

QC outputs

:   None

Outputs

:   - `metis_image *output` ({item}`N_SCI_CALIBRATED`)

    - `cpl_error_code`

General description

:   Convert instrumental flux to ph/s

Mathematical description

:   See Section {ref}`sssec:n_img_calibrate`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_n_update_header_distortion)=
## Add N calibration information to header
Name

:   {drl}`metis_n_update_header_distortion`

Purpose

:   Update the FITS header with calibration data (WCS, distortion, units)

Used in recipes

:   {rec}`metis_n_img_calibrate`

Input

:   - `metis_image *input`

    - `const cpl_table *disttab` ({item}`N_DISTORTION_TABLE`)

QC outputs

:   None

Output FITS files

:   `metis_image *output` ({item}`N_SCI_CALIBRATED`)

Outputs

:   `cpl_error_code`

General description

:   Add disortion and BUNIT information to FITS header

Mathematical description

:   See Section {ref}`sssec:n_img_calibrate`

Quality assessment

:   None

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_fit_distortion)=
## Fit distortion parameters
Name

:   {drl}`metis_fit_distortion`

Purpose

:   Fit optical distortion coefficients based on pinhole mask image

Used in recipes

:   - {rec}`metis_lm_img_distortion`

    - {rec}`metis_n_img_distortion`

Function Parameters

:   parameters for fitting routine

Input

:   - `const hdrl_catalogue_result *input` (catalogue of input sources)

    - `const cpl_table *pinhole` ({item}`PINHOLE_TABLE`)

QC outputs

:   - {qc}`QC LM DISTORT RMS` or {qc}`QC N DISTORT RMS`

    - {qc}`QC LM DISTORT NSOURCE` or {qc}`QC N DISTORT NSOURCE`

Outputs

:   - `cpl_table *dist` ({item}`det_DIST_REDUCED`)

    - `metis_image *distmap` ({item}`det_DISTORTION_MAP`)

    - `cpl_table *disttab` {item}`det_DISTORTION_TABLE`

    - `cpl_error_code`

General description

:   Fit optical distortion coefficients to a polynomial based on pinhole mask image

Mathematical description

:   See Section {ref}`sssec:lm_img_distortion`

Quality assessment

:   None

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_cutout_region)=
## Cutout region around beam
Name

:   {drl}`metis_cutout_region`

Purpose

:   Cutout a region around a beam in N band image

Used in recipes

:   {rec}`metis_n_img_restore`

Function Parameters

:   Size of cutout region

Input

:   `metis_image *input`

 

:   QC outputs: None

Outputs

:   - `metis_image *output` (image cutout)

    - `cpl_error_code`

General description

:   Cutout a region around the positive and negative beams in an N-band image

Mathematical description

:   See Section {ref}`sssec:n_img_restoration`

Quality assessment

:   None

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.
