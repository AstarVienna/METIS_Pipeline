(sec:drl_functions_det)=
# Detector Functions
(drl:det_dark)=
(drl:metis_determine_dark)=
## Determine Dark Frames

Name

:   {drl}`metis_determine_dark`

Purpose

:   Determine the dark current of the detectors and create dark images

Used in recipes

:   - {rec}`metis_det_dark`

    - {rec}`metis_det_lingain`

Input

:   `const hdrl_imagelist *darks`

Other inputs

:   - combination method (`median`, `mean`, `sigclip`,…)

    - parameters for combination method

QC outputs

:   - QC DARK MEAN

    - QC DARK MEDIAN

    - QC DARK RMS

Outputs

:   - `metis_image *dark` ({item}`MASTER_DARK_det`)

    - `cpl_error_code`

General description

:   Determination of dark frames for subtraction of dark current

Mathematical description

:   Median or mean of input images, with sigma clipping

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:update_dark_mask)=
(drl:metis_update_dark_mask)=
## Flag Deviant Pixels in Dark Frame

Name

:   {drl}`metis_update_dark_mask`

Purpose

:   Flag deviant (hot, cold, bad) pixels in the master dark and update the image mask

Used in recipes

:   {rec}`metis_det_dark`

Input

:   `metis_image *input`

Other inputs

:   Threshold(s) for deviant pixel detection

QC outputs

:   - QC DARK NHOTPIX

    - QC DARK NCOLDPIX

    - QC DARK NBADPIX

Outputs

:   - `metis_image *input` (Updated dark frame mask)

    - `cpl_error_code`

General description

:   Flag deviant (hot/cold/bad) pixels in master dark

Mathematical description

:   flag pixels outside the provided thresholds

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_img_nonlinear_correction)=
## Non-linearity Correction
Name

:   {drl}`metis_img_nonlinear_correction`

Purpose

:   Correction for detector non-linearity

Used in recipes

:   {rec}`metis_lm_img_basic_reduce`

Input

:   `metis_imagelist *input`

Outputs

:   - `metis_imagelist *output` (Images corrected for non-linearity)

    - `cpl_error_code`

General description

:   Correction of detector non-linearity

Mathematical description

:   See Section {ref}`rec:metis_det_lingain`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_img_crosstalk_correction)=
## Crosstalk correction
Name

:   {drl}`metis_img_crosstalk_correction`

Purpose

:   Correction for detector crosstalk

Used in recipes

:   {rec}`metis_lm_img_basic_reduce`

Input

:   `metis_imagelist *input`

Outputs

:   - `metis_imagelist *output` (Images corrected for cross-talk)

    - `cpl_error_code`

General description

:   Correction of detector crosstalk

Mathematical description

:   See Section {ref}`rec:metis_lm_img_basic_reduce`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_apply_persistence_correction)=
## Apply Persistence Correction
Name

:   {drl}`metis_apply_persistence_correction`

Purpose

:   Apply the persistence correction to raw images

Used in recipes

:   {rec}`metis_lm_img_flat`

Input

:   `metis_imagelist *input`

Other inputs

:   {item}`PERSISTENCE_MAP`

QC outputs

:   {qc}`QC PERSIST COUNT`

Outputs

:   - `metis_imagelist *output` (Images corrected for persistence)

    - `cpl_error_code`

General description

:   Persistence correction of raw images

Mathematical description

:   see Section {ref}`sec_persistence_correction`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.
