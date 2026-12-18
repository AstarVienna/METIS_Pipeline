(sec:drl_functions_lss)=
# LSS observing mode
(drl:metis_correctorder)=
(drl:metis_correct_order_bg)=
## Order background correction

Name

:   {drl}`metis_correct_order_bg`

Purpose

:   Removal of order background contamination (e.g. stray light)

Used in recipes

:   - {rec}`metis_lm_lss_rsrf`

    - {rec}`metis_n_lss_rsrf`

    - {rec}`metis_lm_lss_wave`

    - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_std`

    - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_sci`

Input

:   `metis_imagelist *input`

Output

:   - `metis_imagelist *input` (images corrected for order background contamination)

    - `cpl_error_code`

General description

:   Removal of stray light by a 2D-polynomial fits of the order background

Mathematical description

:   see Section {ref}`ssec:orderbg`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_subtractwcuoffillum)=
(drl:metis_subtract_wcu_off_illum)=
## Subtract WCU OFF frame from frame

(rec:subtrwcuoffillum)=
 Name

:   {drl}`metis_subtract_wcu_off_illum`

Purpose

:   Subtract a WCU-OFF frame

Used in recipes

:   - {rec}`metis_lm_lss_rsrf`

    - {rec}`metis_n_lss_rsrf`

    - {rec}`metis_lm_adc_slitloss`

    - {rec}`metis_n_adc_slitloss`

Input

:   `const metis_image *input`

Other inputs

:   None

Output

:   - `const metis_image *input` (images wiht WCU off frame subtracted)

    - `cpl_error_code`

General description

:   Subtracts a WCU-OFF frame from an WCU image

Mathematical description

:   see {cite}`pis02` and {cite}`pis21`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_calcbb)=
(drl:metis_calc_bb)=
## Calculate blackbody spectrum

(rec:calcbb)=
 Name

:   {drl}`metis_calc_bb`

Purpose

:   Calculate blackbody spectrum

Used in recipes

:   - {rec}`metis_lm_lss_rsrf`

    - {rec}`metis_n_lss_rsrf`

Input

:   `double *temp` (temperature parameter)

Outputs

:   - `hdrl_spectrum1D *bb`

    - `cpl_error_code`

General description

:   Calculates a blackbody spectrum for the {ac}`RSRF` normalisation

Mathematical description

:   usual Planck formula

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_normrsrf)=
(drl:metis_norm_flat)=
## Normalise RSRF

(drl:metis_normflat)=
 Name

:   {drl}`metis_norm_flat`

Purpose

:   Creates normalised flats from {item}`LM_LSS_RSRF_RAW` / {item}`N_LSS_RSRF_RAW`

Used in recipes

:   - {rec}`metis_lm_lss_rsrf`

    - {rec}`metis_n_lss_rsrf`

Input

:   - `const metis_image *input`

    - `const metis_image *rsrf` ({item}`LM_LSS_RSRF_RAW` , {item}`N_LSS_RSRF_RAW`)

Output

:   - `const metis_image *input` (normalized flat field)

    - `cpl_error_code`

General description

:   Creates normalised {ac}`RSRF`

Mathematical description

:   see {cite}`pis02` and {cite}`pis21`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_normspec)=
(drl:metis_norm_spec)=
## Normalise spectrum

(drl:metis_norm_tss)=
 Name

:   {drl}`metis_norm_spec`

Purpose

:   Creates unity-normalised version from an input {ac}`STD` spectra

Used in recipes

:   - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_std`

Input

:   `hdrl_spectrum1D *input`

Output

:   - `hdrl_spectrum1D *input`

    - `cpl_error_code`

General description

:   Creates normalised version of a {ac}`STD` input spectrum by fitting the continuum and subsequent division of the fit

Mathematical description

:   Polynomial fit on regions known to contain continuum only; these regions will be defined in Table {item}`REF_STD_CAT`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_applyrsrf)=
(drl:metis_apply_rsrf)=
## Apply RSRF

Name

:   {drl}`metis_apply_rsrf`

Purpose

:   - applies {item}`MASTER_LM_LSS_RSRF` to LM-frames

    - applies {item}`MASTER_N_LSS_RSRF` to N-frames

Used in recipes

:   - {rec}`metis_lm_lss_trace`

    - {rec}`metis_n_lss_trace`

    - {rec}`metis_lm_lss_wave`

    - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_std`

    - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_sci`

    - {rec}`metis_lm_adc_slitloss`

    - {rec}`metis_n_adc_slitloss`

Inputs

:   `const metis_image *input`

Output

:   - `const metis_image *input` (flat-fielded image)

    - `cpl_error_code`

General description

:   Normal flatfield process for correcting pixel-to-pixel sensitivities

Mathematical description

:   Division by {item}`MASTER_LM_LSS_RSRF` or {item}`MASTER_N_LSS_RSRF`, respectively

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_determine_response)=
## Determine response
Name

:   {drl}`metis_determine_response`

Purpose

:   Determination of the spectral response function

Used in recipes

:   - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_std`

Input

:   `const hdrl_spectrum1D *input`

Other inputs

:   `const hdrl_spectrum1D *standard`

Outputs

:   - `hdrl_spectrum1D *output` (spectral response function)

    - `cpl_error_code`

General description

:   Determination of the instrumental response function to be used for the absolute flux calibration

Mathematical description

:   see HDRL manual

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_remove_sky_background)=
(rec:removeskybackground)=
## Remove sky background
 Name

:   {drl}`metis_remove_sky_background`

Purpose

:   Remove sky background from spectra

Used in recipes

:   - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_std`

    - {rec}`metis_n_lss_sci`

Input

:   `metis_image *input`

Outputs

:   - `metis_image *output` (background subtracted image)

    - `cpl_error_code`

General description

:   Removes the sky emission background (nodding/chop-nodding technique)

Mathematical description

:   see {cite}`METIS-operational_concept`, Section 1.4

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_slit_curvature)=
(rec:slitcurvature)=
## Slit curvature detection
 Name

:   {drl}`metis_slit_curvature`

Purpose

:   Determines the slit curvature along the orders

Used in recipes

:   - {rec}`metis_lm_lss_wave`

    - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_std`

    - {rec}`metis_n_lss_sci`

Input

:   `const metis_image *input`

Outputs

:   - `double *curvature` (curvature parameters)

    - `cpl_error_code`

General description

:   Determines the tilt and shear of the orders using the sky emission lines

Mathematical description

:   see {cite}`pis02` and {cite}`pis21`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_detect_order_trace)=
(rec:detectordertrace)=
## Order trace detection
 Name

:   {drl}`metis_detect_order_trace`

Purpose

:   Determines the order traces on the detectors

Used in recipes

:   - {rec}`metis_lm_lss_wave`

    - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_std`

    - {rec}`metis_n_lss_sci`

Input

:   `const metis_image *input`

Outputs

:   - **TBD**

    - `cpl_error_code`

General description

:   Determines the order locations on the detectors

Mathematical description

:   see {cite}`pis02` and {cite}`pis21`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_extract_object)=
## Object extraction
Name

:   {drl}`metis_extract_object`

Purpose

:   Extract object spectrum from 2D-spectrum

Used in recipes

:   - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_std`

    - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_sci`

Input

:   - `const metis_image *input`

    - `const metis_image *background`

Outputs

:   - `hdrl_spectrum1D *spectrum` (extracted spectrum)

    - `cpl_error_code`

General description

:   Routine to extract a 1D spectrum of the target from the 2D spectrum

Mathematical description

:   See optimal extraction algorithm {cite}`pis02` and {cite}`pis21`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_apply_wavecal)=
## Apply wavelength calibration
Name

:   {drl}`metis_apply_wavecal`

Purpose

:   applies {item}`LM_LSS_WAVE_GUESS`

Used in recipes

:   - {rec}`metis_lm_lss_std`

    - {rec}`metis_n_lss_sci`

Inputs

:   `hdrl_spectrum1D *input`

Outputs

:   - `hdrl_spectrum1D *output` (wavelength calibrated spectrum)

    - `cpl_error_code`

General description

:   Applies the first guess wavelength calibration to LM LSS data

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_apply_fluxcal)=
## Apply flux calibration
Name

:   {drl}`metis_apply_fluxcal`

Purpose

:   applies {item}`MASTER_LM_RESPONSE` or {item}`MASTER_N_RESPONSE` to science frames

Used in recipes

:   - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_sci`

Inputs

:   `hdrl_spectrum1D *input`

Outputs

:   - `hdrl_spectrum1D *output` (flux calibrated spectrum)

    - `cpl_error_code`

General description

:   Applies the absolute flux calibration to science frames

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_apply_tellcorr)=
## Apply telluric correction
Name

:   {drl}`metis_apply_tellcorr`

Purpose

:   applies {item}`LM_SYNTH_TRANS` and {item}`N_SYNTH_TRANS` to corresponding standard star spectrum ({item}`LM_LSS_STD_1D` and {item}`N_LSS_STD_1D`)

Used in recipes

:   - {rec}`metis_n_lss_sci`

    - {rec}`metis_n_lss_sci`

Inputs

:   `const hdrl_spectrum1D *input`

Outputs

:   - `hdrl_spectrum1D *output` (telluric corrected spectrum)

    - `cpl_error_code`

General description

:   Applies a simple transmission to {ac}`STD` spectra better determine the response curve

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.
