(sec:pipeline_recipes)=
# Pipeline Recipes / CPL Plugins
All functionality of the METIS pipeline is provided through *recipes*, i.e. CPL plugins that run in the contexts that ESO tools provide. The only dependencies are the ESO libraries CPL and HDRL (including their respective dependencies), and the ESO workflow system. This is in accordance with {cite}`1618` and fulfills requirements {req}`METIS-6058` and its parts {req}`METIS-6059`, {req}`METIS-6060` and {req}`METIS-5945`.

Throughout this document we use the following color scheme for the recipe workflows:

![](../figures/colour_legend.svg)

```{toctree}
:maxdepth: 2

recipes-detector
recipes-imaging-lm
recipes-imaging-n
recipes-lss-lm
recipes-lss-n
recipes-ifu-lm
recipes-adi
recipes-technical
```
