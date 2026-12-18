"""Stub roles and directives of the DRLD Markdown, so the docs build without pymetis.

The real implementation renders from pymetis (recipes, data items, QC parameters) and the EDPS workflows
(association maps, keyword tables). Until then each directive shows a placeholder naming the object.
"""
from docutils import nodes
from docutils.parsers.rst import Directive, directives

ROLES = {"rec": "recipe", "item": "data item", "qc": "QC parameter", "drl": "DRL function", "wkf": "workflow",
         "tpl": "template", "req": "requirement", "fits": "FITS keyword", "ac": "acronym"}
GENERATED = ["recipe", "item", "qc", "assomap", "calib-matrix", "dpr-table", "matched-keywords", "items", "qc-list"]
PLANNED = ["planned-recipe", "planned-item", "planned-qc"]
REQ_URL = "https://polarion.astron.nl/polarion/#/project/METIS/workitem?id="


def make_role(kind):
    def role(name, rawtext, text, lineno, inliner, options=None, content=None):
        if kind == "requirement":
            return [nodes.reference(rawtext, text, refuri=REQ_URL + text)], []
        node = nodes.literal(rawtext, text, classes=["drld-" + kind.replace(" ", "-")])
        return [node], []
    return role


class Generated(Directive):
    optional_arguments = 1
    final_argument_whitespace = True
    has_content = True
    option_spec = {"part": directives.unchanged}

    def run(self):
        what = self.name + (" " + self.arguments[0] if self.arguments else "")
        box = nodes.admonition(classes=["drld-generated"])
        box += nodes.title(text=f"Generated from pymetis: {what}")
        if self.content:
            self.state.nested_parse(self.content, self.content_offset, box)
        return [box]


class Planned(Directive):
    required_arguments = 1
    final_argument_whitespace = True
    has_content = True
    option_spec = {"reason": directives.unchanged}

    def run(self):
        box = nodes.admonition(classes=["drld-planned"])
        box += nodes.title(text=f"Planned ({self.name[8:]}): {self.arguments[0]}")
        if "reason" in self.options:
            box += nodes.paragraph(text=f"Not in pymetis yet: {self.options['reason']}.")
        self.state.nested_parse(self.content, self.content_offset, box)
        return [box]


def setup(app):
    for r, kind in ROLES.items():
        app.add_role(r, make_role(kind))
    for d in GENERATED:
        app.add_directive(d, Generated)
    for d in PLANNED:
        app.add_directive(d, Planned)
    return {"parallel_read_safe": True}
