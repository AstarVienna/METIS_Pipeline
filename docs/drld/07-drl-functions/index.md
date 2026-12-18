(sec:drl_functions)=
# DRL Functions
All functions, plugins, macros and data types will be documented using *Doxygen* which is the standard documentation tool for CPL, HDRL and ESO pipelines. The reference manual for the pipeline system is created automatically from the Doxygen strings. This fulfills {req}`METIS-9355`.

In the function descriptions we have used `metis_image` and `metis_imagelist` instead of `hdrl_image` and `hdrl_imagelist` for functions which handle processed data, to indicate that the function inputs and outputs will not be a single hdrl_image, due to the need to pass the 32-bit data quality flag, as described in Section {ref}`sssec:metisimageformat`. A metis_image will consist of an hdrl_image and a cpl_image, containing the DATA and NOISE extensions, and QUALITY extension, respectively.

```{toctree}
:maxdepth: 2

detector-drl-functions
ifu-drl-functions
img-drl-functions
lss-drl-functions
adi-drl-functions
```
