(ssec:algo_app_imaging)=
# High-contrast imaging with the apodizing phase plate
LM-band imaging data taken with the apodizing phase plate undergo the same basic reduction as standard imaging data.

1.  Locate the positions of the PSFs with respect to each other (dither correction). This is primarily done through the {ac}`WFS-FS` position information. The positions of the PSFs are also measured in the images themselves as a verification.

2.  Center the leakage PSF in the frames.

3.  Extract the coronagraphic PSFs and combine them into a single cube (see Fig. {ref}`fig:app_psf_combine`). This combined cube has an almost continuous 360° dark zone with a narrow brighter strip in between the original 180° dark zones, which is included in the static mask of step 6.

4.  Median combine the cube to obtain the reference PSF image.

5.  Subtract PSF image from all layers of the cube.

6.  Derotate all layers to correct for field rotation, taking into account a static mask to reject noisy border regions of the dark zones.

7.  Sum the layers to obtain final image. Intermediate data products are also provided.

Additionally a reduction process where the two PSFs are handled separately also works. This will use the same approach however the mask will cover a larger angular extent.

```{figure} ../figures/APP_psf_combination.png
:name: fig:app_psf_combine

Combination of the coronagraphic PSFs of APP observations into a single PSF with nearly 360° dark zones. The bright horizontal stripes through the peak of the PSF will be masked for ADI post-processing.
```
