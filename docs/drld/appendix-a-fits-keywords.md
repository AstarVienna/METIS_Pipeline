(app:fits_keywords)=
# FITS keywords
The below lists of keys make up the interface to the {ac}`ICS`, in compliance with {req}`METIS-6081`. Section {ref}`sec:dprkeywords` gives an overview on the {ac}`DPR` keywords and their connection to the respective recipes, Section {ref}`sec:essentialimagingheaders` lists {ac}`FITS` keywords used within the recipes. The subsection {ref}`sec:allheaderkeywords` provides a list of header keywords used in the FITS files of METIS data items, both raw and processed, for which the values are used as parameters in the processing.

(sec:dprkeywords)=
## DPR keywords
(tab:dpr_keywords)=

```{dpr-table}

```

(sec:essentialimagingheaders)=
## List of FITS header keywords used in imaging and spectroscopy recipes
All FITS files with raw exposures will have the same set of header keywords. The following header keywords are mandatory for the data processing to function:

- {fits}`CDELTn`

- {fits}`CRPIXn`

- {fits}`CRVALn`

- {fits}`CTYPEn`

- {fits}`CUNITn`

- {fits}`DET.DIT`

- {fits}`DET.READOUT`

- {fits}`DPR.CATG`

- {fits}`DPR.TECH`

- {fits}`DPR.TYPE`

- {fits}`EXPTIME`

- {fits}`INS.FILTi.NAME`

- {fits}`INSTRUME`

- {fits}`MJD-OBS`

- {fits}`OBS.TPLNO`

- {fits}`OCS.PXSCALE`

- {fits}`TPL.EXPNO`

- {fits}`TPL.START`

## Alias keywords used with matched keyworlds

`RAWTEX:\label{sec:keywordalias}`

(fits:drs.filter)=
### DRS.FILTER
Name

:   DRS.FILTER

Class

:   header

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   none

Comment

:   - Alias for combination of keywords used to identify the filter settings.

    - Value of {fits}`INS.OPTI10.NAME` or {fits}`INS.OPTI13.NAME`

Description

:   Keyword alias for filter settings

(fits:drs.slit)=
### DRS.SLIT
Name

:   DRS.SLIT

Class

:   header

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   none

Comment

:   - Alias for combination of keywords used to identify the slit settings.

    - Value of {fits}`INS.OPTI9.NAME` or {fits}`INS.OPTI12.NAME`

    - and {fits}`INS.OPTI3.NAME`

Description

:   Keyword alias for slit settings

(fits:drs.ndfilter)=
### DRS.NDFILTER
Name

:   DRS.NDFILTER

Class

:   header

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   none

Comment

:   - Alias for combination of keywords used to identify the neutral density filter settings.

    - Value of {fits}`INS.OPTI11.NAME` or {fits}`INS.OPTI14.NAME`

Description

:   Keyword alias for ND filter settings

(fits:drs.ifu)=
### DRS.IFU
Name

:   DRS.IFU

Class

:   header

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   none

Comment

:   - Alias for combination of keywords used to identify the IFU settings.

    - Value of {fits}`INS.OPTI6.NAME`

Description

:   Keyword alias for ND filter settings

(fits:drs.mask)=
### DRS.MASK
Name

:   DRS.MASK

Class

:   header

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   none

Comment

:   - Alias for combination of keywords used to identify the coronograph settings.

    - Combination of {fits}`INS.OPTI1.NAME`, {fits}`INS.OPTI3.NAME`,

    - {fits}`INS.OPTI5.NAME`, {fits}`INS.OPTI9.NAME`, {fits}`INS.OPTI12.NAME`

Description

:   Keyword alias for coronagraph settings

(fits:drs.pupil)=
### DRS.PUPIL
Name

:   DRS.PUPIL

Class

:   header

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   none

Comment

:   - Alias for combination of keywords used to identify the pupil settings.

    - Value of {fits}`INS.OPTI15.NAME` or {fits}`INS.OPTI16.NAME`

Description

:   Keyword alias for pupil settings

## Specification of FITS header keywords used in imaging and spectroscopy recipes

`RAWTEX:\label{sec:allheaderkeywords}`

(fits:det.id)=
### DET.ID
Name

:   DET.ID

Class

:   header

Context

:   Template

Type

:   double

Value

:   %.3f

Unit

:   none

Comment

:   - keyword to identify detector

    - 2RG = Hawaii 2RG from the {ac}`IMG`/{ac}`LSS`

    - GEO = Geosnap detector from the {ac}`IMG`/{ac}`LSS`

    - {ac}`IFU`: {ac}`IFU` detectors

Default

:   1.0

Range

:   0.0..3600.0

Description

:   Detector integration time (average when NDIT $>$ 1)

(fits:det.dit)=
### DET.DIT
Name

:   DET.DIT

Class

:   header

Context

:   Template

Type

:   double

Value

:   %.3f

Unit

:   s

Default

:   1.0

Range

:   0.0..3600.0

Description

:   Detector integration time (average when NDIT $>$ 1)

(fits:det.ndit)=
### DET.NDIT
Name

:   DET.NDIT

Class

:   header

Context

:   Template

Type

:   integer

Value

:   %i

Unit

:   None

Default

:   1

Range

:   1..10

Description

:   Number of detector integrations

(fits:do.catg)=
### DO.CATG
Name

:   DO CATG

Class

:   workflow

Context

:   Workflow

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Set by workflow orchestrator

Default

:   None

Range

:   None

Description

:   Data Organizer Category. Only a transient keyword, will not be saved to FITS files.

(fits:dpr.catg)=
### DPR.CATG
Name

:   DPR CATG

Class

:   header\|template

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Set by {ac}`ICS`

Default

:   None

Range

:   CALIB SCIENCE TEST

Description

:   Raw data product category

(fits:dpr.tech)=
### DPR.TECH
Name

:   DPR TECH

Class

:   header\|template

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Set by {ac}`ICS`

Default

:   None

Range

:   Depending on the observing mode

Description

:   Raw data product technique

(fits:dpr.type)=
### DPR.TYPE
Name

:   DPR TYPE

Class

:   header\|template

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Set by {ac}`ICS`

Default

:   None

Range

:   Depending on the observing mode

Description

:   Raw data product type

(fits:exptime)=
### EXPTIME
Name

:   EXPTIME

Class

:   header

Context

:   FITS

Type

:   double

Value

:   %.3f

Unit

:   s

Comment

:   Integration time

Default

:   None

Range

:   None

Description

:   The integration time for a single observation (in the infrared this corresponds to DIT. Note that this does not represent the photon statistics).

(fits:extname)=
### EXTNAME
Name

:   EXTNAME

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Name of the extension

Default

:   None

Comment

:   Name of the extension

(fits:scidata)=
### SCIDATA
Name

:   SCIDATA

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Name of the corresponding data extension

Default

:   None

Comment

:   Name of the corresponding data extension

(fits:errdata)=
### ERRDATA
Name

:   ERRDATA

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Name of the corresponding uncertainty extension

Default

:   None

Comment

:   Name of the corresponding uncertainty extension

(fits:qualdata)=
### QUALDATA
Name

:   QUALDATA

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Name of the corresponding quality extension

Default

:   None

Comment

:   Name of the corresponding quality extension

(fits:hduclas1)=
### HDUCLAS1
Name

:   HDUCLAS1

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Type of data according to {cite}`Fits-format-description`

Default

:   None

Range

:   `IMAGE`

Comment

:   Type of data according to {cite}`Fits-format-description`

(fits:hduclas2)=
### HDUCLAS2
Name

:   HDUCLAS2

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Type of data according to {cite}`Fits-format-description`

Default

:   None

Range

:   `DATA`, `ERROR`, `QUALITY`

Comment

:   Type of data according to {cite}`Fits-format-description`

(fits:hduclas3)=
### HDUCLAS3
Name

:   HDUCLAS3

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Type of data according to {cite}`Fits-format-description`

Default

:   None

Range

:   Nothing, `RMSE`, `FLAG32BIT`

Comment

:   Type of data according to {cite}`Fits-format-description`

(fits:ins.opti1.name)=
### INS.OPTI1.NAME
Name

:   INS OPTI1 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   CFO-PP1 mask wheel

Default

:   None

Description

:   FO-PP1 mask wheel

(fits:ins.opti3.name)=
### INS.OPTI3.NAME
Name

:   INS OPTI3 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Name of the LSS slit

Default

:   None

Range

:   A_19 B_29 C_38 D_57 E_114

Description

:   LSS slit name

(fits:ins.opti5.name)=
### INS.OPTI5.NAME
Name

:   INS OPTI5 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   LMS PP1 mask wheel

Default

:   None

Description

:   LMS PP1 mask wheel

(fits:ins.opti6.name)=
### INS.OPTI6.NAME
Name

:   INS OPTI6 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   LMS spectral IFU mechanism

Default

:   None

Description

:   LMS spectral IFU mechanism

(fits:ins.opti9.name)=
### INS.OPTI9.NAME
Name

:   INS OPTI9 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   LM-LSS Mask/Grism name

Default

:   None

Range

:   open GRISM-L GRISM-M

Description

:   LM-LSS Mask/Grism name

(fits:ins.opti10.name)=
### INS.OPTI10.NAME
Name

:   INS OPTI10 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   LM-LSS Filter name

Default

:   None

Range

:   None

Description

:   LM-LSS Filter name

(fits:ins.opti11.name)=
### INS.OPTI11.NAME
Name

:   INS OPTI11 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Name of the neutral density filter

Default

:   None

Range

:   OPEN ND1 ND2 ND3 ND4 ND5

Description

:   ND Filter name

(fits:ins.opti12.name)=
### INS.OPTI12.NAME
Name

:   INS OPTI12 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   N-LSS Mask/Grism name

Default

:   None

Range

:   open GRISM-N

Description

:   N-LSS Mask/Grism name

(fits:ins.opti13.name)=
### INS.OPTI13.NAME
Name

:   INS OPTI13 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   N-LSS Filter name

Default

:   None

Range

:   full_N

Description

:   N-LSS Filter name

(fits:ins.opti14.name)=
### INS.OPTI14.NAME
Name

:   INS OPTI14 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   ND Filter name

Default

:   None

Range

:   OPEN ND1 ND2 ND3 ND4

Description

:   ND Filter name

(fits:ins.opti15.name)=
### INS.OPTI15.NAME
Name

:   INS OPTI15 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   IMG-LM pupil imaging lens

Default

:   None

Description

:   IMG-LM pupil imaging lens

(fits:ins.opti16.name)=
### INS.OPTI16.NAME
Name

:   INS OPTI16 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   IMG-N pupil imaging lens

Default

:   None

Description

:   IMG-N pupil imaging lens

(fits:ins.opti19.name)=
### INS.OPTI19.NAME
Name

:   INS OPTI19 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   WCU BB exit aperture masks

Description

:   WCU BB exit aperture masks

(fits:ins.opti20.name)=
### INS.OPTI20.NAME
Name

:   INS OPTI20 NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Pinhole mask inserted?

Default

:   None

Range

:   LM-pinhole

Description

:   WCU FP2.1 mask wheel

(fits:seq.wcu.lasern)=
### SEQ WCU LASERn
Name

:   SEQ WCU LASERn

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   WCU Laser Source

Default

:   None

Description

:   WCU Laser Source

(fits:pro.catg)=
### PRO.CATG
Name

:   PRO CATG

Class

:   header

Context

:   Pipeline

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Set by recipes

Default

:   None

Range

:   None

Description

:   Processed data product category

(fits:pro.tech)=
### PRO.TECH
Name

:   PRO TECH

Class

:   header\|template

Context

:   Template

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Set by {ac}`ICS`

Default

:   None

Range

:   Depending on the observing mode

Description

:   Copied from DPR.TECH of main input

(fits:det.readout)=
### DET.READOUT
Name

:   DET READOUT

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Readout mode of the detector

Default

:   CDS

Range

:   CDS TLI RRR

Description

:   Readout mode of the detector

(fits:cdeltn)=
### CDELTn
Name

:   CDELTn

Class

:   header

Context

:   FITS

Type

:   double

Value

:   %.8f

Comment

:   Increment in \<axis direction\>

Default

:   None

Range

:   None

Description

:   Increment of coordinate specified by CTYPEn for each pixel step at CRPIXn. Possible values for \<axis direction\> are: rows (1), columns (2), frame(3) For RA and DEC the unit is degree. In this case, the comment field includes the value expressed in seconds of arc. In the proposed WCS system it should be replaced by CDn_m

(fits:cdnms)=
### CDn_ms
Name

:   CDn_ms

Class

:   header

Context

:   FITS

Type

:   double

Value

:   %f

Comment

:   Coordinate translation matrix element

Default

:   None

Range

:   None

Description

:   Gives the translation from array axis n to coordinate axis m. For images the comment should read SS.ss arcsec per pixel

(fits:crpixn)=
### CRPIXn
Name

:   CRPIXn

Class

:   header

Context

:   FITS

Type

:   double

Value

:   %.1f

Comment

:   Ref pixel in \<axis direction\>

Default

:   None

Range

:   None

Description

:   Pixel position of the reference point in axis n. Possible values for \<axis direction\> are: rows (1), columns (2), frame (3) By convention the center of the pixel is pix.0, pix.5 gives the right edge of the pixel. Reference pixel is also used to identify the pointing centre (with respect to the WCS transformation, i.e. the optical axis).

(fits:crvaln)=
### CRVALn
Name

:   CRVALn

Class

:   header

Context

:   FITS

Type

:   double

Value

:   %.5f

Comment

:   Coordinate at reference pixel in \<axis direction\>

Default

:   None

Range

:   None

Description

:   Coordinate value as specified by CTYPEn at reference pixel CRPIXn. Possible values for \<axis direction\> are: rows (1), columns (2), frame (3) If world coordinates are used (i.e. CTYPEn is either RA—TAN and DEC–TAN), the comment field includes the value expressed in hours, minutes and seconds (RA) or degrees, minutes, and seconds (DEC). The unit has to be degrees, if RA and DEC are used as world coordinates.

(fits:ctypen)=
### CTYPEn
Name

:   CTYPEn

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %s

Comment

:   Coordinate system of \<axis direction\>

Default

:   None

Range

:   None

Description

:   Name of the coordinate represented by axis n. Possible values for \<axis direction\> are: rows (1), columns (2), frame (3) Examples for values are "PIXEL", "RA—TAN", "DEC–TAN"

(fits:cunitn)=
### CUNITn
Name

:   CUNITn

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %s

Comment

:   Unit of coordinate translation

Default

:   None

Range

:   None

Description

:   Unit of the coordinate in n axis n

(fits:extinct)=
### EXTINCT
Name

:   EXTINCT

Class

:   header

Context

:   PRO

Type

:   double

Value

:   %.3f

Unit

:   mag

Comment

:   Extinction of the observation

Default

:   0.0

Range

:   None

Description

:   Extinction of the observation

(fits:gain)=
### GAIN
Name

:   GAIN

Class

:   header

Context

:   Detector

Type

:   double

Value

:   %.3f

Unit

:   e/adu

Comment

:   Gain of the detector

Default

:   1.0

Range

:   None

Description

:   Gain of the detector

(fits:iccoefi)=
(fits:iccoef0)=
(fits:iccoef1)=
(fits:iccoef2)=
(fits:iccoef3)=
(fits:iccoef4)=
(fits:iccoef5)=
(fits:iccoef6)=
(fits:iccoef7)=
(fits:iccoef8)=
(fits:iccoef9)=
(fits:iccoef00)=
(fits:iccoef01)=
(fits:iccoef02)=
(fits:iccoef03)=
(fits:iccoef04)=
(fits:iccoef05)=
(fits:iccoef06)=
(fits:iccoef07)=
(fits:iccoef08)=
(fits:iccoef09)=
(fits:iccoef10)=
(fits:iccoef11)=
(fits:iccoef12)=
(fits:iccoef13)=
(fits:iccoef14)=
(fits:iccoef15)=
(fits:iccoef16)=
(fits:iccoef17)=
(fits:iccoef18)=
(fits:iccoef19)=
(fits:iccoef20)=
(fits:iccoef21)=
(fits:iccoef22)=
(fits:iccoef23)=
(fits:iccoef24)=
(fits:iccoef25)=
(fits:iccoef26)=
(fits:iccoef27)=
(fits:iccoef28)=
(fits:iccoef29)=
(fits:iccoef30)=
(fits:iccoef31)=
(fits:iccoef32)=
(fits:iccoef33)=
(fits:iccoef34)=
(fits:iccoef35)=
(fits:iccoef36)=
(fits:iccoef37)=
(fits:iccoef38)=
(fits:iccoef39)=
(fits:iccoef40)=
(fits:iccoef41)=
(fits:iccoef42)=
(fits:iccoef43)=
(fits:iccoef44)=
(fits:iccoef45)=
(fits:iccoef46)=
(fits:iccoef47)=
(fits:iccoef48)=
(fits:iccoef49)=
(fits:iccoef50)=
(fits:iccoef51)=
(fits:iccoef52)=
(fits:iccoef53)=
(fits:iccoef54)=
(fits:iccoef55)=
(fits:iccoef56)=
(fits:iccoef57)=
(fits:iccoef58)=
(fits:iccoef59)=
(fits:iccoef60)=
(fits:iccoef61)=
(fits:iccoef62)=
(fits:iccoef63)=
(fits:iccoef64)=
(fits:iccoef65)=
(fits:iccoef66)=
(fits:iccoef67)=
(fits:iccoef68)=
(fits:iccoef69)=
(fits:iccoef70)=
(fits:iccoef71)=
(fits:iccoef72)=
(fits:iccoef73)=
(fits:iccoef74)=
(fits:iccoef75)=
(fits:iccoef76)=
(fits:iccoef77)=
(fits:iccoef78)=
(fits:iccoef79)=
(fits:iccoef80)=
(fits:iccoef81)=
(fits:iccoef82)=
(fits:iccoef83)=
(fits:iccoef84)=
(fits:iccoef85)=
(fits:iccoef86)=
(fits:iccoef87)=
(fits:iccoef88)=
(fits:iccoef89)=
(fits:iccoef90)=
(fits:iccoef91)=
(fits:iccoef92)=
(fits:iccoef93)=
(fits:iccoef94)=
(fits:iccoef95)=
(fits:iccoef96)=
(fits:iccoef97)=
(fits:iccoef98)=
(fits:iccoef99)=
(fits:iccoef)=
### ICCOEFi

Name

:   ICCOEFi

Class

:   header

Context

:   PRO

Type

:   double

Value

:   %.3f

Unit

:   None

Comment

:   Illumination Correction Coefficient

Default

:   0.0

Range

:   None

Description

:   Illumination Correction Coefficient

(fits:ins.drot)=
### INS.DROT
Name

:   INS DROT

Class

:   header

Context

:   INS

Type

:   double

Value

:   %.3f

Unit

:   degree

Comment

:   Derotator angle

Default

:   0.0

Range

:   None

Description

:   Derotator angle

(fits:ins.filt.name)=
### INS.FILT.NAME
Name

:   INS FILT NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Filter name

Default

:   None

Range

:   None

Description

:   Filter name

(fits:ins.filti.name)=
### INS.FILTi.NAME
Name

:   INS FILTi NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Filter name

Default

:   None

Range

:   None

Description

:   Filter name

(fits:ins.mode)=
### INS.MODE
Name

:   INS MODE

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Instrument Mode

Default

:   NODEFAULT

Range

:   See Table 2

Description

:   Instrument Mode

(fits:ins.readmode)=
### INS.READMODE
Name

:   INS READMODE

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Readout mode of the detector

Default

:   CDS

Range

:   CDS TLI RRR

Description

:   Readout mode of the detector

(fits:instrume)=
### INSTRUME
Name

:   INSTRUME

Class

:   header

Context

:   FITS

Type

:   string

Value

:   %s

Comment

:   Instrument used

Default

:   None

Range

:   None

Description

:   ESO acronym for the instrument used.

(fits:mjd-obs)=
### MJD-OBS
Name

:   MJD-OBS

Class

:   header

Context

:   FITS

Type

:   double

Value

:   %.8f

Comment

:   Obs start

Default

:   None

Range

:   None

Description

:   Modified Julian Day of the start of the exposure. The MJD is related to the Julian Day (JD) via the formula: MJD = JD-2400000.5 The comment includes a civil representation of the date and time. 8 decimals are required for a precision of one millisecond, 5 decimals for a precision of one second.

(fits:obs.dec)=
### OBS.DEC
Name

:   OBS DEC

Class

:   header

Context

:   Template

Type

:   double

Value

:   %.3f

Unit

:   deg

Comment

:   Declination

Default

:   0.0

Range

:   -90.0..90.0

Description

:   Declination

(fits:obs.ra)=
### OBS.RA
Name

:   OBS RA

Class

:   header

Context

:   Template

Type

:   double

Value

:   %.3f

Unit

:   deg

Comment

:   Right Ascension

Default

:   0.0

Range

:   0.0..360.0

Description

:   Right Ascension

(fits:obs.tplno)=
### OBS.TPLNO
Name

:   OBS TPLNO

Class

:   header

Context

:   Template

Type

:   integer

Value

:   %i

Unit

:   None

Comment

:   Number of the template of this exposure in an ObservingBlock

Default

:   0

Range

:   0..1000

Description

:   Number of the template of this exposure in an ObservingBlock

(fits:ocs.pxscale)=
### OCS.PXSCALE
Name

:   OCS PXSCALE

Class

:   header

Context

:   INS

Type

:   double

Value

:   %.3f

Unit

:   arcsec/pix

Comment

:   Pixel scale

Default

:   0.004

Range

:   None

Description

:   Pixel scale

(fits:pvnks)=
(fits:pv1i)=
(fits:pv2i)=
(fits:pv1)=
(fits:pv2)=
(fits:pv11)=
(fits:pv22)=
### PVn_ks

Name

:   PVn_ks

Class

:   header

Context

:   FITS

Type

:   double

Value

:   %f

Comment

:   Coordinate projection parameter

Default

:   None

Range

:   None

Description

:   Describes the parameter k for the axis n. Required for certain coordinate types

(fits:tpl.expno)=
(fits:obs.tpl.expno)=
### TPL.EXPNO

Name

:   TPL EXPNO

Class

:   header

Context

:   Template

Type

:   integer

Value

:   %i

Unit

:   None

Comment

:   Number of this exposure in a Template

Default

:   0

Range

:   0..1000

Description

:   Number of this exposure in a Template

(fits:tpl.start)=
(fits:obs.tpl.start)=
### TPL.START

Name

:   TPL START

Class

:   header\|template

Context

:   Template

Type

:   double

Value

:   %.8f

Unit

:   None

Comment

:   Start time of template

Default

:   None

Range

:   None

Description

:   Start time of template

(fits:zeropnt)=
### ZEROPNT
Name

:   ZEROPNT

Class

:   header

Context

:   PRO

Type

:   double

Value

:   %.3f

Unit

:   mag

Comment

:   Zeropoint of the observation

Default

:   0.0

Range

:   None

Description

:   Zeropoint of the observation

(fits:ins.filt1.name)=
### INS.FILT1.NAME
Name

:   INS FILTi NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Filter name

Default

:   None

Range

:   None

Description

:   Filter name

(fits:ins.filt2.name)=
### INS.FILT2.NAME
Name

:   INS FILTi NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Filter name

Default

:   None

Range

:   None

Description

:   Filter name

(fits:ins.slit.name)=
### INS.SLIT.NAME
Name

:   INS SLIT NAME

Class

:   header

Context

:   INS

Type

:   string

Value

:   %.50s

Unit

:   None

Comment

:   Slit name

Default

:   None

Range

:   provided at PAE

Description

:   Slit name
