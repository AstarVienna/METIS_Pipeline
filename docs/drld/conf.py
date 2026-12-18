# Sphinx configuration for the METIS Data Reduction Library Design (MyST Markdown).
#   uv run --with sphinx --with myst-parser --with sphinxcontrib-bibtex \
#       sphinx-build -b html docs/drld docs/drld/_build/html
# The roles and directives that draw recipes, data items, QC parameters and association maps from pymetis
# are stubs for now (_ext/drld_stub.py): they render a placeholder naming the object. The interactive
# version is the DRLD tab of the Pipeline page on https://metis-pip.univie.ac.at/.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "_ext"))

project = "METIS Data Reduction Library Design"
author = "METIS pipeline team"
extensions = ["myst_parser", "sphinxcontrib.bibtex", "drld_stub"]
myst_enable_extensions = ["dollarmath", "amsmath", "deflist", "colon_fence", "html_image"]
myst_heading_anchors = 3
bibtex_bibfiles = ["references.bib"]
bibtex_reference_style = "label"
exclude_patterns = ["_build", "CONVERSION.md", "README.md"]
suppress_warnings = ["myst.xref_missing", "ref.ref"]
html_theme = "alabaster"
# the DRLD's maths macros (METIS_DRLD.tex); the web page defines the same ones for KaTeX
mathjax3_config = {"tex": {"macros": {"mat": [r"\mathbf{#1}", 1], "abs": [r"\lvert#1\rvert", 1],
                                      "micron": r"\mu\mathrm{m}"}}}
