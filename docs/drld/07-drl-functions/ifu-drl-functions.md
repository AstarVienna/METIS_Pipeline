(sec:drl_functions_ifu)=
# IFU observing mode
(drl:metis_ifu_wavecal)=
## IFU wavelength calibration
Name

:   {drl}`metis_ifu_wavecal`

Purpose

:   Find the pixel-to-wavelength conversion for IFU exposures

Used in recipes

:   {rec}`metis_ifu_reduce`

Input

:   `const metis_image *wavecal`

Outputs

:   - `metis_image *input` ({item}`IFU_WAVECAL`)

    - `cpl_error_code`

Mathematical description

:   See section {ref}`sssec:ifu_wavecal`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_ifu_grid_output)=
## IFU output grid determination
Name

:   {drl}`metis_ifu_grid_output`

Purpose

:   Determine the exact positions of exposures before co-adding

Used in recipes

:   {rec}`metis_ifu_postprocess`

Input

:   `const metis_imagelist *input`

Other inputs

:   precise position and orientation of individual exposures

Outputs

:   - `metis_image *grid`

    - `cpl_error_code`

General description

:   Determine the position of the output grids for dithering of multiple exposures

Mathematical description

:   See section {ref}`sssec:ifu_sci_postprocess`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_ifu_resampling)=
## IFU multi-exposure resampling
Name

:   {drl}`metis_ifu_resampling`

Purpose

:   Obtain maximal useful resolution from a set of subpixel-shifted exposures

Used in recipes

:   {rec}`metis_ifu_postprocess`

Input

:   `const metis_imagelist *input`

Other inputs

:   `cpl_table *input` (precise position and orientation of individual exposures)

Outputs

:   - `metis_image *output` ({item}`IFU_SCI_COMBINED`)

    - `cpl_error_code`

General description

:   Resample the IFU exposures with rectangular pixels onto a square grid

Mathematical description

:   See section {ref}`sssec:ifu_sci_postprocess`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.

(drl:metis_ifu_coadd)=
## IFU multi-exposure co-add
Name

:   {drl}`metis_ifu_coadd`

Purpose

:   Co-add and dither individual subpixel-shifted exposures

Used in recipes

:   {rec}`metis_ifu_postprocess`

Input

:   `const metis_imagelist *input`

Outputs

:   - `metis_image *output` ({item}`IFU_SCI_COADD`)

    - `cpl_error_code`

General description

:   Co-add the properly aligned IFU exposures

Mathematical description

:   See section {ref}`sssec:ifu_sci_postprocess`

Quality assessment

:   Through QC parameters

Error conditions

:   See {cite}`DRLVT`.

Unit tests

:   See {cite}`DRLVT`.
