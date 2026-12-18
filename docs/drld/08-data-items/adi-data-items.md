(ssec:adi_drl_items_structures)=
# ADI data items
(sssec:adirawdatastructs)=
## Raw data item structures
```{item} LM_OFF_AXIS_PSF_RAW

```

```{item} N_OFF_AXIS_PSF_RAW

```

````{planned-item} IFU_OFF_AXIS_PSF_RAW
:reason: no such data item in pymetis

Name

:   {item}`IFU_OFF_AXIS_PSF_RAW`

Description

:   Raw off axis PSF image

{fits}`DPR.CATG`

:   `CALIB`

{fits}`DPR.TECH`

:   `IFU`

{fits}`DPR.TYPE`

:   `PSF,OFFAXIS`

OCA keywords

:   {fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`DRS.IFU`, {fits}`DRS.MASK`

{fits}`DO.CATG`

:   `IFU_OFF_AXIS_PSF_RAW`

Templates

:   - {tpl}`METIS_ifu_vc_obs_FixedSkyOffset`

    - {tpl}`METIS_ifu_ext_vc_obs_FixedSkyOffset`

Input for recipe

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.IFU`, {fits}`DRS.MASK`)`

2.  `hdrl_image * images[]: Four Images`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

(sssec:adiprocdatastructs)=
## Master calibration / intermediate data item structures
```{item} LM_cgrph_SCI_THROUGHPUT

```

```{item} det_cgrph_SCI_THROUGHPUT

```

(dataitem:n_cgrph_sci_throughput)=

````{planned-item} IFU_cgrph_SCI_THROUGHPUT
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_THROUGHPUT`

Description

:   ADI throughput curve

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_THROUGHPUT`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_THROUGHPUT`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Input for

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.MASK`, {fits}`DRS.IFU`)`

2.  `hdrl_image * image: IFU Datacube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

```{item} IFU_DISTORTION_TABLE

```

(sssec:adifinaldatastructs)=
## Final data item structures
```{item} LM_APP_SCI_CALIBRATED

```

```{item} LM_APP_SCI_CENTRED

```

```{item} LM_APP_SCI_SPECKLE

```

```{item} LM_APP_SCI_DEROTATED_PSFSUB

```

```{item} LM_APP_SCI_DEROTATED

```

```{item} LM_cgrph_SCI_HIFILT

```

```{item} det_cgrph_SCI_HIFILT

```

(dataitem:n_cgrph_sci_hifilt)=

````{planned-item} IFU_cgrph_SCI_HIFILT
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_HIFILT`

Description

:   Low-pass component subtracted in the optional high pass filter step for coronagraphic data reduction

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_HIFILT`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_HIFILT`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.MASK`)`

2.  `hdrl_image * image: Image Cube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

```{item} LM_APP_SCI_COVERAGE

```

```{item} LM_APP_SCI_SNR

```

```{item} LM_APP_SCI_CONTRAST_RADPROF

```

```{item} LM_APP_SCI_CONTRAST_ADI

```

```{item} LM_APP_SCI_THROUGHPUT

```

```{item} LM_APP_CENTROID_TAB

```

```{item} det_cgrph_SCI_CALIBRATED

```

(dataitem:lm_cgrph_sci_calibrated)=
(dataitem:n_cgrph_sci_calibrated)=

```{item} det_cgrph_SCI_CENTRED

```

(dataitem:lm_cgrph_sci_centred)=
(dataitem:n_cgrph_sci_centred)=

```{item} det_cgrph_SCI_SPECKLE

```

(dataitem:lm_cgrph_sci_speckle)=
(dataitem:n_cgrph_sci_speckle)=

```{item} det_cgrph_SCI_DEROTATED_PSFSUB

```

(dataitem:lm_cgrph_sci_derotated_psfsub)=
(dataitem:n_cgrph_sci_derotated_psfsub)=

```{item} det_cgrph_SCI_DEROTATED

```

(dataitem:lm_cgrph_sci_derotated)=
(dataitem:n_cgrph_sci_derotated)=

```{item} det_cgrph_SCI_COVERAGE

```

(dataitem:lm_cgrph_sci_coverage)=
(dataitem:n_cgrph_sci_coverage)=

```{item} det_cgrph_SCI_SNR

```

(dataitem:lm_cgrph_sci_snr)=
(dataitem:n_cgrph_sci_snr)=

```{item} det_cgrph_SCI_CONTRAST_RADPROF

```

(dataitem:lm_cgrph_sci_contrast_radprof)=
(dataitem:n_cgrph_sci_contrast_radprof)=
(dataitem:lm_cgrph_sci_contrast_raw)=
(dataitem:n_cgrph_sci_contrast_raw)=

```{item} det_cgrph_SCI_CONTRAST_ADI

```

(dataitem:lm_cgrph_sci_contrast_adi)=
(dataitem:n_cgrph_sci_contrast_adi)=

```{item} det_cgrph_CENTROID_TAB

```

(dataitem:n_cgrph_centroid_tab)=
(dataitem:lm_cgrph_centroid_tab)=

````{planned-item} IFU_cgrph_SCI_CALIBRATED
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_CALIBRATED`

Description

:   Coronagraphic image after distortion correction

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_CALIBRATED`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_CALIBRATED`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.MASK`, {fits}`DRS.IFU`)`

2.  `hdrl_image * image: IFU Datacube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_CENTRED
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_CENTRED`

Description

:   Coronagraphic image after centering on the PSF and subpixel realignment

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_CENTRED`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_CENTRED`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.MASK`, {fits}`DRS.IFU`)`

2.  `hdrl_image * image: IFU Datacube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_SPECKLE
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_SPECKLE`

Description

:   PSF Speckle image from coronagraphic data

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_SPECKLE`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_SPECKLE`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.MASK`, {fits}`DRS.IFU`)`

2.  `hdrl_image * image: IFU Datacube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_DEROTATED_PSFSUB
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_DEROTATED_PSFSUB`

Description

:   Coronagraphic image after PSF subtraction, derotation and coaddition

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_DEROTATED_PSFSUB`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_DEROTATED_PSFSUB`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.IFU`, {fits}`DRS.MASK`)`

2.  `hdrl_image * image: 4D IFU Cube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_DEROTATED
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_DEROTATED`

Description

:   Coronagraphic image after derotation and coaddition

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_DEROTATED`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_DEROTATED`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.IFU`)`

2.  `hdrl_image * image: IFU Datacube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_COVERAGE
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_COVERAGE`

Description

:   Map of effective number of frames contributing to the final coronagraphic image

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_COVERAGE`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_COVERAGE`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.IFU`, {fits}`DRS.MASK`)`

2.  `hdrl_image * image: IFU Datacube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_SNR
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_SNR`

Description

:   ADI SNR Map

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_SNR`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_SNR`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.IFU`, {fits}`DRS.MASK`)`

2.  `hdrl_image * image: IFU Datacube`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_CONTRAST_RADPROF
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_CONTRAST_RADPROF`

Description

:   Raw contrast curve for ADI observations; a radial light intensity profile normalized to the brightness of the star if it were not obscured by the coronagraph.

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_CONTRAST_RADPROF`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_CONTRAST_RADPROF`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.IFU`, {fits}`DRS.MASK`)`

2.  `hdrl_image * image: 2D Image`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_SCI_CONTRAST_ADI
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_SCI_CONTRAST_ADI`

Description

:   Post-ADI contrast curve for ADI observations

{fits}`PRO.CATG`

:   `IFU_cgrph_SCI_CONTRAST_ADI`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_SCI_CONTRAST_ADI`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.IFU`, {fits}`DRS.MASK`)`

2.  `hdrl_image * image: 2D Image`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} IFU_cgrph_CENTROID_TAB
:reason: no such data item in pymetis

Name

:   {item}`IFU_cgrph_CENTROID_TAB`

Description

:   Table of central source centroids for an IFU cube

{fits}`PRO.CATG`

:   `IFU_cgrph_CENTROID_TAB`

OCA keywords

:   {fits}`PRO.CATG`, {fits}`DRS.MASK`, {fits}`DRS.IFU`

{fits}`DO.CATG`

:   `IFU_cgrph_CENTROID_TAB`

Created by

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.MASK`, {fits}`DRS.IFU`)`

2.  `cpl_table * table: table of centroid positions`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

```{item} det_cgrph_PSF_MEDIAN

```

(dataitem:lm_cgrph_psf_median)=
(dataitem:n_cgrph_psf_median)=

```{item} LM_APP_PSF_MEDIAN

```
