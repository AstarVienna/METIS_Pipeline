(ssec:caldb_items_structures)=
# Static and external calibration database data items
Static calibrations are data which are updated very rarely only and stay unchanged the most of the time or arise from external sources. The first data are created by specific calibration recipes invoked only once in a while (e.g. the detector linearity and gain determination section {ref}`sssec:metis_det_lingain`). External data either created individually for each frame by {ac}`ESO` as in case of the {item}`PERSISTENCE_MAP`, or taken from external databases (e.g. {ac}`HITRAN` in case of the {item}`ATM_LINE_CAT`).

(sssec:generalcaldbdatastructs)=
## General calibration database item structures
This section describes items of the static calibration database, which are used in all/more than one, the {ac}`IMG` and the {ac}`LSS` pipelines. This concerns mainly the detector calibration files.

```{item} GAIN_MAP_det

```

(dataitem:gainmap)=
(dataitem:gain_map_2rg)=
(dataitem:gain_map_geo)=
(dataitem:gain_map_ifu)=

```{item} BADPIX_MAP_det

```

(dataitem:badpixmap)=

```{item} BADPIX_MAP_2RG

```

```{item} BADPIX_MAP_GEO

```

```{item} BADPIX_MAP_IFU

```

```{item} LINEARITY_det

```

(dataitem:linearity)=
(dataitem:linearity_lm)=
(dataitem:linearity_ifu)=
(dataitem:linearity_n)=
(dataitem:linearity_2rg)=
(dataitem:linearity_geo)=

```{item} MASTER_DARK_det

```

(dataitem:masterdark)=

```{item} MASTER_FLAT_2RG

```

```{item} MASTER_FLAT_GEO

```

```{item} MASTER_DARK_2RG

```

```{item} MASTER_DARK_GEO

```

(sssec:lmscaldbdatastructs)=
## IFU calibration database item structures
```{item} RSRF_IFU

```

```{item} IFU_RSRF_BACKGROUND

```

(sssec:imgcaldbdatastructs)=
## IMG calibration database item structures
```{item} det_DISTORTION_TABLE

```

```{item} LM_DISTORTION_TABLE

```

```{item} N_DISTORTION_TABLE

```

```{item} det_DISTORTION_MAP

```

```{item} LM_DISTORTION_MAP

```

```{item} N_DISTORTION_MAP

```

```{item} FLUXSTD_CATALOG

```

```{item} PINHOLE_TABLE

```

```{item} FLUXCAL_TAB

```

(sssec:lsscaldbdatastructs)=
## LSS calibration database item structures
**External calibration data**

```{item} PERSISTENCE_MAP

```

```{item} ATM_LINE_CAT

```

```{item} AO_PSF_MODEL

```

```{item} ATM_PROFILE

```

```{item} LASER_TAB

```

```{item} REF_STD_CAT

```

```{item} LM_ADC_SLITLOSS

```

```{item} N_ADC_SLITLOSS

```

```{item} LSF_KERNEL

```

```{item} N_LSS_DIST_SOL

```

```{item} N_LSS_WAVE_GUESS

```

```{item} LM_SYNTH_TRANS

```

```{item} N_SYNTH_TRANS

```

(sssec:adicaldbdatastructs)=
## ADI calibration database item structures
```{item} LM_ON_AXIS_PSF_TEMPLATE

```

```{item} N_ON_AXIS_PSF_TEMPLATE

```

````{planned-item} IFU_ON_AXIS_PSF_TEMPLATE
:reason: no such data item in pymetis

Name

:   {item}`IFU_ON_AXIS_PSF_TEMPLATE`

Description

:   PSF template for centroiding in coronagraphic images

{fits}`PRO.CATG`

:   `IFU_ON_AXIS_PSF_TEMPLATE`

OCA keywords

:   {fits}`PRO.CATG`

{fits}`DO.CATG`

:   `IFU_ON_AXIS_PSF_TEMPLATE`

Source

:   obtained from simulated images or high SNR observations

Input for

:   {rec}`metis_ifu_adi_cgrph`

Processing {ac}`FITS` Keywords

:   provided at {ac}`PAE`

Purpose

:   centroiding of ADI images

**Corresponding {ac}`CPL` structure:**

1.  `metis_image *template`

````
