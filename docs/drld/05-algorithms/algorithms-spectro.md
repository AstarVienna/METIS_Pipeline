(ssec:tellcorr)=
# Telluric absorption correction / absolute flux calibration
Due to the dense molecular absorptions arising from the Earth’s atmosphere, nearly every {ac}`MIR` regime spectrum requires a correction for these telluric features. The required atmospheric transmission curve can be achieved either by specific observations of a {ac}`TSS` (the "classical" way) or by a modelling approach, e.g. `molecfit`.\
As default mode for the telluric correction `molecfit` is foreseen for all spectroscopic modes. For the {ac}`IFU` we assume no major issues, especially as in highly resolved spectra individual line shapes can be fit very well. However, it is to be tested during commissioning, how well that approach works in case of the {ac}`LSS` modes, as only blends of lines are visible in the low-resolution regime. A first investigation (cf. Section {ref}`sec:mf_lss_applicability`) reveals that `molecfit` is applicable to the {ac}`LSS` mode as well. Nevertheless, we also include the well-proven classical method by means of a standard star.\
In the {ac}`MIR` regime it is possible to use a standard star for both, the telluric correction and the absolute flux calibration, i.e. the conversion of {ac}`ADU`s to physical units. This is done by comparing the observed spectrum of a standard star with its reference spectrum as seen without atmospheric and instrument/telescope signatures, facilitating the response function to be determined. This function describes the throughput of the optical system, i.e. the instrumental effect on the flux. In principle this is a standard procedure based on the comparison of an observed spectrum of a spectro-photometric standard star with its flux calibrated model, hence a good model containing intrinsic spectral features as well as absolute fluxes of the individual star is required.\
Having such observations at hand, telluric correction and flux calibration can be applied simultaneously as one correction function containing the absolute flux and atmospheric absorptions can be derived, if the standard star is observed directly before/after the science target at the same airmass (ideally in the same direction) assuming the atmosphere has not changed significantly in the meantime. The current calibration plan foresees observations of up to two standard stars for {ac}`OB`s requiring accurate flux calibration (cf. {cite}`METIS-calibration_plan`, Section 3.8). In that case, this star can be used for the combined purpose. As we do not differ between standard stars for telluric correction and absolute flux calibration refer only to "Standard Stars" (STD) hereafter.\
For the time being we assume the same (wavelength-dependent) slit-losses in the science and the calibrator observations, i.e. the {ac}`AO` performance being stable.\

(sssec:tecllcorrclassic)=
## Classic approach with a standard star
A {ac}`STD` spectrum is taken ideally directly before/after the science observations near the science target position (or at least at the same airmass) to probe the same pathway through the Earth’s atmosphere. The most simplest approach can be described by $$F_\textrm{sci}=F_{0,\textrm{cal}}\cdot\left(S_\textrm{sci}/S_\textrm{cal}\right)\cdot\left(T_\textrm{SkyCalc\_cal} / T_\textrm{SkyCalc\_sci}\right)$$ where $S_\textrm{sci}$ and $S_\textrm{cal}$ are the measured fluxes (e.g. in \[{ac}`ADU`\]) of the science target and the standard star and $F_{0,\textrm{cal}}$ is a model of the standard star in physical flux units. Thus, the standard star is used for the flux calibration, i.e. the conversion between {ac}`ADU` and physical units to correct for the total instrumental throughput and the sky transparency. In case there’s only a marginal difference in airmass between the science and the calibrator target, the airmass compensation can be achieved with synthetic model spectra of the transmission of the science target $T_\textrm{SkyCalc\_sci}$ and the calibrator $T_\textrm{SkyCalc\_cal}$, e.g. with the tool `SkyCalc`[^1]. Also the latest version of `molecfit` incorporates a routine for the compensation of airmass differences. This approach should be sufficient even for the {ac}`LSS` mode as the wide wavelength range and the low resolving power does not allow to resolve individual telluric lines anyway. The high-resolution mode ({ac}`IFU`) enables one to much better determine telluric features and is therefore less prone to problems arising with `molecfit`.\
There are several sources for standard spectra available (cf. also Section 4 in {cite}`METIS-calibration_plan`):

- Cohen set ({cite}`coh99`): Set of 422 stellar model templates, mainly K and M giants. One of the standard sets in {ac}`MIR`.

- The SPEX {ac}`IRTF` Spectral library[^2]: Set of observed stellar spectra (F to M-type, some carbon and S-type stars and L and T dwarfs) in the range $0.8...5.0\mu$m mostly at a resolving power of $R\equiv\lambda/\Delta\lambda\sim2,000$.

- Phoenix library[^3]{cite}`phoenix`: Library of synthetic medium and high resolution spectra between $0.5...5.5\mu$m covering a wide stellar parameter space ($2,300\textrm{K}\leq T_\textrm{eff}\leq12,000\textrm{K}$; $0.0\leq\log g\leq+6.0$; $-4.0\leq$\[Fe/H\]$\leq+1.0$; $0.2\leq$\[$\alpha$/Fe\]$\leq+1.2$).

- Flux calibration programme of the {ac}`JWST` ({cite}`gor22`)

- "van der Bliek" standards ({cite}`vdb96`): 253 L and M band standards

- Standard star database from `CalSpec`[^4]: flux standards for the {ac}`HST` system ({cite}`boh14`)

- L-band fluxes from 55 near-IR standards from the MSSSO system {cite}`mcg94`

- Standards stars from CRIRES[^5] containing high-resolution spectrophotometric observations of 23 stars (L-band)

- UKIRT standard stars[^6]

The {ac}`METIS` consortium will soon look into that topic and to assemble a set of appropriate {ac}`STD` stars for each observing mode.

## Modelling synthetic transmission spectra

In the last years the modelling method for the telluric correction has evolved. It is based on radiative transfer modelling of the Earth’s atmosphere. A height model of the Earth’s atmosphere containing information of pressure, temperature and the concentration of molecules in combination with a radiative transfer model and a molecular line list is used to calculate a transmission function of the Earth’s atmosphere at the time of observations. By fitting specific atmospheric absorption features in the science spectra and varying the input height profile allows to determine the state of the Earth’s atmosphere at the time of observation. The best-fit transmission function is finally used for the telluric correction.\
In the past years the approach of modelling transmission curves of Earth’s atmosphere has made significant progress leading to versatile and mature software packages for the telluric correction. One of these packages is `molecfit`[^7] ({cite}`mf1,mf2,molecfit`). This software is optimised for the ESO framework and ESO instruments and is also foreseen to be used for {ac}`METIS`.\

(sec:telluriccorr_rec_desc)=
## Description of the telluric correction recipes provided by `telluriccorr`
The outcome of the {ac}`ELT` working group meeting of 2021-03-15 was that future instrument pipelines should include dedicated recipes based on the telluric correction `telluriccorr` library {cite}`telluriccorr`. This package is based on `molecfit` and will be provided and maintained by {ac}`ESO`. The telluric correction will be performed for all the LSS and IFU modes in the same way in three dedicated steps/recipes[^8] as post-correction:

- Modelling/fitting of atmospheric absorption features in well defined wavelength ranges (recipes {rec}`*_mf_model`)

- Calculation of the entire transmission curve (recipes {rec}`*_mf_calctrans`)

- Application of the telluric correction (recipes {rec}`*_mf_correct`)

On basis of simulations and the commissioning data we will establish a parameter set providing a good starting point for each setup. E.g. for the critical determination of the {ac}`LSF` we primarily rely on the possibilities as offered by the `telluricorr`/`molecfit` package, which is based on a fitting of the {ac}`LSF` by a combination of a boxcar, Gaussian or Lorentzian. We also intend to enable the user to include a dedicated line kernel instead, in case a reliable kernel model can be determined with other (external) tools (e.g. a model-based convolution of an internal {ac}`LSF`, the slit-widths and/or an {ac}`AO` component). In addition, also external supplementary meteorological data (e.g. line-of-sight profiles of water vapour measured by an {ac}`LHATPRO` radiometer) can be included if the `telluricorr`/`molecfit` and/or `skycorr` package offers that possibility.\
Following the development within the {ac}`ELT` working group "Telluric Correction", the newest release[^9] of `molecfit` will contain some new features, which will be used in the {ac}`METIS` pipelines: (a) a routine to correct transmission spectra for airmass. This allows the usage of {ac}`STD` which are at a different airmass than the science target; (b) a method to quantitatively estimate the quality of the telluric correction on the science frames, which will be used for {ac}`QC`; (c) a routine to use the wavelength fit as wavelength calibration for the science observations, i.e. to use telluric features as reference frame. For more details on that new features we refer to the `molecfit` documentation of the upcoming release and the documents in the working group[^10].\
```{figure} ../figures/tell_corr_methods.svg
:name: Fig:tellcorrmethods

Methods for the telluric correction to be included in the {ac}`METIS` pipeline.
```

## Approach for METIS

The modelling approach has become the standard way for the telluric correction in several ESO pipelines as it avoids to spend valuable observing time on taking {ac}`STD` spectra. Since the synthetic transmission function is noise-free, it also conserves the {ac}`SNR` of the science spectrum. It is therefore foreseen as default method for the {ac}`METIS` pipeline.\
However, there might be situations where the classical way becomes the better option. For example, in case the science object’s continuum is too weak to be used for fitting telluric absorption features and not enough sky emission is available, or the low-resolution {ac}`LSS` spectra do not allow to find a good fitting solution due to line blends. In addition, `molecfit` relies on a number of fitting parameters, which might not lead to the best minimum. In particular, the quality of the fit is very sensitive to the incorporated {ac}`LSF`-Kernel, whereas the {ac}`LSF` of a {ac}`STD` spectrum is naturally (almost) identical.\
We therefore will include three different approaches for the telluric correction in the {ac}`METIS` pipeline (cf. Fig. {ref}`Fig:tellcorrmethods`):

- "classical" approach (Path \#1): The transmission of the Earth’s atmosphere is determined in the classical way with the help of a {ac}`STD` as described above (right branch in Fig. {ref}`Fig:tellcorrmethods`). In this case, a combined absolute flux calibration / telluric correction is applied.

- "*molecfit-on-science*" (Path \#2): This is the usual way of using `molecfit`, i.e. the science spectrum ("`1D SCIENCE SPECTRUM`") is used to determine the state of the Earth’s atmosphere and to calculate a synthetic transmission (left branch in Fig. {ref}`Fig:tellcorrmethods`)

- "*molecfit-on-star*" (Path \#3): This is a combination of the both methods in the sense that `molecfit` is applied to {ac}`STD` observations, and the resulting synthetic transmission spectrum is used for the telluric correction of the science target (middle branch in Fig. {ref}`Fig:tellcorrmethods`)

As mentioned above, *molecfit-on-science* will be the default method. It is therefore the users sole responsibility to decide whether a dedicated telluric {ac}`STD` is required to observe. However, the selection of the {ac}`STD` should not be arbitrary, but only possible from a provided catalogue.\
Please note that the workflow in the recipes processing the {ac}`STD` stars (e.g. {rec}`metis_lm_lss_std`, {rec}`metis_n_lss_std` or {rec}`metis_ifu_reduce`) changes when the classical method is chosen. In the `molecfit` case, a telluric correction is applied to the {ac}`STD` spectrum to better determine the response function and only the response is delivered to the science recipes. In case of the classical approach, the response function will also contain the telluric features of the {ac}`STD`, and therefore a telluric correction beforehand is counterproductive.\
For the {ac}`LSS` mode of {ac}`METIS` we intend to implement the flux calibration approach as described in the {ac}`HDRL` wherever possible (cf. {cite}`hdrl-manual`).\

(sec:mf_lss_applicability)=
## Investigation on the applicability of `molecfit` for the METIS long-slit mode
One of the most critical steps in the framework of `molecfit` is the fit of the {ac}`LSF`. Especially for low-resolving spectrographs this issue might become tricky as isolated lines for the line shape fitting become rare due to blending effects. In order to get a first estimate whether `molecfit` could be considered as option for the telluric correction of {ac}`LSS` spectra, we simulated long-slit observations of a point source with a constant (i.e. flat) spectrum with ScopeSIM[^11] with unnecessary effects switched off to get the pure spectra as seen on the detector. We used the ScopeSIM internal functionality to rectify the orders, extracted the object spectrum, and removed the background. The resulting 1d spectra (cf. Fig. {ref}`Fig:lss_sim`) were used as input for `molecfit v1.5.9`. We focused on the M and N bands (incorporating slit B and D[^12], respectively) using the fitting regions and molecules given in the caption of Fig. {ref}`Fig:lss_sim`. The fitting results in Fig. {ref}`Fig:lss_results` show good coincidence between the input and the modelled spectra, leading to a fairly good telluric correction (cf. Fig. {ref}`Fig:lss_corr`). These results are based on first attempts only. The quality of the correction can most probably be improved. A more detailed investigation will be done when real data are available.\
```{figure} ../figures/LSS_CrtAlg_files/LSS_sim_spectra.svg
:name: Fig:lss_sim

Simulated 1D LMN-Band spectra of a flat source with telluric absorptions. The yellow shaded areas show the fitting regions of the incorporated molecules (M-band: H$_2$O and CO$_2$ between 4.82 and 4.92$\mu$m and 5.0, 5.1$\mu$m; N-band: CO$_2$ between 10.2 and 10.35$\mu$m and 10.49 and 10.7$\mu$m
```

```{figure} ../figures/LSS_CrtAlg_files/LSS_mf_details.svg
:name: Fig:lss_results

Fitting results with `molecfit 1.5.7`: The blue curve shows the input spectrum, the orange curve is the fit
```

```{figure} ../figures/LSS_CrtAlg_files/LSS_mf_results.svg
:name: Fig:lss_corr

Telluric corrections of the {ac}`LSS` M and N-band spectra in the selected regions; green: resulting transmission, blue: uncorrected spectrum; orange: corrected flux
```

(ssec:tellcorr_qc_params)=
## Quality control parameters for `molecfit`
To estimate the quality of the telluric correction we follow the approach incorporated with the new `molecfit` version 4.3.1:

- Smoothing the corrected spectrum with a Savitzky-Golay filter[^13]

- dividing the corrected spectrum by the smoothed one; This leads to a normalisation to unity and a crude removal of slopes and intrinsic features

- Determine the mean absolute difference of the resulting spectrum, excluding `NaN` values on the user provided spectral ranges (e.g., only spectral ranges with telluric features).

[^1]: <https://www.eso.org/observing/etc/bin/gen/form?INS.MODE=swspectr+INS.NAME=SKYCALC>

[^2]: <http://irtfweb.ifa.hawaii.edu/~spex/IRTF_Spectral_Library/>

[^3]: <https://phoenix.astro.physik.uni-goettingen.de/>

[^4]: <http://www.stsci.edu/hst/observatory/crds/calspec.html>

[^5]: <https://www.eso.org/sci/facilities/paranal/instruments/crires/tools.html>

[^6]: [http://www.ukirt.hawaii.edu/astronomy/calib/phot cal/](http://www.ukirt.hawaii.edu/astronomy/calib/phot cal/)

[^7]: <http://www.eso.org/sci/software/pipelines/skytools/molecfit>

[^8]: closely following the approach as implemented in the {ac}`KMOS` pipeline

[^9]: <https://www.eso.org/sci/software/pipelines/>

[^10]: <https://eso.org/wiki/pub/ELTScience/Telluric_correction/TelluricWG_20230425.pdf>

[^11]: <https://scopesim.readthedocs.io/en/stable/>\
    <https://github.com/AstarVienna/ScopeSim>

[^12]: See Tab. {ref}`tab:slit_props`

[^13]: <https://en.wikipedia.org/wiki/Savitzky%E2%80%93Golay_filter>
