(sec:drl_data_structures)=
# DRL Data Items and Structures
This Section describes the C Data Items and Data Structures that represent inside the C code the FITS input and output files of the recipes. {ac}`METIS` follows the approach by MATISSE {cite}`MATISSE-DRLD`, as suggested by the Dataflow for ESO Observatories Deliverables Standard {cite}`1618`. The conversion between data structures and {ac}`FITS` files and vice versa will be implemented using the abstractions provided by {ac}`CPL` and {ac}`HDRL`.

Clarification of the terms used (see also {cite}`hdrl-manual`):

- `cpl_propertylist`: Key-value pairs like {ac}`FITS` headers.

- `cpl_image`: Representation of an image using two arrays of pixels: data, and bad pixels.

- `cpl_imagelist`: List of `cpl_image`s.

- `cpl_table`: Tabular data like a catalog.

- `hdrl_image`: Higher level image, with three pixel arrays per image: data, uncertainty, and data quality. The `hdrl_image` will be used as primary structures to contain image data, because the three pixel arrays map very well to the imaging file formats.

- `hdrl_imagelist`: List of `hdrl_image`s.

- `*`: Pointer to a single instance of a type.

- `* some_type[]`: Pointer to a list of instances of a type.

E.g.

- `cpl_propertylist * keywords: Primary keywords`: a pointer to the `cpl_propertylist` that holds the {ac}`FITS` headers of the primary extension,

- `cpl_propertylist * extkeywords[]: Extension keywords`: a pointer to a list of pointers to `cpl_propertylist` instances that hold the {ac}`FITS` headers for each extension,

- `hdrl_image * image: Image`: a pointer to a `hdrl_image` instance holding the one image (for the single detector in N and LM, or spanning all detectors for the IFU) of this structure,

- `hdrl_imagelist * images: Images`: a pointer to a `hdrl_imagelist` instance holding all the images (one for each detector) of this structure.

There are {ac}`DRL` functions for creating, deleting, saving and loading data for each {ac}`DRL` data structure when applicable (Sections {ref}`sec:drl_functions_ifu`, {ref}`sec:drl_functions_img`, and {ref}`sec:drl_functions_lss`).

```{toctree}
:maxdepth: 2

caldb-data-items
lms-data-items
img-data-items
lss-data-items
adi-data-items
```
