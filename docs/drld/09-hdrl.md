(sec:hdrl_algorithms)=
# HDRL algorithms
The METIS {ac}`DRS` will make good use of {ac}`HDRL` functions and data structures, not the least by relying on its built-in error-propagation. The recipe descriptions (Ch. {ref}`sec:pipeline_recipes`) also list the functions that will be used.

Please note: It is expected that the following lists of HDRL functions will be expanded during the implementation phase to reflect the list of functions actually used by the pipeline.

(ssec:hdrlcommon)=
## HDRL functions common to all modes
The use of following HDRL functions is common to all the reduction modes of METIS:

- `hdrl_bpm_3d_compute`

- `hdrl_bpm_fit_compute`

- `hdrl_imagelist_collapse`

- `hdrl_imagelist_mult_scalar`

- `hdrl_imagelist_sub_image`

- `hdrl_persistence_compute`

(ssec:hdrlimg)=
## HDRL for IMG
We will use the following {ac}`HDRL` functions for the imaging pipeline:

- `hdrl_catalogue_create`

- `hdrl_strehl_compute`

We do not foresee a need for new {ac}`HDRL` algorithms for imaging parts of the {ac}`DRS`.

(ssec:hdrllss)=
## HDRL for LSS
We are currently intending the usage of the following {ac}`HDRL` algorithms for spectroscopy whenever applicable:

- `hdrl_spectrum1D_resample` ; : Resampling of 1D spectra

- `hdrl_efficiency_compute` ; : For monitoring the system’s health and performance we intend to use this built-in function to compute the efficiency of the {ac}`LSS` spectroscopic mode.

- `hdrl_response_compute()` ; : This function provides a 1D response as function of the wavelength.

- `hdrl_utils_airmass()`

Nowadays there are well developed algorithms available for spectroscopy-specific tasks, which are already in use in ESO pipelines (e.g. CRIRES+) and which can be generalized to be used in the {ac}`HDRL`. This especially applies to algorithms developed by Piskunov and collaborators ({cite}`pis21`, {cite}`pis02`). We therefore recommend including their following algorithms into the {ac}`HDRL`:

- flatfield normalisation

- curvature determination

- slit decomposition

- wavelength calibration

- continuum normalisation

As some of these algorithms are already implemented in the {ac}`CRIRES`+ pipeline and are therefore already based on {ac}`CPL` an inclusion into {ac}`HDRL` should be possible.

(ssec:hdrllms)=
## HDRL for IFU
In addition to the HDRL functions listed in section {ref}`ssec:hdrlcommon`, we will also investigate how applicable the following functions are for the METIS IFU reduction algorithms:

- `hdrl_resample_imagelist_to_table`

- `hdrl_resample_compute`

Similar to the LSS above, the reduction of the IFU will rely on the algorithms from the {ac}`CRIRES` pipeline, as shown for the distortion correction algorithm in Ch. {ref}`ssec:criticalwavelengthanddistortionifu` where this pipeline directly gets applied to METIS simulations.

The METIS {ac}`DRS` will benefit from the availability of such routines in the ESO-HDRL.
