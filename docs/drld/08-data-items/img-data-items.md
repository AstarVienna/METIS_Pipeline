(ssec:img_drl_data_structures)=
# IMG mode data items
(sssec:imgrawdatastructs)=
## Raw data item structures
```{item} LM_IMAGE_SCI_RAW

```

```{item} LM_IMAGE_STD_RAW

```

```{item} N_IMAGE_SCI_RAW

```

```{item} N_IMAGE_STD_RAW

```

```{item} LM_CHOPHOME_RAW

```

```{item} DETLIN_det_RAW

```

```{item} DETLIN_2RG_RAW

```

```{item} DETLIN_GEO_RAW

```

```{item} DETLIN_IFU_RAW

```

```{item} DARK_det_RAW

```

```{item} DARK_2RG_RAW

```

```{item} DARK_GEO_RAW

```

```{item} DARK_IFU_RAW

```

```{item} det_WCU_OFF_RAW

```

```{item} LM_WCU_OFF_RAW

```

```{item} N_WCU_OFF_RAW

```

```{item} IFU_WCU_OFF_RAW

```

```{item} LM_FLAT_LAMP_RAW

```

```{item} LM_FLAT_TWILIGHT_RAW

```

```{item} N_FLAT_LAMP_RAW

```

```{item} N_FLAT_TWILIGHT_RAW

```

```{item} LM_DISTORTION_RAW

```

```{item} N_DISTORTION_RAW

```

```{item} LM_PUPIL_RAW

```

```{item} N_PUPIL_RAW

```

```{item} LM_IMAGE_SKY_RAW

```

````{planned-item} N_IMAGE_SKY_RAW
:reason: no such data item in pymetis

Name

:   {item}`N_IMAGE_SKY_RAW`

Description

:   Blank sky exposure, optional.

{fits}`DPR.CATG`

:   `CALIB`

{fits}`DPR.TECH`

:   `IMAGE,N`

{fits}`DPR.TYPE`

:   `SKY`

OCA keywords

:   {fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.FILTER`

{fits}`DO.CATG`

:   `N_IMAGE_SKY_RAW`

Template

:   - {tpl}`METIS_img_n_obs_AutoChopNod`

    - {tpl}`METIS_img_n_obs_GenericChopNod`

    - {tpl}`METIS_img_n_cvc_obs_AutoChop`

    - {tpl}`METIS_img_n_cal_psf`

    - {tpl}`METIS_img_lmn_obs_AutoChopNod`

    - {tpl}`METIS_img_lmn_obs_GenericChopNod`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.FILTER`)`

2.  `hdrl_image * image: Single image`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

(sssec:imgprocdatastructs)=
## Master calibration / intermediate product data item structures
```{item} MASTER_IMG_FLAT_LAMP_LM

```

```{item} MASTER_IMG_FLAT_TWILIGHT_LM

```

```{item} MASTER_IMG_FLAT_LAMP_N

```

```{item} MASTER_IMG_FLAT_TWILIGHT_N

```

```{item} LM_STD_BASIC_REDUCED

```

```{item} LM_SKY_BASIC_REDUCED

```

```{item} LM_SCI_BKG

```

```{item} N_SCI_BKG

```

```{item} LM_STD_BKG

```

```{item} N_STD_BKG

```

```{item} LM_SCI_BKG_SUBTRACTED

```

```{item} LM_STD_BKG_SUBTRACTED

```

```{item} N_STD_BKG_SUBTRACTED

```

```{item} LM_STD_OBJECT_CAT

```

```{item} N_STD_OBJECT_CAT

```

(sssec:imgfinaldatastructs)=
## Final product data item structures
```{item} LM_SCI_BASIC_REDUCED

```

```{item} N_SCI_BKG_SUBTRACTED

```

```{item} LM_SCI_OBJECT_CAT

```

```{item} N_SCI_OBJECT_CAT

```

```{item} LM_SCI_CALIBRATED

```

```{item} LM_STD_CALIBRATED

```

```{item} N_SCI_CALIBRATED

```

```{item} N_STD_CALIBRATED

```

```{item} LM_SCI_COADD

```

```{item} N_SCI_RESTORED

```

```{item} LM_STD_COMBINED

```

```{item} N_STD_COMBINED

```

```{item} det_DIST_REDUCED

```

```{item} LM_DIST_REDUCED

```

```{item} N_DIST_REDUCED

```

```{item} LM_PUPIL_REDUCED

```

```{item} N_PUPIL_REDUCED

```

```{item} LM_CHOPHOME_COMBINED

```

```{item} LM_CHOPHOME_BACKGROUND

```
