(Sec:detector_calibration)=
# Detector calibration recipes
METIS will have three focal plane detector arrays:

- One $2\mathrm{k}\times 2\mathrm{k}$ HAWAII2RG detector used for LM-band imaging and slit spectroscopy.

- One $2\mathrm{k}\times 2\mathrm{k}$ GeoSnap (Teledyne) detector used for N-band imaging and slit spectroscopy.

- An array of four $2\mathrm{k}\times 2\mathrm{k}$ HAWAII2RG detectors used for LM-band integral-field spectroscopy.

This section lists recipes that calibrate detector characteristics independent of a specific instrument mode. Where `_det` appears in FITS keywords of input or product files, it is taken to mean `_LM`, `_N` or `_IFU` according to the detector array for which data are being processed.

(sssec:metis_det_lingain)=
(rec:metis_det_lingain)=
(rec:metisdetlingain)=
## {rec}`metis_det_lingain`: Detector linearity and gain determination

The recipe {rec}`metis_det_lingain` determines detector (non-)linearity and absolute detector gain from a set of flat-field frames taken with the broad-band lamp over a range of detector exposure times (DITs) and flux levels. The recipe structure will be similar as for `detmon_ir_lg` {cite}`detmon-manual`; however, further insight into detector behaviour (in particular of GeoSnap) may necessitate development of more complex procedures.

The linearity curve is given by the measured background level as a function of exposure time for constant illumination. For each pixel the coefficients of a polynomial fit will be recorded in a coefficient cube, which can in turn be used to correct for non-linearity in other recipes. Pixels whose coefficients differ significantly from the majority of pixels will be marked as bad.

Detector gain is typically computed pixelwise as the slope of a linear fit of the variance against the mean (or median) values over a set of frames taken over a range of DITs and illumination levels. For mid-infrared detectors that suffer from {ac}`ELFN`, e.g. the AQUARIUS detector, this approach does not work. The GeoSnap is not expected to show {ac}`ELFN`, hence gain determination is probably possible.

The set of calibration frames used for this recipes will include exposures with WCU window closed (`LAMP OFF`), which will be used as ‘dark’ frames that capture thermal emission within the instrument. This is subtracted from all other exposures in the sequence.

This satisfies {req}`METIS-5997`.

```{recipe} metis_det_lingain

```

(Fig:rec_det_lingain)=

(sssec:metis_det_dark)=
(rec:det_dark)=
(rec:metis_det_dark)=
## {rec}`metis_det_dark`: Master dark creation

Darks are taken in daytime for all science detectors {cite}`METIS-calibration_plan`. Each dark frame contains a single frame, and calculating a master dark is done separately for each combination of detector ( {fits}`DET.ID`, {fits}`DET.CHIP.ID`) and integration time ({fits}`DET.DIT`, {fits}`DET.NDIT`).[^1] There will be “METIS-dark” (with the CLOSED position of the CFO-PP1 wheel) and “Imager-dark” (with the CLOSED position in the subsystem PP1), to be distinguished by header keywords.

The former will be used for pipeline processing, the latter for monitoring purposes.

For the IFU, both raw frames and master dark have four extensions corresponding to the four detectors in the focal-plane array. The recipe also produces bad pixel masks by identifying hot pixels whose dark current differs significantly (by more than $\pm 5\sigma$) from the average over the detector.

This fulfills {req}`METIS-6063`.

```{recipe} metis_det_dark

```

(Fig:rec_det_dark)=

(sssec:metis_det_persistence)=
(rec:metis_det_persistence)=
## {rec}`metis_det_persistence`: Persistence map creation

Infrared detectors are prone to persistence due to charges trapped on a variety of timescales. The correction for a given science or calibration exposure is built from a sequence of exposures preceding the exposure in question. See Section {ref}`ssec:criticalpersistencecorrection` for more details.

As these may include exposures taken for another proprietary programme, the recipe is run by ESO on data taken from the science archive and its products are again ingested into the archive. The recipe will make use of the {ac}`HDRL` function for the creation of the persistence map, which will be provided by {ac}`ESO` in the future.\
The persistence correction is described in more detail in Section {ref}`ssec:criticalpersistencecorrection`.

[^1]: The dark current is not expected to depend on the readout mode of the detectors. Should hardware tests reveal such a dependence, the recipe will be amended to classify on readout mode as well.
