(sec:drl_functions_adi)=
# ADI observing mode
(drl:metis_lm_adi_cgrph_centroid)=
## Detect centroid in LM images
Name

:   {drl}`metis_lm_adi_cgrph_centroid`

Purpose

:   Detect the centroid in a sequence of LM band CVC/RAVC coronographic images

Used in recipes

:   {rec}`metis_img_adi_cgrph`

Input

:   `metis_imagelist *input`

Other inputs

:   {item}`LM_ON_AXIS_PSF_TEMPLATE`

QC outputs

:   {qc}`QC LM cgrph SCI FWHM nn`

Outputs

:   - `cpl_table *centroid` ({item}`lm_cgrph_CENTROID_TAB`)

    - `cpl_error_code`

General description

:   Centroiding of source in LM band coronagraphic images

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_n_adi_cgrph_centroid)=
## Detect centroid in N images
Name

:   {drl}`metis_n_adi_cgrph_centroid`

Purpose

:   Detect the centroids in a sequence of N band CVC/RAVC coronographic images

Used in recipes

:   {rec}`metis_img_adi_cgrph`

Input

:   `metis_imagelist *input`

Other inputs

:   {item}`N_ON_AXIS_PSF_TEMPLATE`

QC outputs

:   {qc}`QC N cgrph SCI FWHM nn`

Outputs

:   - `cpl_table *centroid` ({item}`n_cgrph_CENTROID_TAB`)

    - `cpl_error_code`

General description

:   Centroiding of source in N band coronagraphic images

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_adi_app_centroid)=
## Detect centroid in APP LM images
Name

:   {drl}`metis_lm_adi_app_centroid`

Purpose

:   Determine the centroid in a sequence of LM band APP coronographic images

Used in recipes

:   {rec}`metis_lm_adi_app`

Input

:   `metis_imagelist *input`

Other inputs

:   {item}`LM_ON_AXIS_PSF_TEMPLATE`

QC outputs

:   {qc}`QC LM APP SCI FWHM nn`

Outputs

:   - `cpl_table *centroid` ({item}`lm_app_CENTROID_TAB`)

    - `cpl_error_code`

General description

:   Determine source location in LM band APP coronagraphic images, through the {ac}`WFS-FS` position and by centroiding

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_adi_cgrph_psf)=
## Calculate median PSF for ADI LM band
Name

:   {drl}`metis_lm_adi_cgrph_psf`

Purpose

:   Calculate median PSF for sequence of ADI images

Used in recipes

:   {rec}`metis_img_adi_cgrph`

Function Parameters

:   - combination method (median, mean, sigma clipped...)

    - parameters for combination method

Input

:   - `metis_imagelist *input`

    - `cpl_table *centroid` ({item}`lm_cgrph_CENTROID_TAB`)

QC outputs

:   {qc}`QC det cgrph SCI FWHM nn`

Outputs

:   - `metis_image *psf_median` ({item}`lm_cgrph_PSF_MEDIAN`)

    - `cpl_error_code`

General description

:   Calculation of median PSF for sequence of ADI images 

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_n_adi_cgrph_psf)=
## Calculate median PSF for ADI N band
Name

:   {drl}`metis_n_adi_cgrph_psf`

Purpose

:   Calculate median PSF for sequence of ADI images

Used in recipes

:   {rec}`metis_img_adi_cgrph`

Function Parameters

:   - combination method (median, mean, sigma clipped...)

    - parameters for combination method

Input

:   - `metis_imagelist *input`

    - `cpl_table *centroid` ({item}`n_cgrph_CENTROID_TAB`)

QC outputs

:   {qc}`QC det cgrph SCI FWHM nn`

Outputs

:   - `metis_image *psf_median` ({item}`n_cgrph_PSF_MEDIAN`)

    - `cpl_error_code`

General description

:   Calculation of median PSF for sequence of ADI images 

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_adi_app_psf)=
## Calculate median PSF for APP LM band
Name

:   {drl}`metis_lm_adi_app_psf`

Purpose

:   Calculate median PSF for sequence of ADI images

Used in recipes

:   {rec}`metis_lm_adi_app`

Function Parameters

:   - combination method (median, mean, sigma clipped...)

    - parameters for combination method

Input

:   - `metis_imagelist *input`

    - `cpl_table *centroid` ({item}`LM_app_CENTROID_TAB`)

QC outputs

:   {qc}`QC det APP SCI FWHM nn`

Outputs

:   - `metis_image *psf_median` ({item}`lm_app_PSF_MEDIAN`)

    - `cpl_error_code`

General description

:   Calculation of median PSF for sequence of ADI images 

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_merge_app_adi_psf)=
(drl:metis_lm_merge_app_psf)=
## Merge PSFs for LM band APP image

Name

:   {drl}`metis_lm_merge_app_psf`

Purpose

:   Merge the components of the PSF for an LM band APP coronagraph image

Used in recipes

:   {rec}`metis_lm_adi_app`

Function Parameters

:   - combination method (median, mean, sigma clipped...)

    - parameters for combination method

Input

:   `metis_imagelist *input`

QC outputs

:   None

Outputs

:   - `metis_image *output` (merged PSF)

    - `cpl_error_code`

General description

:   Merge the components of the PSF for an LM band APP coronagraph image

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_adi_regrid)=
## Apply distortion correction
Name

:   {drl}`metis_adi_regrid`

Purpose

:   Apply distortion correction and regrid to align images

Used in recipes

:   {rec}`metis_img_adi_cgrph`

Function Parameters

:   - Resampling method

    - parameters for resampling method

Input

:   - `metis_imagelist *input`

    - `cpl_table *centroid` ({item}`det_cgrph_CENTROID_TAB`)

    - `cpl_table *disttab` ({item}`det_DISTORTION_TABLE`)

QC outputs

:   None

Outputs

:   - `metis_image *output` ({item}`det_cgrph_SCI_CENTRED`)

    - `cpl_error_code`

General description

:   Apply the distortion correction and align images on a subpixel scale

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_ifu_adi_regrid)=
## Regrid IFU image
Name

:   {drl}`metis_ifu_adi_regrid`

Purpose

:   Apply distortion correction, perform square pixel reconstruction, and regrid to align images

Used in recipes

:   {rec}`metis_img_adi_cgrph`

Function Parameters

:   - Resampling method

    - parameters for resampling method

Input

:   - `metis_imagelist *input`

    - `cpl_table *centroid` ({item}`det_cgrph_CENTROID_TAB`)

    - `cpl_table *disttab` ({item}`det_DISTORTION_TABLE`)

QC outputs

:   None

Outputs

:   - `metis_image *output` {item}`det_cgrph_SCI_CENTRED`

    - `cpl_error_code`

General description

:   Apply the distortion correction, perform square pixel reconstruction, and align images on a subpixel scale

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_adi_derotate)=
## Derotate ADI images
Name

:   {drl}`metis_adi_derotate`

Purpose

:   Derotate a sequence of coronagraphic images

Used in recipes

:   {rec}`metis_img_adi_cgrph`

 

:   Function Parameters: method for resampling

Input

:   `metis_imagelist *input`

QC outputs

:   - {qc}`QC det cgrph SCI SNR MEAN`

    - {qc}`QC det cgrph SCI SNR PEAK`

Outputs

:   - `metis_image *output` ({item}`det_cgrph_SCI_DEROTATED_PSFSUB`)

    - `metis_image *output` {item}`det_cgrph_SCI_DEROTATED`

    - `metis_image *psf_median` ({item}`det_cgrph_PSF_MEDIAN`)

    - `cpl_error_code`

General description

:   derotate a sequence of ADI images

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_adi_cgrph_contrast)=
## Calculate contrast curve for LM band
Name

:   {drl}`metis_lm_adi_cgrph_contrast`

Purpose

:   Calculate contrast curves for a sequence of LM band coronagraphic images, for the RAVC/CVC coronagraph

Used in recipes

:   {rec}`metis_img_adi_cgrph`

 

:   Function Parameters: None

Input

:   - `metis_imagelist *input`

    - `metis_image *input` (Off-axis PSF reference)

QC outputs

:   - {qc}`QC LM cgrph SCI CONTRAST RAW LAMD`

    - {qc}`QC LM cgrph SCI CONTRAST ADI LAMD`

Outputs

:   - `hdrl_spectrum1D *output` ({item}`LM_cgrph_SCI_CONTRAST_RADPROF`)

    - `hdrl_spectrum1D *output` ({item}`LM_cgrph_SCI_CONTRAST_ADI`)

    - `hdrl_spectrum1D *throughput` ({item}`LM_cgrph_SCI_THROUGHPUT`)

    - `cpl_error_code`

General description

:   Calculate contrast curves for a sequence of LM band coronagraphic images, for the RAVC/CVC coronagraph

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_n_adi_cgrph_contrast)=
## Calculate contrast curve for N band
Name

:   {drl}`metis_n_adi_cgrph_contrast`

Purpose

:   Calculate contrast curves for a sequence of N band coronagraphic images, for the RAVC/CVC coronagraph

Used in recipes

:   {rec}`metis_img_adi_cgrph`

 

:   Function Parameters: None

Input

:   - `metis_imagelist *input`

    - `metis_image *input` (Off-axis PSF reference)

QC outputs

:   - {qc}`QC N cgrph SCI CONTRAST RAW LAMD`

    - {qc}`QC N cgrph SCI CONTRAST ADI LAMD`

Outputs

:   - `hdrl_spectrum1D *output` ({item}`N_cgrph_SCI_CONTRAST_RADPROF`)

    - `hdrl_spectrum1D *output` ({item}`N_cgrph_SCI_CONTRAST_ADI`)

    - `hdrl_spectrum1D *throughput` ({item}`N_cgrph_SCI_THROUGHPUT`)

    - `cpl_error_code`

General description

:   Calculate contrast curves for a sequence of N band coronagraphic images, for the RAVC/CVC coronagraph

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_lm_adi_app_contrast)=
## Calculate contrast curve for APP LM band
Name

:   {drl}`metis_lm_adi_app_contrast`

Purpose

:   Calculate contrast curves for a sequence of LM band coronagraphic images, for the APP coronagraph

Used in recipes

:   {rec}`metis_lm_adi_app`

 

:   Function Parameters: None

Input

:   - `metis_imagelist *input`

    - `metis_image *psf` (Off-axis PSF reference)

QC outputs

:   - {qc}`QC det APP SCI CONTRAST RAW LAMD`

    - {qc}`QC det APP SCI CONTRAST ADI LAMD`

Outputs

:   - `hdrl_spectrum1D *output` ({item}`LM_APP_SCI_CONTRAST_RADPROF`)

    - `hdrl_spectrum1D *output` ({item}`LM_APP_SCI_CONTRAST_ADI`)

    - `hdrl_spectrum1D *throughput` ({item}`LM_APP_SCI_THROUGHPUT`)

    - `cpl_error_code`

General description

:   Calculate contrast curves for a sequence of LM band coronagraphic images, for the APP coronagraph

Mathematical description

:   see Section {ref}`ssec:algo_app_imaging`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_adi_highpass_filter)=
## High-pass filtering of PSF Subtracted Data
Name

:   {drl}`metis_adi_highpass_filter`

Purpose

:   Perform high pass-filtering of PSF subtracted data to improve noise characteristics.

Used in recipes

:   {rec}`metis_lm_adi_app`, {rec}`metis_img_adi_cgrph`, {rec}`metis_ifu_adi_cgrph`

Function Parameters

:   - filtering method (median, laplace)

    - filter width

Input

:   `metis_imagelist *input`

QC outputs

:   None

Outputs

:   - `metis_imagelist *output` (images updated with the filtered data) `metis_imagelist *output` ({item}`LM_cgrph_SCI_HIFILT`) or

    - `metis_imagelist *output` ({item}`N_cgrph_SCI_HIFILT`) or

    - `metis_imagelist *output` ({item}`IFU_cgrph_SCI_HIFILT`)

    - `cpl_error_code`

General description

:   Perform high pass-filtering of PSF subtracted data to improve noise characteristics. The image(s) are updated, while the optional output to FITS file is the component subtracted from the input image(s).

Mathematical description

:   see Section {ref}`adi_highfilt`

Quality assessment

:   N/A

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.
