(sec:qc_parameters)=
# QC Parameters
The following placeholders are used in the QC parameter names:

- `det` is a placeholder for either `LM`, `N`, or `IFU`

- `cgrph` is a placeholder for one of the coronographs

## Calibration

````{planned-qc} QC PERSIST COUNT
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC PERSIST COUNT`

Class

:   header

Context

:   QC

Type

:   int

Value

:   %i

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {drl}`metis_apply_persistence_correction`

Description

:   Number of pixels heavily affected by persistence

````

```{qc} QC DARK MEAN

```

```{qc} QC DARK MEDIAN

```

```{qc} QC DARK RMS

```

```{qc} QC DARK NBADPIX

```

```{qc} QC DARK NCOLDPIX

```

```{qc} QC DARK NHOTPIX

```

```{qc} QC DARK MEDIAN MEDIAN

```

```{qc} QC DARK MEDIAN MEAN

```

```{qc} QC DARK MEDIAN RMS

```

```{qc} QC DARK MEDIAN MIN

```

```{qc} QC DARK MEDIAN MAX

```

```{qc} QC LM MFLAT RMS

```

````{planned-qc} QC LM MFLAT MEDIAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM MFLAT MEDIAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   Median of the master flat

````

```{qc} QC LM MFLAT NBADPIX

```

````{planned-qc} QC LM MLFLAT RMS
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM MLFLAT RMS`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   RMS of the lamp master flat

````

````{planned-qc} QC LM MLFLAT MEDIAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM MLFLAT MEDIAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   Median of the lamp master flat

````

````{planned-qc} QC LM MLFLAT NBADPIX
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM MLFLAT NBADPIX`

Class

:   header

Context

:   QC

Type

:   int

Value

:   %i

Unit

:   None

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   Number of bad pixels in the lamp master flat

````

````{planned-qc} QC LM MTFLAT RMS
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM MTFLAT RMS`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   RMS of the twilight master flat

````

````{planned-qc} QC LM MTFLAT MEDIAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM MTFLAT MEDIAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   Median of the twilight master flat

````

````{planned-qc} QC LM MTFLAT NBADPIX
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM MFLAT NBADPIX`

Class

:   header

Context

:   QC

Type

:   int

Value

:   %i

Unit

:   None

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   Number of bad pixels in the twilight master flat

````

```{qc} QC LM FLAT MEAN

```

```{qc} QC LM FLAT RMS

```

(qc:lmflatrms)=

````{planned-qc} QC LM FLAT MEDIAN MEAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC LM FLAT MEDIAN MEAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   Mean value of the medians of input flat frames

````

```{qc} QC LM FLAT MEDIAN MIN

```

```{qc} QC LM FLAT MEDIAN MAX

```

```{qc} QC LM FLAT MEDIAN RMS

```

```{qc} QC N MFLAT RMS

```

````{planned-qc} QC N MFLAT MEDIAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N MFLAT MEDIAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_n_img_flat`

Description

:   Median of the master flat

````

```{qc} QC N MFLAT NBADPIX

```

````{planned-qc} QC N MLFLAT RMS
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N MLFLAT RMS`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_n_img_flat`

Description

:   RMS of the lamp master flat

````

````{planned-qc} QC N MLFLAT MEDIAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N MLFLAT MEDIAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_n_img_flat`

Description

:   Median of the lamp master flat

````

````{planned-qc} QC N MLFLAT NBADPIX
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N MLFLAT NBADPIX`

Class

:   header

Context

:   QC

Type

:   int

Value

:   %i

Unit

:   None

Default

:   None

Range

:   None

Created by

:   {rec}`metis_n_img_flat`

Description

:   Number of bad pixels in the lamp master flat

````

````{planned-qc} QC N MTFLAT RMS
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N MTFLAT RMS`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_n_img_flat`

Description

:   RMS of the twilight master flat

````

````{planned-qc} QC N MTFLAT MEDIAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N MTFLAT MEDIAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_n_img_flat`

Description

:   Median of the twilight master flat

````

````{planned-qc} QC N MTFLAT NBADPIX
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N MFLAT NBADPIX`

Class

:   header

Context

:   QC

Type

:   int

Value

:   %i

Unit

:   None

Default

:   None

Range

:   None

Created by

:   {rec}`metis_lm_img_flat`

Description

:   Number of bad pixels in the twilight master flat

````

```{qc} QC N FLAT MEAN

```

(qc:nflatmean)=
(qc:n_flat_mean)=

```{qc} QC N FLAT RMS

```

(qc:nflatrms)=

````{planned-qc} QC N FLAT MEDIAN MEAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC N FLAT MEDIAN MEAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_n_img_flat`

Description

:   Mean value of the medians of input flat frames

````

```{qc} QC N FLAT MEDIAN MIN

```

```{qc} QC N FLAT MEDIAN MAX

```

```{qc} QC N FLAT MEDIAN RMS

```

```{qc} QC CAL CHOPHOME XCEN

```

```{qc} QC CAL CHOPHOME XCEN STDEV

```

```{qc} QC CAL CHOPHOME YCEN

```

```{qc} QC CAL CHOPHOME YCEN STDEV

```

```{qc} QC CAL CHOPHOME FWHM

```

```{qc} QC CAL CHOPHOME SNR

```

```{qc} QC CAL CHOPHOME OFFX

```

```{qc} QC CAL CHOPHOME OFFY

```

## Imaging mode

```{qc} QC LIN GAIN MEAN

```

```{qc} QC LIN GAIN RMS

```

```{qc} QC LIN MIN FLUX

```

```{qc} QC LIN MAX FLUX

```

```{qc} QC GAIN LIN

```

```{qc} QC GAIN COEFF

```

```{qc} QC LM IMG STD BACKGD RMS

```

```{qc} QC LM SCI NEXP

```

```{qc} QC LM SCI POSTPROC GRIDRNG

```

```{qc} QC LM SCI POSTPROC MEDMEAN

```

```{qc} QC LM SCI POSTPROC MEDRMS

```

```{qc} QC LM SCI POSTPROC MEDMED

```

```{qc} QC LM SCI POSTPROC DELTAC

```

```{qc} QC LM STD PEAK CNTS

```

```{qc} QC LM STD APERTURE CNTS

```

```{qc} QC LM STD STREHL

```

```{qc} QC LM STD FWHM

```

```{qc} QC LM STD ELLIP

```

```{qc} QC LM STD FLUXCONV

```

```{qc} QC LM STD AIRMASS

```

```{qc} QC LM SENS

```

```{qc} QC LM AREA SENS

```

```{qc} QC N IMG STD BACKGD RMS

```

```{qc} QC N IMG PEAK CNTS

```

```{qc} QC N STD PEAK CNTS

```

```{qc} QC N STD APERTURE CNTS

```

```{qc} QC N STD STREHL

```

```{qc} QC N STD FWHM

```

```{qc} QC N STD ELLIP

```

```{qc} QC N STD FLUXCONV

```

```{qc} QC N STD AIRMASS

```

```{qc} QC N SENS

```

```{qc} QC N AREA SENS

```

```{qc} QC LM IMG MEDIAN

```

```{qc} QC LM IMG STANDARD DEVIATION

```

```{qc} QC LM IMG PEAK

```

```{qc} QC LM IMG BKG MEDIAN

```

```{qc} QC LM IMG BKG MEDIAN DEVIATION

```

```{qc} QC LIN NUM BADPIX

```

(ssec:qc_ifu)=
## IFU mode
```{qc} QC IFU RSRF NBADPIX

```

```{qc} QC IFU STD FWHM

```

```{qc} QC IFU STD ELLIP

```

```{qc} QC IFU WAVECAL NLINES

```

```{qc} QC IFU WAVECAL RMS

```

```{qc} QC IFU WAVECAL PEAK CNTS

```

```{qc} QC IFU WAVECAL LINE WIDTH

```

```{qc} QC IFU DISTORT RMS

```

```{qc} QC IFU DISTORT FWHM

```

```{qc} QC IFU DISTORT NSPOTS

```

```{qc} QC IFU REDUCE NBADPIX

```

```{qc} QC IFU REDUCE MEANBKG

```

```{qc} QC IFU REDUCE MEANSTRY

```

```{qc} QC IFU TELLURIC CHI2

```

```{qc} QC IFU TELLURIC NPTHRESH

```

```{qc} QC IFU TELLURIC CONV

```

```{qc} QC IFU CALIB MINFLUX

```

```{qc} QC IFU CALIB MAXFLUX

```

```{qc} QC IFU POSTPROC GRIDRNG

```

```{qc} QC IFU POSTPROC MEDMEAN

```

```{qc} QC IFU POSTPROC MEDRMS

```

```{qc} QC IFU POSTPROC MEDMED

```

```{qc} QC IFU POSTPROC DELTAC

```

## Long-slit spectroscopy mode

```{qc} QC LM LSS RSRF MEAN LEVEL

```

```{qc} QC LM LSS RSRF MEDIAN LEVEL

```

```{qc} QC LM LSS RSRF INTORDR LEVEL

```

```{qc} QC LM LSS RSRF NORM STDEV

```

```{qc} QC LM LSS RSRF NORM SNR

```

```{qc} QC LM LSS TRACE LPOLYDEG

```

```{qc} QC LM LSS TRACE LCOEFForder

```

(qc:qc_lm_lss_trace_lcoeff<i>)=

```{qc} QC LM LSS TRACE RPOLYDEG

```

```{qc} QC LM LSS TRACE RCOEFForder

```

(qc:qc_lm_lss_trace_rcoeff<i>)=

```{qc} QC LM LSS TRACE INTORDR LEVEL

```

```{qc} QC LM LSS WAVE POLYDEG

```

```{qc} QC LM LSS WAVE COEFFi

```

(qc:qc_lm_lss_wave_coeff<i>)=

```{qc} QC LM LSS WAVE NLINES

```

```{qc} QC LM LSS WAVE LINEFWHMAVG

```

```{qc} QC LM LSS WAVE INTORDR LEVEL

```

```{qc} QC LM LSS STD BACKGD MEAN

```

```{qc} QC LM LSS STD BACKGD MEDIAN

```

```{qc} QC LM LSS STD BACKGD STDEV

```

```{qc} QC LM LSS STD SNR

```

```{qc} QC LM LSS STD NOISELEV

```

```{qc} QC LM LSS STD FWHM

```

```{qc} QC LM LSS STD INTORDR LEVEL

```

```{qc} QC LM LSS STD AVGLEVEL

```

```{qc} QC LM LSS STD WAVECAL DEVMEAN

```

```{qc} QC LM LSS STD WAVECAL FWHM

```

```{qc} QC LM LSS STD WAVECAL NIDENT

```

```{qc} QC LM LSS STD WAVECAL NMATCH

```

```{qc} QC LM LSS STD WAVECAL POLYDEG

```

```{qc} QC LM LSS STD WAVECAL POLYCOEFFn

```

(qc:qc_lm_lss_std_wavecal_polycoeff<n>)=

```{qc} QC LM LSS SCI SNR

```

```{qc} QC LM LSS SCI NOISELEV

```

```{qc} QC LM LSS SCI FLUX SNR

```

```{qc} QC LM LSS SCI FLUX NOISELEV

```

```{qc} QC LM LSS SCI INTORDR LEVEL

```

```{qc} QC LM LSS SCI WAVECAL DEVMEAN

```

```{qc} QC LM LSS SCI WAVECAL FWHM

```

```{qc} QC LM LSS SCI WAVECAL NIDENT

```

```{qc} QC LM LSS SCI WAVECAL NMATCH

```

```{qc} QC LM LSS SCI WAVECAL POLYDEG

```

```{qc} QC LM LSS SCI WAVECAL POLYCOEFFn

```

(qc:qc_lm_lss_sci_wavecal_polycoeff<n>)=

```{qc} QC N LSS RSRF MEAN LEVEL

```

```{qc} QC N LSS RSRF MEDIAN LEVEL

```

```{qc} QC N LSS RSRF INTORDR LEVEL

```

```{qc} QC N LSS RSRF NORM STDEV

```

```{qc} QC N LSS RSRF NORM SNR

```

```{qc} QC N LSS TRACE LPOLYDEG

```

```{qc} QC N LSS TRACE LCOEFForder

```

(qc:qc_n_lss_trace_lcoeff<i>)=

```{qc} QC N LSS TRACE RPOLYDEG

```

```{qc} QC N LSS TRACE RCOEFForder

```

(qc:qc_n_lss_trace_rcoeff<i>)=

```{qc} QC N LSS TRACE INTORDR LEVEL

```

```{qc} QC N LSS STD BACKGD MEAN

```

```{qc} QC N LSS STD BACKGD MEDIAN

```

```{qc} QC N LSS STD BACKGD STDEV

```

```{qc} QC N LSS STD SNR

```

```{qc} QC N LSS STD NOISELEV

```

```{qc} QC N LSS STD FWHM

```

```{qc} QC N LSS STD INTORDR LEVEL

```

```{qc} QC N LSS STD AVGLEVEL

```

```{qc} QC N LSS STD WAVECAL DEVMEAN

```

```{qc} QC N LSS STD WAVECAL FWHM

```

```{qc} QC N LSS STD WAVECAL NIDENT

```

```{qc} QC N LSS STD WAVECAL NMATCH

```

```{qc} QC N LSS STD WAVECAL POLYDEG

```

```{qc} QC N LSS STD WAVECAL POLYCOEFFn

```

(qc:qc_n_lss_std_wavecal_polycoeff<n>)=

```{qc} QC N LSS SCI SNR

```

```{qc} QC N LSS SCI NOISELEV

```

```{qc} QC N LSS SCI FLUX SNR

```

```{qc} QC N LSS SCI FLUX NOISELEV

```

```{qc} QC N LSS SCI INTORDR LEVEL

```

```{qc} QC N LSS SCI WAVECAL DEVMEAN

```

```{qc} QC N LSS SCI WAVECAL FWHM

```

```{qc} QC N LSS SCI WAVECAL NIDENT

```

```{qc} QC N LSS SCI WAVECAL NMATCH

```

```{qc} QC N LSS SCI WAVECAL POLYDEG

```

```{qc} QC N LSS SCI WAVECAL POLYCOEFFn

```

(qc:qc_n_lss_sci_wavecal_polycoeff<n>)=

```{qc} QC LM DISTORT RMS

```

```{qc} QC N DISTORT RMS

```

```{qc} QC LM DISTORT NSOURCE

```

```{qc} QC N DISTORT NSOURCE

```

### QC parameters defined by the pipeline

QC parameters pymetis defines that the DRLD has no card for.

```{qc} QC IFU DISTORT NTRACES

```

```{qc} QC LM LSS STD PSFLOSS

```

```{qc} QC N LSS STD PSFLOSS

```

## HCI

```{qc} QC det cgrph SCI FWHM nn

```

(qc:qc_lm_cgrph_sci_fwhm_nn)=
(qc:qc_n_cgrph_sci_fwhm_nn)=

```{qc} QC det cgrph SCI NEXP

```

```{qc} QC det cgrph SCI SNR MEAN

```

```{qc} QC det cgrph SCI SNR PEAK

```

```{qc} QC det cgrph SCI CONTRAST RAW LAMD

```

(qc:qc_lm_cgrph_sci_contrast_raw_lamd)=
(qc:qc_n_cgrph_sci_contrast_raw_lamd)=

```{qc} QC det cgrph SCI CONTRAST ADI LAMD

```

(qc:qc_lm_cgrph_sci_contrast_adi_lamd)=
(qc:qc_n_cgrph_sci_contrast_adi_lamd)=

```{qc} QC LM APP SCI FWHM nn

```

(qc:qc_det_app_sci_fwhm_nn)=
(qc:qc_n_app_sci_fwhm_nn)=

```{qc} QC LM APP SCI NEXP

```

(qc:qc_det_app_sci_nexp)=

```{qc} QC LM APP SCI SNR MEAN

```

(qc:qc_det_app_sci_snr_mean)=

```{qc} QC LM APP SCI SNR PEAK

```

(qc:qc_det_app_sci_snr_peak)=

```{qc} QC LM APP SCI CONTRAST RAW LAMD

```

(qc:qc_det_app_sci_contrast_raw_lamd)=
(qc:qc_n_app_sci_contrast_raw_lamd)=

```{qc} QC LM APP SCI CONTRAST ADI LAMD

```

(qc:qc_det_app_sci_contrast_adi_lamd)=
(qc:qc_n_app_sci_contrast_adi_lamd)=

````{planned-qc} QC IFU cgrph SCI FWHM nn
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC IFU cgrph SCI FWHM nn`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Pixels

Default

:   None

Range

:   None

Created by

:   {rec}`metis_ifu_adi_cgrph`

Description

:   FWHM of the PSF in frame nn

Comment

:   None

````

````{planned-qc} QC IFU cgrph SCI NEXP
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC IFU cgrph SCI NEXP`

Class

:   header

Context

:   QC

Type

:   integer

Value

:   %d

Unit

:   Counts

Default

:   None

Range

:   None

Created by

:   {rec}`metis_ifu_adi_cgrph`

Description

:   Effective number of exposures used to create the ADI data products

Comment

:   None

````

````{planned-qc} QC IFU cgrph SCI SNR MEAN
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC IFU cgrph SCI SNR MEAN`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   None

Default

:   None

Range

:   None

Created by

:   {rec}`metis_ifu_adi_cgrph`

Description

:   Mean value in ADI SNR map

Comment

:   None

````

````{planned-qc} QC IFU cgrph SCI SNR PEAK
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC IFU cgrph SCI SNR PEAK`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   None

Default

:   None

Range

:   None

Created by

:   {rec}`metis_ifu_adi_cgrph`

Description

:   Peak value in ADI SNR map

Comment

:   None

````

````{planned-qc} QC IFU cgrph SCI CONTRAST RAW LAMD
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC IFU cgrph SCI CONTRAST RAW LAMD`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Mag

Default

:   None

Range

:   None

Created by

:   {rec}`metis_ifu_adi_cgrph`

Description

:   Raw Contrast curve value at separation LAMD LDD

Comment

:   None

````

````{planned-qc} QC IFU cgrph SCI CONTRAST ADI LAMD
:reason: no such QC parameter in pymetis

Name

:   {qc}`QC IFU cgrph SCI CONTRAST ADI LAMD`

Class

:   header

Context

:   QC

Type

:   double

Value

:   %.3f

Unit

:   Mag

Default

:   None

Range

:   None

Created by

:   {rec}`metis_ifu_adi_cgrph`

Description

:   Post-ADI Contrast curve value at separation LAMD LDD

Comment

:   None

````

(sec:instrumenthealthmonitoring)=
## Instrument Health Monitoring
This section describes the quality control parameters used for instrument health monitoring. That is, these parameters are not (only) used to assess the quality of the data, but also to determine whether the instrument is operating correctly.

The information is given in tabular form as prescribed by ESO, see example Table {ref}`tab:qchealthmonitoringexample`. Legend:

- Name: brief description of the name of the quality control parameter

- QC name: keyword name as it appears in the FITS header

- Parameter name in HC plots: name as it appear in the health check plot or QC database

- KPI: is the parameter a key performance indicator or not? Put KPI if it is a KPI, nothing otherwise

- Execution conditions external to the instrument: conditions that are required for a valid measurements. E.g.: no light in the dome for a flat-field; photometric conditions for a zero point.

- Performance (or operational) range: for this parameter, the instrument is considered to be working nominally if its value lies between the given minimum and the maximum values. A nominal value can be defined also. In some cases, only a minimum or maximum value is relevant.

  - The definition of the maximum and minimum values describes the explanation of why the thresholds must be set to these values. Ideally, they are directly derived from top level requirements. The definitions can describe a scientific and/or a technical reason. A technical reason may be coming from the HW, SW, or pipeline recipe. The minimum value can be scientific and the maximum one technical, or inversely; or both scientific, or both technical. If a pragmatic definition must be used (i.e., one which does not derive from TLR), the reason why this is needed should be given. If the thresholds are purely based on dispersion (e.g., the dispersion of the spectral resolution is entirely caused by photon noise), thresholds should be set so that the value falls out of the range in less than 1% of the times based on noise alone (e.g., 3 sigma if the distribution is gaussian).

  - The corresponding numerical values can be absolute and/or relative.

- Calibration quality: These fields may likely not be used very often. They may be needed because a parameter may have a large range to consider the instrument operational, but calibrations require a much stricter range. An example is a bias value which can be set arbitrarily within a wide range and the instrument would still be operational; however, its stability between science and calibration is very important. In some cases, only a minimum or maximum value is relevant.

- Measurement method:

  - Algorithm: describes the instrument setup, what kind of data is taken, how the data are processed by the pipeline recipe, the mathematical quantity provided by the pipeline.

  - Template name: the name of the template used to take the data.

QC name

:   Example

label

:   qchealthmonitoringexample

(qchealth:qc_ncpa_peak2val)=
(qc:qc_ncpa_peak2val)=
### QC NCPA PEAK2VAL

Name

:   Peak to valley value of static NCPA between SCAO and IMG

QC name

:   {qc}`QC NCPA PEAK2VAL`

Parameter

:   `ncpa_peak2val`

KPI

:   KPI

Conditions

:   Stationary telescope 

Performance definition (max)

:   A large drift of this quantity may lead to SCAO not working any more due to too large slope offsets sent by the NCPA control algorithms.

Performance definition (nominal)

:   Expected value that the optics can be aligned to.

Performance definition (min)

:   0.0

Performance value (max)

:   TBD during commissioning

Performance value (nominal)

:   TBD during AIV

Performance value (min)

:   0.0

Calibration definition

:   N/A

alrogithm

:   Estimated by the NCPA control algorithms part of the SCAO system.

template

:   All on-sky templates

recipe

:   None/all 

components

:   Raw FITS header and Processed FITS header

date

:   2024/02/07

label

:   qcncpapeak2val

(qchealth:qc_dark_median)=
### QC DARK MEDIAN
Name

:   Median level of the dark frame

QC name

:   {qc}`QC DARK MEDIAN`

Parameter

:   `dark_median`

Conditions

:   Shutters+filters closed

Performance definition (max)

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

Performance definition (nominal)

:   TBD

Performance definition (min)

:   TBD

Performance value (max)

:   TBD during AIT (0.1% accuracy spec 

Performance value (nominal)

:   TBD

Performance value (min)

:   0

Calibration definition

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

calib_def_max

:   TBD

calib_def_nom

:   TBD

calib_def_min

:   0

alrogithm

:   See {rec}`metis_det_dark`

template

:   {tpl}`METIS_gen_cal_dark` 

recipe

:   {rec}`metis_det_dark`

components

:   N/A

date

:   2024/04/19

label

:   qcdarkmedian

(qchealth:qc_lin_gain_mean)=
### QC LIN GAIN MEAN
Name

:   Mean value of the gain

QC name

:   {qc}`QC LIN GAIN MEAN`

Parameter

:   `gain`

Conditions

:   WCU BB on and stabilized 

Performance definition (max)

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

Performance definition (nominal)

:   TBD

Performance definition (min)

:   TBD

Performance value (max)

:   TBD during AIT (0.8% accuracy spec 

Performance value (nominal)

:   TBD

Performance value (min)

:   0

Calibration definition

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

calib_def_max

:   TBD

calib_def_nom

:   TBD

calib_def_min

:   0

alrogithm

:   See {rec}`metis_det_lingain`

template

:   {tpl}`METIS_img_lm_cal_DetLin` 

recipe

:   {rec}`metis_det_lingain`

components

:   N/A

date

:   2024/04/19

label

:   qclingainmean

(qchealth:qc_lm_mtflat_median)=
### QC LM MTFLAT MEDIAN
Name

:   Median level of the master twilight flat

QC name

:   {qc}`QC LM MTFLAT MEDIAN`

Parameter

:   `lm_twilight_flat_median`

Conditions

:   Aligned ELT pupil 

Performance definition (max)

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

Performance definition (nominal)

:   TBD

Performance definition (min)

:   TBD

Performance value (max)

:   TBD during AIT (0.5% accuracy spec on overall illumination 

Performance value (nominal)

:   TBD

Performance value (min)

:   0

Calibration definition

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

calib_def_max

:   TBD

calib_def_nom

:   TBD

calib_def_min

:   0

alrogithm

:   See {rec}`metis_lm_img_flat`

template

:   {tpl}`METIS_img_lm_cal_TwilightFlat`

recipe

:   {rec}`metis_lm_img_flat`

components

:   N/A

date

:   2024/04/19

label

:   qclmmtflatmedian

(qchealth:qc_lm_mlflat_median)=
### QC LM MLFLAT MEDIAN
Name

:   Median level of the master lamp flat

QC name

:   {qc}`QC LM MLFLAT MEDIAN`

Parameter

:   `lm_lamp_flat_median`

Conditions

:   WCU BB on and stabilized

Performance definition (max)

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

Performance definition (nominal)

:   TBD

Performance definition (min)

:   TBD

Performance value (max)

:   TBD during AIT (0.5% accuracy spec on overall illumination 

Performance value (nominal)

:   TBD

Performance value (min)

:   0

Calibration definition

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

calib_def_max

:   TBD

calib_def_nom

:   TBD

calib_def_min

:   0

alrogithm

:   See {rec}`metis_lm_img_flat`

template

:   {tpl}`METIS_img_lm_cal_InternalFlat`

recipe

:   {rec}`metis_lm_img_flat`

components

:   N/A

date

:   2024/04/19

label

:   qclmmlflatmedian

(qchealth:qc_n_mtflat_median)=
### QC N MTFLAT MEDIAN
Name

:   Median level of the master twilight flat

QC name

:   {qc}`QC N MTFLAT MEDIAN`

Parameter

:   `n_twilight_flat_median`

Conditions

:   Aligned ELT pupil 

Performance definition (max)

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

Performance definition (nominal)

:   TBD

Performance definition (min)

:   TBD

Performance value (max)

:   TBD during AIT (0.5% accuracy spec on overall illumination 

Performance value (nominal)

:   TBD

Performance value (min)

:   0

Calibration definition

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

calib_def_max

:   TBD

calib_def_nom

:   TBD

calib_def_min

:   0

alrogithm

:   See {rec}`metis_n_img_flat`

template

:   {tpl}`METIS_img_n_cal_TwilightFlat`

recipe

:   {rec}`metis_n_img_flat`

components

:   N/A

date

:   2024/04/19

label

:   qcnmtflatmedian

(qchealth:qc_n_mlflat_median)=
### QC N MLFLAT MEDIAN
Name

:   Median level of the master lamp flat

QC name

:   {qc}`QC N MLFLAT MEDIAN`

Parameter

:   `n_lamp_flat_median`

Conditions

:   WCU BB on and stabilized

Performance definition (nominal)

:   TBD

Performance definition (min)

:   TBD

Performance value (max)

:   TBD during AIT (0.5% accuracy spec on overall illumination 

Performance value (nominal)

:   TBD

Performance value (min)

:   0

Calibration definition

:   TBD based in Calibration Error Budget allocation and trade-offs with other contributors

calib_def_max

:   TBD

calib_def_nom

:   TBD

calib_def_min

:   0

alrogithm

:   See {rec}`metis_n_img_flat`

template

:   {tpl}`METIS_img_n_cal_InternalFlat`

recipe

:   {rec}`metis_n_img_flat`

components

:   N/A

date

:   2024/04/19

label

:   qcnmlflatmedian
