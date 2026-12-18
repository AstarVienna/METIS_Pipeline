(sec:instrument_data_description)=
# Instrument Data Description
METIS data uses the FITS format for both raw and product data files. Raw frames are the unprocessed output of METIS instrument observations, while product frames are the result of pipeline processing.

All data files can be classified on the basis of sets of keywords stored in the FITS headers. Association of raw frames to calibration files is achieved by comparing keyword values following the {ac}`OCA` rules.

(ssec:instrument_data_format)=
## Raw data format
All raw data files produced by METIS will be in FITS format and follow ESO standards ({req}`METIS-6081`, {req}`METIS-6093`), in particular as laid out in {cite}`ESO-DICD`.

Data from the different subsystems (LM imager/spectrograph, N imager/spectrograph, LM IFU) are always stored in separate files. When more than one subsystem is recording data simultaneously, then more than one FITS file is created by one observing template.

The IFU integral-field spectrograph consists of four chips, hence the FITS file will consist of an empty primary data unit, whose header holds information pertaining to the exposure as a whole, and four extension units that hold the data from the four chips along with information pertaining to each chip. Even though the LM and N imagers are single-chip sub-instruments, the imaging data will still appear in an extension HDU, because this ensures the data format is equivalent to the IFU mode. The primary HDU will therefore only contain headers for all raw data.

A template may produce several exposures, each of which consists of NDIT subexposures (DITs). The exact definition of what constitutes an “exposure” or which and how many DITs will be save in a FITS file, are still under discussion. The goal will be for a file to contain the “smallest calibratable subset” of DITs, for instance one cycle of the chopping patterns, or data taken in one nod position. Keeping files small in this way allows the pipeline to process data even for cases where observing blocks are only partially executed.

Where applicable, all the DITs belonging to an exposure may be saved in a 3D-cube format. This is described in more detail for the various observing modes in the following sections.

The raw data should include World Coordinate Systems based on the telescope pointing, derotator angle and the design characteristics of the telescope and instrument. Instrument-internal coordinates (e.g. angles of movable components inside METIS) will follow the definition in {cite}`METIS-coordinates` ({req}`METIS-6070`).

The list of these FITS header keywords used by METIS is kept in {cite}`METIS-DID` and the list of keys used by the {ac}`DRS` is kept in App. {ref}`app:fits_keywords`. This fulfills {req}`METIS-6081` and {req}`METIS-6093`.

### Adaptive Optics Telemetry

A subset of the adaptive optics telemetry will be available in the headers of each raw data product. In particular, the position information of the {ac}`WFS-FS` mirror will be available, as this is used in various recipes to determine the offset between dither steps.

The full adaptive optics telemetry will be available as a separate raw data product because of its size and complexity. The raw exposure data will contain the {fits}`AOFILE` header keyword that contains the value of the {fits}`ARCFILE` of the corresponding adaptive optics data product.

The reconstruction of the PSF has been postponed, and is therefore not included in this document. Accordingly, the full adaptive optics telemetry data will not be processed by the current pipeline and the exact file format is therefore beyond the scope of this document.

(ssec:instrument_data_LM-IMG)=
## LM-band Imager and Spectrograph
The LM-band imager is equipped with a $2\mathrm{k}\times2\mathrm{k}$ HAWAII2RG detector with a pixel scale of $5.47\,\mathrm{mas}$. A number of rows and columns along the edges of the detector will be masked (see Sect. 8.2 of {cite}`DRLS`).

Grisms in the imager pupil wheel in conjunction with a number of slit masks in the CFO focal plane provide low-resolution spectroscopy covering the entire L and M bands, respectively, with $R\ga 1400$.

The basic templates for LM-band imaging are ({cite}`METIS-operational_concept`, {cite}`METIS-template_manual`):

- `METIS_img_lm_obs_AutoJitter`

- `METIS_img_lm_obs_GenericOffset`

- `METIS_img_lm_obs_FixedSkyOffset`

Each of these templates moves the target position between exposures, either using the internal (CFO-PP2) chopper or telescope offsets, and takes an exposure at each position, consisting of subintegrations defined by DIT and NDIT. Depending on the setting of a Boolean template parameter ({fits}`DET CUBE MODE`), all DITs are stored as layers of 3D cube, or a co-added frame is stored as a 2D image. The 3D cube or 2D image are written out in the first extension HDU of the FITS file for consistency.

When offsetting, the accurate (\<1 mas) relative field positioning information will come from the chopper metrology (laser interferometer) and/or the field selector (in the case of nodding offsets).

The header of the FITS file will contain all information that pertains to the exposure. This should include information about the position of the internal chopper ({fits}`SEQ.CFO.CHOP.POSANG`, {fits}`SEQ.CFO.CHOP.THROW`), the telescope offsets ({fits}`SEQ OFFSET1`, {fits}`SEQ OFFSET2`) and the characterisation of the observation as `OBJECT` or `SKY` (in {fits}`DPR.TYPE`).

Similar considerations apply to the spectroscopic and coronagraphic templates, where pointing offsets are however restricted by the slit or coronagraphic masks.

(ssec:instrument_data_N-IMG)=
## N-band Imager and Spectrograph
The N-band imager is equipped with a $2\mathrm{k}\times 2\mathrm{k}$ GeoSnap detector with a pixel scale of $6.8\,\mathrm{mas}$. A number of rows and columns along the edges of the detector will be masked.

A grism in the imager pupil wheel in conjunction with a number of slit masks in the CFO focal plane provide low-resolution spectroscopy in the N band with $R\ga 400$.

Subtraction of the thermal background in the N band will be done using chopping up to a few Hertz using the internal chopper and regular nodding using telescope offsets. The basic templates for N imaging are

- `METIS_img_n_obs_AutoChopNod`

- `METIS_img_n_obs_GenericChopNod`

At each nod position, a series of exposures are taken at alternating chop positions. Depending on the setting of the template parameter {fits}`DET CUBE MODE`, all exposures are stored as layers of a 3D cube or they are precombined in a 2D image. Another chop cycle is then taken at another nod position, and so on. Whether separate nod positions are stored as individual FITS files or as extension units of a single FITS file remains to be determined. As explained in Sect. {ref}`ssec:instrument_data_format`, there is a preference for small FITS files containing minimal calibratable subsets of DITs.

The primary header of the FITS file will contain all information that pertains to the chop cycle or the sequence of chop/nod cycle. The headers of the individual files or extensions will allow unique determination of the chop/nod positions.

(ssec:instrument_data_IFU)=
## LM-band Integral Field Unit
METIS will contain an image slicing {ac}`IFU` for high-resolution spectroscopy in L- and M-band ($R\approx
100,000$).

Both the subsystem containing the {ac}`IFU` and the observation mode can be referred to as {ac}`LMS`. In the context of this document, we prefer to use the term {ac}`IFU` for the mode

to prevent confusion with the other LM modes, but occasionally {ac}`LMS` is used as well.

The IFU is equipped with a $2\times2$ mosaic of HAWAII2RG detectors separated by small gaps. A number of rows and columns along the edges of the detector will be masked (see Sect. 8.2 of {cite}`DRLS`).

In the nominal mode, the field will be resolved into 28 spatial slices covering a field of view of $0.897\times0.577\,\mathrm{arcsec^{2}}$. The slit width (i.e. the across-slice pixel scale) is $20.7\,\mathrm{mas}$; the along-slice pixel scale is $8.2\,\mathrm{mas}$. Spectrally, the slices span a short wavelength range of width $37\,\mathrm{nm}$ and $70\,\mathrm{nm}$, depending on the central wavelength setting, which is selected by rotation of the echelle grating.

The extended mode provides a larger wavelength range coverage at the expense of a reduced field of view. The dispersed two-dimensional image from the pre-disperser is spectrally sliced, resulting in six non-overlapping wavelength subranges (selected by the echelle angle) onto the detector, each with three spatial slices.

The layout of spectra on the detector array in the nominal and extended modes is shown in the left and right panels of Fig. {ref}`fig:IFU_detector_layout`, respectively.

:::{figure-md} fig:IFU_detector_layout
![](figures/LMS_detector_layout_normal_tikz.svg) ![](figures/LMS_detector_layout_extended_tikz.svg)

Layout of the IFU detector mosaic in the nominal (left) and extended (right) modes. The dispersion direction is horizontal. In the nominal mode, all 28 slices cover approximately the same wavelength range. In the extended mode, slices marked by the same colour cover the same wavelength ranges, while the wavelength ranges of the six groups of slices each are not contiguous. The position and curvature of the slices are indicative only.
:::

The basic templates for LM integral-field spectroscopy are:

- `METIS_ifu_obs_FixedSkyOffset`

- `METIS_ifu_obs_GenericOffset`

Both templates move the target position between exposures, using the internal chopper or the telescope. At a given position a number of exposures with DIT/NDIT are taken. Depending on the setting of the template parameter {fits}`DET CUBE MODE` all the DITs may be stored as layers of a 3D cube or, by default, co-added into a 2D image.

As the IFU contains an array of four detectors, there will be four image or cube extensions in the FITS file for one exposure.

The primary header of the FITS file will contain all information that pertains to the exposure. This will include information on the position of the internal chopper, the telescope offsets, and the type of observation ({fits}`DPR.TYPE`=`OBJECT` or `SKY`).

A typical sequence of IFU exposures will go through a series of dispersion grating settings in order to fill gaps in the instantaneous wavelength coverage (“spectral dithering”). Finally, the field will be rotated by 90 degrees and the observing sequence repeated to permit full image reconstruction (cf. Sect. 8.9 of {cite}`DRLS`). The FITS header information will ensure that the position of each exposure within this complex sequence can be uniquely identified.

(ssec:reduced_data_format)=
## Processed data format
All data products, both intermediary and final ones, will be provided in FITS format. Final data products will be saved according to {cite}`ESO-products_standard`, fulfilling {req}`METIS-6061` and {req}`METIS-6080`.

The list of individual data products can be found in Ch. {ref}`sec:drl_data_structures`.

(sssec:processeddataheaders)=
### Processed data product headers
If there are additional meta-data necessary for archiving, processing, analysis, and distribution, they will be added. {req}`METIS-6082`.

By default, recipes try to preserve the information of the FITS headers of the input {ac}`SOF` in the output products:

- When the number of (primary) output FITS files is the same as the number of (primary) input FITS files, then relevant FITS header keywords are copied per FITS files. When there is only one output FITS file for a set of input FITS files (e.g. when stacking frames for a {item}`MASTER_DARK_2RG`), then only FITS headers from the first input file are propagated.

- When the output FITS files have the same number of extensions as the input, then the FITS header keywords from each extension are propagated into the output. When there are less extensions in the output (e.g. when reconstructing a cube), then only the headers from the first extension are propagated.

- FITS headers from calibration data is only copied into the data products when appropriate.

This includes the meteorological, astronomical and atmospheric site parameters, fulfilling {req}`METIS-6733`. The same is true for {ac}`AO` Telemetry, in particular the reference to the raw data product with the full {ac}`AO` telemetry data, satisfying {req}`METIS-9626`.

The saving-functions provided by ESO {ac}`CPL`, given the list of input frames, add this list to the headers of data products, thus providing provenance information in compliance with {req}`METIS-9627`.

(sssec:processeddataextensions)=
### Processed data product extensions
All process data will be structured following {cite}`Fits-format-description` “FITS format description for pipeline products with data, error and quality information”. In particular, each processed data product will have the following three FITS extensions for each detector readout:

- `DATA`: the pixel data,

- `ERROR`: the uncertainty, quantified as standard error because that is what the {ac}`HDRL` uses internally, and

- `QUALITY`: the data quality, a bit mask indicating bad pixels (see also {ref}`ssec:criticalbadpixeldetermination`).

The `HDUCLAS*` keywords are used to encode which extension is which, following {cite}`Fits-format-description`, see Table tab:hduclas.

| **HDU type** | {fits}`HDUCLAS1` | {fits}`HDUCLAS2` | {fits}`HDUCLAS3` |
|:---|:---|:---|:---|
| science/calibration data (`DATA`) | `IMAGE` | `DATA` | – |
| uncertainty/error (`ERROR`) | `IMAGE` | `ERROR` | `RMSE` |
| data quality (`DQ`) | `IMAGE` | `QUALITY` | `FLAG32BIT` |

HDU types following {cite}`Fits-format-description`.

(tab:hduclas)=

The follow headers are also relevant:

- {fits}`EXTNAME`: The name of this extension.

- {fits}`SCIDATA`: The name of the corresponding extension with the science/calibration data.

- {fits}`ERRDATA`: The name of the corresponding extension with the uncertainty.

- {fits}`QUALDATA`: The name of the corresponding extension with the data quality.

Only two of {fits}`SCIDATA`, {fits}`ERRDATA`, {fits}`QUALDATA` are present for each extension, because the extension does not point to itself.

For example, a hypothetical data product with a single {ac}`IFU` detector readout would have three extensions with the following headers:

Extension 1:

    EXTNAME = 'IFU1.SCI'         / Extension name
    HDUCLAS1= 'IMAGE   '         / Image data format
    HDUCLAS2= 'DATA    '         / Identification as science extension
    HDUCLAS3= '        '         / Empty
    ERRDATA = 'IFU1.ERR'         / Name of corresponding error extension
    QUALDATA= 'IFU1.DQ '         / Name of corresponding data quality extension

Extension 2:

    EXTNAME = 'IFU1.ERR'         / Extension name
    HDUCLAS1= 'IMAGE   '         / Image data format
    HDUCLAS2= 'ERROR   '         / Identification as uncertainty extension
    HDUCLAS3= 'RMSE    '         / Encoding as root-mean-square error
    SCIDATA = 'IFU1.SCI'         / Name of corresponding science extension
    QUALDATA= 'IFU1.DQ '         / Name of corresponding data quality extension

Extension 3:

    EXTNAME = 'IFU1.SCI'         / Extension name
    HDUCLAS1= 'IMAGE   '         / Image data format
    HDUCLAS2= 'QUALITY '         / Identification as data quality extension
    HDUCLAS3= 'FLAG32BIT'        / Encoding as 32-bit flag mask
    SCIDATA = 'IFU1.SCI'         / Name of corresponding science extension
    ERRDATA = 'IFU1.ERR'         / Name of corresponding uncertainty extension

(sssec:metisimageformat)=
### Handling the 32-bit Data Quality Masks
As described above, each processed image will have three extensions per detector; DATA (the pixel data), ERROR (the uncertainty), and QUALITY (32-bit mask indicating bad pixels). The QUALITY extension can contain multiple bad pixel flags, depending on why and when the pixels were flagged. A single HDRL image is not sufficient to contain this information, as the HDRL image only has a 1-bit data quality mask. Therefore, at the function level, each processed image will be represented by an HDRL image containing the pixel data and uncertainty, plus a CPL image containing the 32-bit mask. Inside the function, the relevent bad pixel data will be copied to and from the HDRL image 1-bit mask, as appropriate, to take advantage of the built-in HDRL functions such as noise propagation and consideration of bad pixels.

In the function descriptions of Section{ref}`sec:drl_functions`, we have therefore used `metis_image` and `metis_imagelist` instead of `hdrl_image` and `hdrl_imagelist`, to indicate that the function inputs and outputs will not be a single `hdrl_image`. A `metis_image` will consist of an `hdrl_image` and a `cpl_imag`, as described above.
