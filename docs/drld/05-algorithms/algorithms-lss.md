(ssec:algo_lss_spectroscopy)=
# Long-slit spectroscopy mode
(ssec:orderbg)=
## Order background contamination removal
Order background contamination may arise from internal straylight probably covering larger areas of the detector. Since it is expected to be low frequency only, its removal can be achieved by a low-order 2D polynomial fit $$z = (a_0 + a_1x + a_2y + a_3x^2 + a_4x^2y + a_5x^2y^2 + a_6y^2 + a_7xy^2 + a_8xy ...)$$ and a subsequent subtraction. The fitting points/regions must be chosen to be outside the {ac}`LSS` order (cf. e.g. Figs {ref}`fig:ff`/{ref}`fig:pinh` for simulated data). Whereas these fitting points/regions can be chosen on fairly regular basis due to the straight order geometry in the {ac}`LSS` mode, the degree of the polynomial depends on the actual straylight. This can be determined only during the testing phase when first real data are available. Note that this algorithm will only be implemented in case such a contamination is visible.

(ssec:orderhandling)=
## Order detection and rectification
The algorithms for order detection and rectification are adopted from {cite}`pis02,pis21`. In brief, the selection of pixels that may belong to spectral {ac}`LSS` order is done by first smoothing each column and then selecting pixels above the median of the difference between the original and the smoothed column, i.e. pixel $(x,y)$ is selected if $$I(x,y) > \bar{I}(x,y) + \mathrm{Median} ( I(x,y) - \bar{I}(x,y) ) .$$ where $I$ is the intensity of the smoothed image, and $\bar{I}$ that of the unsmoothed image.

In the following a clustering analysis is performed, which associates connected groups of pixels. This is done scanning rows and columns and identifying neighbouring pixels selected in the previous step as belonging to the same cluster if $\delta x$ and $\delta y$ differ by at most 1. As spectral orders may be partitioned into different clusters because of e.g. detector defects, polynomial fits to the clusters are performed and the pairwise extensions of the fits to consecutive clusters are compared to identify which clusters are to be merged according to predefined criteria for the goodness of match. For each order, the detection algorithm yields a polynomial description of order location on the detector (the order center and its edges), an uncertainty estimate for the fitted polynomial, and the first and last columns to be used during spectrum extraction.

Order rectification is achieved using the PyReduce algorithm described by {cite}`pis21` that can account for both tilt and curvature of the slit image.

(ssec:wavecal)=
## Wavelength calibration strategy
The wavelength calibration (i.e. the pixel-to-wavelength relation) of the {ac}`LSS` modes is done in a two-step approach:

- First guess: The first guess is based on laser sources in the {ac}`WCU` and during commissioning. In the LM range, two fixed-frequency lasers ($@3.39$µm and $@5.26$µm) and one tuneable ($4.68....4.78$µm) is foreseen in the {ac}`WCU` to be taken on daily basis (cf. {cite}`METIS-calibration_plan`). In the N-band, a laser source will only be available during {ac}`AIT`. As we assume the instrument to be very stable, that approach should be sufficient to achieve a first guess solution for the low-resolution N-band spectroscopy.

- For the final calibration atmospheric lines are used in the recipes {rec}`metis_lm_lss_std`, {rec}`metis_n_lss_sci`, {rec}`metis_n_lss_std` and {rec}`metis_n_lss_sci`, which are used in the `pyreduce` package as reference frame.

- Optionally: the package `molecfit` in its newest version has a new function implemented, which allows a fine-tuning of the wavelength calibration by means of fitting atmospheric features. It is to be tested during commissioning, whether this step is required.

(ssec:aoslitloss)=
## Flux calibration / compensation for AO-induced slitlosses
Similar to the MICAD instrument, we expect significant slit losses induced by the broad wings of the {ac}`PSF`. In order get a first estimate on that effect we created a set of simulated {ac}`SCAO`-{ac}`PSF`s with `AnisoCado`[^1] incorporating three different turbulence profiles, the EsoMedian profile reflecting median conditions (seeing=0.67″, $30^\circ$ zenith distance, wind speed 10 m/s), and EsoQ1 and EsoQ4, representing the first (i.e. best) quartile of observing conditions (seeing=0.4″, $0^\circ$ zenith distance, wind speed 8.8 m/s), and the fourth (worst) quartile observing conditions (seeing=1.0″, $60^\circ$ zenith distance, wind speed 13 m/s), respectively. For each turbulence profile, we calculated a set of {ac}`PSF`s depending on the wavelength to cover the entire $L$, $M$, and $N$-bands with a wavelength step of 0.1$\mu$m. In addition, we varied the distance to the {ac}`NGS` as additional parameters between 0 and $10″\times10″$ with respect to the target position (cf. Fig. {ref}`fig:ngsoffsets`) as for the time being we assume that to be realistic values. The sizes of the {ac}`PSF`s were chosen to be $2048\times2048$ pixels covering a {ac}`FoV`$\approx10.5″\times10.5″$ for the L/M bands and $\approx13.2″\times13.2″$ for the N-band, respectively (cf. Tab. {ref}`tab:slit_props`).\

|  |  |  |  |  |  |  |  |  |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
|  | $\lambda_\textrm{min}$ | $\lambda_\textrm{cent}$ | $\lambda_\textrm{max}$ | pixel scale | Field-of- | Slit | Slit width$^b$ |  |
| Band | \[$\mu$m\] | \[$\mu$m\] | \[$\mu$m\] | \[mas/px\] | view$^a$ \[$″$\] | name | \[mas\] |  |
| L | 2.9 | 3.55 | 4.2 | 5.47 | $10.5″\times10.5″$ | A | 19.0 |  |
|  |  |  |  |  |  | B | 28.5 |  |
|  |  |  |  |  |  | C | 38.1 |  |
| M | 4.5 | 4.85 | 5.2 | 5.47 |  | A | 19.0 |  |
|  |  |  |  |  |  | B | 28.5 |  |
|  |  |  |  |  |  | C | 38.1 |  |
| N | 7.5 | 10.5 | 13.5 | 6.665 | $13.225″\times13.225″$ | D | 57.1 |  |
|  |  |  |  |  |  | E | 114.2 |  |

(tab:slit_props)=
Overview of the used slits in all three bands (data taken from Tabs. 4-2 and 4-3 in {cite}`METIS-system_analysis`).\
$^a$there are 64 / 28 masked pixels at each side of the H2RG/Geosnap detectors, therefore the {ac}`FoV` is slightly smaller than expected for a 2048-pixel detector.\
$^b$all slits have length 8000 mas.

Fig. {ref}`fig:scaopsfslits` shows as example the {ac}`PSF` for the EsoMedian turbulence profile at $4.20\mu$m for an {ac}`NGS`-distance of 0″ (i.e. the best case when the science target star can be used as guide star) with the three slits. The flux losses were calculated as the fraction of the {ac}`PSF` outside the slit area with respect to the entire {ac}`PSF`. The resulting slitlosses for the entire photometric bands for all slits are shown in Fig. {ref}`fig:slitlosses`. As expected, the slit losses are highest for the smallest slit A in the blue end of the $L$-band, when the {ac}`NGS` guide star is at the most distant location (up to $\sim60$ per cent). However, in praxi this slit will be rarely used, only applicable in cases where the spectral resolving power is more important than sensitivity. For the flux loss compensation one needs to determine the slitloss functions (shown in Fig. {ref}`fig:slitlosses`). This can be done in the same way as described above, requiring an appropriate {ac}`PSF` (cf. {item}`AO_PSF_MODEL`). Although it is beyond the scope of the {ac}`LSS` pipeline to create {ac}`PSF`s, the following approaches could be considered:

- {ac}`SCAO`-{ac}`PSF` simulation tools like `Anisocado` / `Tiptop`[^2] could be used to calculate appropriate Point Spread Functions by means of available data (e.g. {ac}`AO` telemetry / meteorological mesurements...) for the time of observation.

- These tools can be used to create a general set of {ac}`PSF`s covering a broad range of parameters like meteorological conditions / {ac}`NGS` distance etc to create a database of slitloss functions, from which the best fitting one will be selected (cf. next bullet).

- In case of a point sources as science target: We consider estimating the shape of the {ac}`PSF` by measuring the flux distribution along the slit (which should have a similar pattern as shown in Fig. {ref}`fig:scaopsfslits`c) ) in order to scale a simulated {ac}`PSF` by that to achieve a useful Point Spread Function or try to select one out of the general set (cf. previous bullet).

The best method for that will be evaluated at a later stage when more information on the available data (e.g. {ac}`AO` telemetry) is known.

```{figure} ../figures/LSS_CrtAlg_files/ngs_offsets.svg
:name: fig:ngsoffsets

Sketch of the used {ac}`NGS` offsets ($\Delta x=\Delta y=1″$) with respect to the science target and the slits
```

```{figure} ../figures/LSS_CrtAlg_files/SCAOPSF_L-band_4.20mum_slits_ABC_0x0_shift.png
:name: fig:scaopsfslits

Panel (a): {ac}`SCAO`-{ac}`PSF` at $4.20\,\mu$m with overlaid slits $A$, $B$, and $C$; Panel (b): Zoom to central region shown in panel (a); Panel (c): Central {ac}`PSF` peak at row \#1024 with the limits of the three respective slits $A$, $B$, and $C$.
```

```{figure} ../figures/LSS_CrtAlg_files/METIS_slitlosses.svg
:name: fig:slitlosses

$L$, $M$, and $N$-band slit losses as function of the wavelengths for all slits.
```

(sec:fospectro)=
## Object extraction and faint object spectroscopy
The object spectra will be extracted using the optimal extraction described by {cite}`pis21` in order to maximized the {ac}`SNR`. Faint objects will lead to additional requirements for the observation and the data reduction. For the target acquisition a blind offset from a reference source might become necessary in case the actual object cannot be detected directly. For the data reduction, manual interaction with the user is expected to be necessary to define the target position along the slit since automatic object detection algorithms (e.g. optimal extraction rely on a certain {ac}`SNR`. This will be implemented as interactive actor in Reflex (or ESO-DPS).

[^1]: <https://anisocado.readthedocs.io/en/latest/>

[^2]: <https://github.com/astro-tiptop/TIPTOP>
