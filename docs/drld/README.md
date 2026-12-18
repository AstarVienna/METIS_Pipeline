# METIS Data Reduction Library Design (DRLD), next to the code

This folder is the DRLD (ESO document E-REP-AST-MET-1006) as MyST Markdown. Recipes, data items, QC parameters,
association maps and keyword tables are **not** written here. Directives name them, and a renderer draws them
from `pymetis` and the EDPS workflows. The prose explains what the code does not: design, algorithms, rationale.
This way there is one source per fact.

- **Web:** the DRLD tab of the Pipeline page on https://metis-pip.univie.ac.at/ renders this folder with the
  catalogue extracted from `pymetis`.
- **Local build:** `uv run --with sphinx --with myst-parser --with sphinxcontrib-bibtex sphinx-build -b html
  docs/drld docs/drld/_build/html`. The directives are stubs for now (`_ext/drld_stub.py`). A Sphinx extension that
  renders them from `pymetis` (and the PDF via `-b latex`) is the next step.

The converted text comes from METIS_DRLD at commit 605e9d6, in the retrofitted copy of branch `mb/drld-document`.
`CONVERSION.md` reports what was converted and what still needs review. The converter is
`scripts/drld_to_myst.py` in the pip_dev_env workspace.

The released PDFs, the requirements compliance matrix, the development plan and the ESO document control stay
in the METIS_DRLD repository.

## Conventions

### Roles (inline, replace the LaTeX macros)

| Markdown | LaTeX it replaces | Links to |
|---|---|---|
| ``{rec}`metis_det_dark` `` | `\REC` | the recipe |
| ``{item}`MASTER_DARK_2RG` `` | `\RAW` `\PROD` `\STATCALIB` `\EXTCALIB` `\PAR` | the data item |
| ``{qc}`QC DARK MEAN` `` | `\QC` | the QC parameter |
| ``{drl}`metis_determine_dark` `` | `\DRL` | the DRL function (prose) |
| ``{wkf}`metis_lm_img_wkf` `` | – | the EDPS workflow |
| ``{tpl}`METIS_gen_cal_dark` `` | `\TPL` | the observing template |
| ``{req}`METIS-5997` `` | `\REQ` | the requirement in Polarion |
| ``{fits}`DET.DIT` `` | `\FITS` | the FITS keyword |
| ``{ac}`ADC` `` | `\ac` | the glossary |

Use `{ref}`, `{eq}`, `{cite}` (keys in `references.bib`) and `{doc}` as usual in MyST.

### Directives (blocks drawn from the code)

````markdown
```{recipe} metis_det_dark
```
```{item} MASTER_DARK_2RG
```
```{qc} QC DARK MEAN
```
```{assomap} metis_lm_lss_wkf
:part: calib

Caption text.
```
```{dpr-table}
```
```{matched-keywords}
```
````

Text that only describes a recipe or an item belongs in the code (`Recipe._long_description`, `DataItem`
descriptions). Once it is there, delete the paragraph here; the directive shows it.

### Planned things (in the design, not yet in `pymetis`)

`````markdown
````{planned-recipe} metis_ifu_adi_cgrph
:reason: no such recipe in pymetis

Purpose
:   Classical ADI post processing for APP/CVC/RAVC coronagraphs with IFU
````
`````

`planned-item` and `planned-qc` work the same way. The renderer draws them grey, and warns once the code has
the object. At that point replace the block with the generated directive.
