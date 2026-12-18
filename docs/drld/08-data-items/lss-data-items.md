(ssec:lss_drl_items_structures)=
# LSS mode data items
(sssec:lssrawdatastructs)=
## Raw data item structures
````{planned-item} LM_SLITLOSSES_RAW
:reason: no such data item in pymetis

Name

:   {item}`LM_SLITLOSSES_RAW`

Description

:   Raw exposure for determining the {ac}`ADC` slitlosses.

{fits}`DPR.CATG`

:   `CALIB`

{fits}`DPR.TECH`

:   `LSS,LM`

{fits}`DPR.TYPE`

:   `SLITLOSS`

OCA keywords

:   {fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`DRS.SLIT`

{fits}`DO.CATG`

:   `LM_SLITLOSSES_RAW`

Template

:   {tpl}`METIS_spec_lm_cal_SlitAdc`

Input for recipes

:   {rec}`metis_lm_adc_slitloss`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.SLIT`)`

2.  `hdrl_image * image: Single image`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} N_SLITLOSSES_RAW
:reason: no such data item in pymetis

Name

:   {item}`N_SLITLOSSES_RAW`

Description

:   Raw exposure for determining the {ac}`ADC` slitlosses.

{fits}`DPR.CATG`

:   `CALIB`

{fits}`DPR.TECH`

:   `LSS,N`

{fits}`DPR.TYPE`

:   `SLITLOSS`

OCA keywords

:   {fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`DRS.SLIT`

{fits}`DO.CATG`

:   `N_SLITLOSSES_RAW`

Template

:   {tpl}`METIS_spec_n_cal_slit`

Input for recipes

:   {rec}`metis_n_adc_slitloss`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`DRS.SLIT`)`

2.  `hdrl_image * image: Single image`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

```{item} LM_LSS_RSRF_RAW

```

```{item} LM_LSS_RSRF_PINH_RAW

```

```{item} LM_LSS_WAVE_RAW

```

```{item} LM_LSS_STD_RAW

```

```{item} LM_LSS_SCI_RAW

```

```{item} N_LSS_RSRF_RAW

```

```{item} N_LSS_WAVE_RAW

```

```{item} N_LSS_RSRF_PINH_RAW

```

```{item} N_LSS_STD_RAW

```

```{item} N_LSS_SCI_RAW

```

````{planned-item} LM_LSS_SKY_RAW
:reason: no such data item in pymetis

Name

:   {item}`LM_LSS_SKY_RAW`

Description

:   Blank sky exposure, optional.

{fits}`DPR.CATG`

:   `CALIB`

{fits}`DPR.TECH`

:   `LSS,LM`

{fits}`DPR.TYPE`

:   `SKY`

OCA keywords

:   {fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`INS.OPTI11.NAME`, {fits}`DRS.SLIT`

{fits}`DO.CATG`

:   `LM_LSS_SKY_RAW`

Templates

:   - {tpl}`METIS_spec_lm_obs_AutoNodOnSlit`

    - {tpl}`METIS_spec_lmn_obs_AutoChopNodOnSlit`

    - {tpl}`METIS_spec_lm_obs_GenericOffset`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI3.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI10.NAME`, {fits}`INS.OPTI11.NAME`, {fits}`DRS.SLIT`)`

2.  `hdrl_image * image: Single image`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

````{planned-item} N_LSS_SKY_RAW
:reason: no such data item in pymetis

Name

:   {item}`N_LSS_SKY_RAW`

Description

:   Blank sky exposure, optional.

{fits}`DPR.CATG`

:   `CALIB`

{fits}`DPR.TECH`

:   `LSS,N`

{fits}`DPR.TYPE`

:   `SKY`

OCA keywords

:   {fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI11.NAME`, {fits}`INS.OPTI12.NAME`, {fits}`INS.OPTI13.NAME` , {fits}`INS.OPTI14.NAME`, {fits}`DRS.SLIT`

{fits}`DO.CATG`

:   `N_LSS_SKY_RAW`

Templates

:   - {tpl}`METIS_spec_lm_obs_AutoNodOnSlit`

    - {tpl}`METIS_spec_lmn_obs_AutoChopNodOnSlit`

    - {tpl}`METIS_spec_lm_obs_GenericOffset`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

**Corresponding {ac}`CPL` structure:**

1.  `cpl_propertylist * keywords: Primary keywords ({fits}`DPR.CATG`, {fits}`DPR.TECH`, {fits}`DPR.TYPE`, {fits}`INS.OPTI11.NAME`, {fits}`INS.OPTI12.NAME`, {fits}`INS.OPTI13.NAME` , {fits}`INS.OPTI14.NAME`, {fits}`DRS.SLIT`)`

2.  `hdrl_image * image: Single image`

3.  `cpl_propertylist * plistarray[]: Extension keywords`

````

(sssec:lssprocdatastructs)=
## Master calibration / intermediate data item structures
```{item} MASTER_LM_LSS_RSRF

```

```{item} MEDIAN_LM_LSS_RSRF

```

```{item} MEAN_LM_LSS_RSRF

```

```{item} MASTER_N_LSS_RSRF

```

```{item} MEDIAN_N_LSS_RSRF

```

```{item} MEAN_N_LSS_RSRF

```

```{item} LM_LSS_TRACE

```

```{item} N_LSS_TRACE

```

```{item} LM_LSS_CURVE

```

```{item} N_LSS_CURVE

```

```{item} LM_LSS_DIST_SOL

```

```{item} LM_LSS_WAVE_GUESS

```

```{item} LM_LSS_STD_OBJ_MAP

```

```{item} LM_LSS_STD_SKY_MAP

```

```{item} LM_LSS_STD_1D

```

```{item} N_LSS_STD_OBJ_MAP

```

```{item} N_LSS_STD_SKY_MAP

```

```{item} N_LSS_STD_1D

```

```{item} LM_LSS_SCI_OBJ_MAP

```

```{item} LM_LSS_SCI_SKY_MAP

```

```{item} LM_LSS_SCI_2D

```

```{item} LM_LSS_SCI_1D

```

```{item} N_LSS_SCI_OBJ_MAP

```

```{item} N_LSS_SCI_SKY_MAP

```

```{item} N_LSS_SCI_2D

```

```{item} N_LSS_SCI_1D

```

```{item} STD_TRANSMISSION

```

```{item} MASTER_LM_RESPONSE

```

```{item} MASTER_N_RESPONSE

```

```{item} MF_BEST_FIT_TAB

```

```{item} LM_LSS_SYNTH_TRANS

```

```{item} N_LSS_SYNTH_TRANS

```

```{item} N_LSS_STD_WAVE

```

(sssec:lssfinaldatastructs)=
## Final data item structures
The pipeline aims for final data products following the data format described in the {ac}`SDP`-document ({cite}`ESO-products_standard`). We therefore give here only those final files, which are intended to be supplementary final data products.

```{item} LM_LSS_SCI_FLUX_2D

```

```{item} N_LSS_SCI_FLUX_2D

```

```{item} LM_LSS_SCI_FLUX_1D

```

```{item} N_LSS_SCI_FLUX_1D

```

```{item} LM_LSS_STD_WAVE

```

```{item} LM_LSS_SCI_FLUX_TELLCORR_1D

```

```{item} N_LSS_SCI_FLUX_TELLCORR_1D

```

## Data items defined by the pipeline

Data items pymetis defines that the DRLD has no card for.

```{item} LM_ADC_SLITLOSS_RAW

```

```{item} N_ADC_SLITLOSS_RAW

```
