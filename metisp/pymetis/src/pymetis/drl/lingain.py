from cpl.core import Msg
from cpl.core import Mask as CplMask, Image as CplImage, ImageList as CplImageList
import cpl
from hdrl.core import Image as HdrlImage, ImageList as HdrlImageList
import copy

from typing import Literal, Optional

def limit_flux_image_cpl(image: CplImage, satlimit=20000) -> (CplImage, CplMask):
    """
    Limit the flux in a single raw image to the saturation limit.

    Parameters
    ----------
    image : CplImage
        raw image to limit [ADU]
    satlimit : float
        saturation limit [ADU]

    Returns
    -------
    image : CplImage
        raw image, limit to saturation limit [ADU]
    lim_mask : CplMask
        bpm of saturated pixels
    """

    bpm=image.bpm # grab the existing bad pixel map.
    lim_mask=cpl.core.Mask(2048,2048) # define empty mask
    lim_mask.threshold_image(image,lo_cut=-9999,hi_cut=satlimit,inval=0) # set the mask with the saturated values being "True"

    image.threshold(hi_cut=satlimit,assign_hi_cut=satlimit,lo_cut=-9999,assign_lo_cut=-9999) # threshold these values in the cpl image. keep negative values the same

    image.reject_from_mask(lim_mask | bpm) # put the mask back into the hdrl image with the old mask (maybe this | is superfluous)

    return image, lim_mask

def limit_flux(images, satlimit=20000) -> (CplImageList | CplImage, CplMask):
    """
    Limit the flux in a single raw image to the saturation limit.

    Parameters
    ----------
    images : CplImageList | CplImage
        raw image to limit [ADU]
    satlimit : float
        saturation limit [ADU]

    Returns
    -------
    images : CplImageList | CplImage
        raw image, limit to saturation limit [ADU]
    lim_masks : CplMask
        bpm of saturated pixels
    """
    lim_masks=[]
    if isinstance(images, CplImageList):
        Msg.info("limit_flux",f"Truncating raw image(s) to saturation limit.")
        for i, image in enumerate(images):
            images[i], lim_mask = limit_flux_image_cpl(image, satlimit)
            lim_masks.append(lim_mask)
    elif isinstance(images, CplImage):
        Msg.info("limit_flux",f"Truncating raw image(s) to saturation limit.")
        images, lim_mask  = limit_flux_image_cpl(images, satlimit)
        lim_masks.append(lim_mask)
    else:
        raise ValueError(f"Unknown input type {type(images)}")

    return images, lim_masks

def correct_nonlinearity_image_hdrl(image: HdrlImage, linearity_map: HdrlImageList) -> HdrlImage:
    """
    Correct a single raw image for non-linearity

    Parameters
    ----------
    image : HdrlImage
        raw image to correct [ADU]
    linearity_map : HdrlImageList
        polynomial linearity coefficients and their errors

    Returns
    -------
    corrected_image : HdrlImage
        linearity corrected image [ADU]
    """

    for n, i in enumerate(range(len(linearity_map))[::-1]): # i follows the index from last to first array index, while n follows the power from low to high (python polyfit puts the constant component last)
        if n == 0: # only use constant term for power n=0: a[i]*flux**0
            correction_hdrl = copy.deepcopy(linearity_map[i]) # a[i] for n=0
        else: # for powers n>0 add: a[i]*flux**n

            image_pow = image.pow_scalar_create(exponent=(n,0)) # flux**n (without error on the exponent)

            image_pow.mul_image(linearity_map[i]) # flux**n * a[i]
            correction_hdrl.add_image(image_pow) # add flux**n * a[i] to previous sum

    corrected_image = image.div_image_create(correction_hdrl) # TODO maybe the whole problem, including the linearity characterization needs to be inverted so we do not do divisions but multiplications in this step. To avoid divide by zero. But maybe this just moves the divide by zero to another part of the code.

    return corrected_image

def correct_gain(images: HdrlImageList | HdrlImage, gain: (float, float)
                 ) -> HdrlImageList | HdrlImage:
    """
    Correct raw image list for gain.

    Parameters
    ----------
    images : HdrlImageList | HdrlImage
        List of linearized images [ADU] to correct for gain
    gain : tuple of floats
        Gain and error [e/ADU]

    Returns
    -------
    corrected_images : HdrlImageList | HdrlImage
        List of gain-corrected images [e]
    """

    if isinstance(images, HdrlImageList) | isinstance(images, HdrlImage):
        Msg.info("correct_gain",f"Correct linearized image(s) for gain")
        images.mul_scalar(gain)
    else:
        raise ValueError(f"Unknown input type {type(images)}")
    return images

def correct_nonlinearity(images: HdrlImageList | HdrlImage,
        linearity_map: HdrlImageList,
    ) -> HdrlImageList | HdrlImage:
    """
    Correct raw image list for non-linearity.

    Parameters
    ----------
    images : HdrlImageList | HdrlImage
        List of raw images or single raw image [ADU] to correct for non-linearity
    linearity_map : HdrlImageList
        Map of polynomial linearity coefficients and their errors

    Returns
    -------
    corrected_images : HdrlImageList | HdrlImage
        List of raw images or single raw image [ADU], now corrected for non-linearity
    """

    if isinstance(images, HdrlImageList):
        Msg.info("correct_nonlinearity",f"Correcting raw images for non-linearity")
        for i, image in enumerate(images):
            images[i] = correct_nonlinearity_image_hdrl(image, linearity_map)
    elif isinstance(images, HdrlImage):
        Msg.info("correct_nonlinearity",f"Correcting raw image for non-linearity")
        images = correct_nonlinearity_image_hdrl(images, linearity_map)
    else:
        raise ValueError(f"Unknown input type {type(images)}")


    return images
