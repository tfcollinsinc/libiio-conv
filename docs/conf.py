# SPDX-License-Identifier: MIT
# Sphinx configuration: python -m sphinx -W -b html docs docs/_build/html

project = "libiio-conv"
author = "libiio-conv contributors"
copyright = "2026, libiio-conv contributors"

# githubpages writes .nojekyll, without which Pages does not serve _static/.
# adi_doctools provides the cosmic theme of the ADI doc sites (as pyadi-iio).
extensions = ["myst_parser", "sphinx.ext.githubpages", "sphinxcontrib.mermaid", "adi_doctools"]
needs_extensions = {"adi_doctools": "0.4.21"}
source_suffix = {".md": "markdown"}
root_doc = "index"

# Development notes (specs, plans) are not part of the published pages.
exclude_patterns = ["_build", "superpowers", "requirements.txt"]

# Anchors for "#heading" links, as GitHub generates them.
myst_heading_anchors = 3

html_theme = "cosmic"
html_title = "libiio-conv"
