from edps import classification_rule
from . import metis_keywords as metis_kwd

# Detector linearity calibration classification
detlin_2rg_raw_class = classification_rule("DETLIN_2RG_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DETLIN",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

# Dark frame calibration classification
dark_2rg_raw_class = classification_rule("DARK_2RG_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DARK",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

lm_distortion_raw_class = classification_rule("LM_DISTORTION_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DISTORTION",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

lm_wcu_off_raw_class = classification_rule("LM_WCU_OFF_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DARK,WCUOFF",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })


# Lamp flat calibration classification
lm_flat_lamp_raw_class = classification_rule("LM_FLAT_LAMP_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "FLAT,LAMP",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

# Twilight flat calibration classification
lm_flat_twilight_raw_class = classification_rule("LM_FLAT_TWILIGHT_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "FLAT,TWILIGHT",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

# Science observation classification
lm_image_sci_raw_class = classification_rule("LM_IMAGE_SCI_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "OBJECT",
     metis_kwd.dpr_tech: "IMAGE,LM",
     metis_kwd.ins_mode: "IMG_LM",
    })

lm_image_sky_raw_class = classification_rule("LM_IMAGE_SKY_RAW",
    {metis_kwd.instrume: "METIS",
     # DPR.CATG can be either CALIB or SCIENCE.
     # metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "SKY",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

lm_image_std_raw_class = classification_rule("LM_IMAGE_STD_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "STD",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

lm_off_axis_psf_raw = classification_rule("LM_OFF_AXIS_PSF_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "PSF,OFFAXIS",
     metis_kwd.dpr_tech: "IMAGE,LM",
    })

# ------- N BAND CLASSIFICATIONS -----------


# Detector linearity calibration classification
detlin_geo_raw_class = classification_rule("DETLIN_GEO_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DETLIN",
     metis_kwd.dpr_tech: "IMAGE,N",
    })

# Dark frame calibration classification
dark_geo_raw_class = classification_rule("DARK_GEO_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DARK",
     metis_kwd.dpr_tech: "IMAGE,N",
    })

n_distortion_raw_class = classification_rule("N_DISTORTION_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DISTORTION",
     metis_kwd.dpr_tech: "IMAGE,N",
    })

n_wcu_off_raw_class = classification_rule("N_WCU_OFF_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "DARK,WCUOFF",
     metis_kwd.dpr_tech: "IMAGE,N",
    })


# Lamp flat calibration classification
n_flat_lamp_raw_class = classification_rule("N_FLAT_LAMP_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "FLAT,LAMP",
     metis_kwd.dpr_tech: "IMAGE,N",
    })

# Twilight flat calibration classification
n_flat_twilight_raw_class = classification_rule("N_FLAT_TWILIGHT_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "FLAT,TWILIGHT",
     metis_kwd.dpr_tech: "IMAGE,N",
    })

# Science observation classification
n_image_sci_raw_class = classification_rule("N_IMAGE_SCI_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "OBJECT",
     metis_kwd.dpr_tech: "IMAGE,N",
    })

n_image_sky_raw_class = classification_rule("N_IMAGE_SKY_RAW",
    {metis_kwd.instrume: "METIS",
     # DPR.CATG can be either CALIB or SCIENCE.
     # metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "SKY",
     metis_kwd.dpr_tech: "IMAGE,N",
    })

n_image_std_raw_class = classification_rule("N_IMAGE_STD_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_type: "STD",
     metis_kwd.dpr_tech: "IMAGE,N",
    })



# Flux standard catalog classification
fluxstd_catalog_class = classification_rule("FLUXSTD_CATALOG",
     {"instrume": "METIS",
      metis_kwd.pro_catg: "FLUXSTD_CATALOG",
    })

# Pinhole table classification
pinhole_table_class = classification_rule("PINHOLE_TABLE",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "PINHOLE_TABLE",
    })

# --- IFU Classifications ---

badpix_map_ifu_class = classification_rule("BADPIX_MAP_IFU",
                                   {"instrume": "METIS",
                                    "pro.catg": "BADPIX_MAP_det",
                                    })

detlin_ifu_raw_class = classification_rule("DETLIN_IFU_RAW",
                                   {"instrume": "METIS",
                                    "dpr.catg": "CALIB",
                                    "dpr.type": "DETLIN",
                                    "dpr.tech": "IFU",                                    
                                    })

gain_map_ifu_class = classification_rule("GAIN_MAP_IFU",
                                     {"instrume": "METIS",
                                      "pro.catg": "GAIN_MAP_IFU",
                                      })

linearity_ifu_class = classification_rule("LINEARITY_IFU",
                                    {"instrume": "METIS",
                                     "pro.catg": "LINEARITY_IFU",
                                    })

dark_ifu_raw_class = classification_rule("DARK_IFU_RAW",
                                    {"instrume": "METIS",
                                     "dpr.catg": "CALIB",
                                     "dpr.tech": "IFU",
                                     "dpr.type": "DARK",
                                     })

ifu_distortion_raw_class = classification_rule("IFU_DISTORTION_RAW",
                                       {"instrume": "METIS",
                                        "dpr.catg": "CALIB",
                                        "dpr.tech": "IFU",
                                        "dpr.type": "DISTORTION",
                                        })

ifu_wave_raw_class = classification_rule("IFU_WAVE_RAW",
                                 {"instrume": "METIS",
                                  "dpr.catg": "CALIB",
                                  "dpr.tech": "IFU",
                                  "dpr.type": "WAVE",
                                  })

ifu_wavecal_class = classification_rule("IFU_WAVECAL",
                                     {"pro.catg": "IFU_WAVECAL",
                                     })

ifu_wavecal_tab_class = classification_rule("IFU_WAVECAL_TAB",
                                     {"pro.catg": "IFU_WAVECAL_TAB",
                                     })

ifu_rsrf_raw_class = classification_rule("IFU_RSRF_RAW",
                                 {"instrume": "METIS",
                                  "dpr.catg": "CALIB",
                                  "dpr.tech": "IFU",
                                  "dpr.type": "RSRF",
                                 })

ifu_wcu_off_raw_class = classification_rule("IFU_WCU_OFF_RAW",
                                        {"instrume": "METIS",
                                         "dpr.catg": "CALIB",
                                         "dpr.tech": "IFU",
                                         "dpr.type": "DARK,WCU_OFF",
                                         })

ifu_rsrf_class = classification_rule("RSRF_IFU",
                                      {"pro.catg": "RSRF_IFU",
                                       })

ifu_std_raw_class = classification_rule("IFU_STD_RAW",
                                {"instrume": "METIS",
                                 "dpr.catg": "CALIB",
                                 "dpr.tech": "IFU",
                                 "dpr.type": "STD",
                                 })

ifu_sky_raw_class = classification_rule("IFU_SKY_RAW",
                                    {"instrume": "METIS",
                                     "dpr.catg": "CALIB",
                                     "dpr.tech": "IFU",
                                     "dpr.type": "SKY",
                                     })

ifu_sci_raw_class = classification_rule("IFU_SCI_RAW",
                                {"instrume": "METIS",
                                 "dpr.catg": "SCIENCE",
                                 "dpr.tech": "IFU",
                                 "dpr.type": "OBJECT",
                                 })

persistence_map_class = classification_rule("PERSISTENCE_MAP",
                                        {"instrume": "METIS",
                                         "pro.catg": "PERSISTENCE_MAP",
                                         })

master_dark_ifu_class = classification_rule("MASTER_DARK_IFU",
                                        {"instrume": "METIS",
                                         "pro.catg": "MASTER_DARK_IFU",
                                         })

ifu_distortion_table_class = classification_rule("IFU_DISTORTION_TABLE",
                                                 {"instrume": "METIS",
                                                  "pro.catg": "IFU_DISTORTION_TABLE",
                                              })


ifu_sci_combined_class = classification_rule("IFU_SCI_COMBINED",
                                {"instrume": "METIS",
                                 "pro.catg": "IFU_SCI_COMBINED",
                                 })

ifu_sci_reduced_class = classification_rule("IFU_SCI_REDUCED",
                                       {"instrume": "METIS",
                                        "pro.catg": "IFU_SCI_REDUCED",
                                        })

ifu_std_combined_class = classification_rule("IFU_STD_COMBINED",
                                     {"instrume": "METIS",
                                      "pro.catg": "IFU_STD_COMBINED",
                                      })

lsf_kernel_class = classification_rule("LSF_KERNEL",
                                       {"instrume": "METIS",
                                        "pro.catg": "LSF_KERNEL",
                                        })

atm_profile_class = classification_rule("ATM_PROFILE",
                                        {"instrume": "METIS",
                                         "pro.catg": "ATM_PROFILE",
                                         })

ifu_telluric_class =classification_rule("IFU_TELLURIC",
                                        {"instrume": "METIS",
                                         "pro.catg": "IFU_TELLURIC",
                                         })

flux_tab_class = classification_rule("FLUXCAL_TAB",
                                     {"instrume": "METIS",
                                      "pro.catg": "FLUXCAL_TAB",
                                      })


# ----- LM LSS Classifications -----

# Slitloss files (TODO: Check the difference to STATIC ones - doubly defined??  Also check whether img or lss mode)
lm_adc_slitloss_raw_class = classification_rule("LM_ADC_SLITLOSS_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,LM",
     metis_kwd.dpr_type: "SLITLOSS",
    })

# RSRF / FLATFIELDS 
lm_lss_rsrf_raw_class = classification_rule("LM_LSS_RSRF_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,LM",
     metis_kwd.dpr_type: "FLAT,LAMP",
    })

# RSRF pinhole frames 
lm_lss_rsrf_pinh_raw_class = classification_rule("LM_LSS_RSRF_PINH_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,LM",
     metis_kwd.dpr_type: "FLAT,LAMP,PINH",
    })

# Wavelength calib files (WCU laser sources)
lm_lss_wave_raw_class = classification_rule("LM_LSS_WAVE_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,LM",
     metis_kwd.dpr_type: "WAVE",
    })

# Standard stars raw
lm_lss_std_raw_class = classification_rule("LM_LSS_STD_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,LM",
     metis_kwd.dpr_type: "STD",
    })

# Science observations in LSS mode
lm_lss_sci_raw_class = classification_rule("LM_LSS_SCI_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "OBJECT",
     metis_kwd.dpr_tech: "LSS,LM",
    })

lm_lss_sky_raw_class = classification_rule("LM_LSS_SKY_RAW",
    {metis_kwd.instrume: "METIS",
     # DPR.CATG can be either CALIB or SCIENCE.
     # metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "SKY",
     metis_kwd.dpr_tech: "LSS,LM",
    })

# LM LSS final product (1D flux)
lm_lss_sci_flux_1d_class = classification_rule("LM_LSS_SCI_FLUX_1D",
    {metis_kwd.instrume: "METIS",
     metis_kwd.pro_catg: "LM_LSS_SCI_FLUX_1D",
    })

# Static / external calibration products
# Atmospheric line catalogue
atm_line_cat_class = classification_rule("ATM_LINE_CAT",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "ATM_LINE_CAT",
    })

# Table with WCU laser wavelengthes
laser_tab_class = classification_rule("LASER_TAB",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LASER_TAB",
    })

# Catalogue of standard stars
ref_std_cat_class = classification_rule("REF_STD_CAT",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "REF_STD_CAT",
    })

# Distortion solution
lm_lss_dist_sol_class = classification_rule("LM_LSS_DIST_SOL",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_LSS_DIST_SOL",
    })

# First wavelength calibration guess
lm_lss_wave_guess_class = classification_rule("LM_LSS_WAVE_GUESS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_LSS_WAVE_GUESS",
    })

# Static PSF model
ao_psf_model_class = classification_rule("AO_PSF_MODEL",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "AO_PSF_MODEL",
    })

# ADC Slitloss file
lm_adc_slitloss_class = classification_rule("LM_ADC_SLITLOSS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_ADC_SLITLOSS",
    })

# Static GAIN map
gain_map_h2rg_class = classification_rule("GAIN_MAP_2RG",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "GAIN_MAP_2RG",
    })

# Linearity file
linearity_h2rg_class = classification_rule("LINEARITY_2RG",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LINEARITY_2RG",
    })

# Bad pixel map
badpix_map_h2rg_class = classification_rule("BADPIX_MAP_2RG",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "BADPIX_MAP_2RG",
    })

# Synthetic transmission for the LM LSS mode
lm_synth_trans_class = classification_rule("LM_SYNTH_TRANS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_SYNTH_TRANS",
    })

# Table for best-fit molecfit parameters
mf_best_fit_tab_class = classification_rule("MF_BEST_FIT_TAB",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MF_BEST_FIT_TAB",
    })


# ----- N LSS Classifications -----

# Slitloss files (TODO: Check the difference to STATIC ones - doubly defined??  Also check whether img or lss mode)
n_adc_slitloss_raw_class = classification_rule("N_ADC_SLITLOSS_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,N",
     metis_kwd.dpr_type: "SLITLOSS",
    })

# RSRF / FLATFIELDS 
n_lss_rsrf_raw_class = classification_rule("N_LSS_RSRF_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,N",
     metis_kwd.dpr_type: "FLAT,LAMP",
    })

# RSRF pinhole frames 
n_lss_rsrf_pinh_raw_class = classification_rule("N_LSS_RSRF_PINH_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,N",
     metis_kwd.dpr_type: "FLAT,LAMP,PINH",
    })

# Wavelength calib files (WCU laser sources)
n_lss_wave_raw_class = classification_rule("N_LSS_WAVE_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,N",
     metis_kwd.dpr_type: "WAVE",
    })

# Standard stars raw 
n_lss_std_raw_class = classification_rule("N_LSS_STD_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "CALIB",
     metis_kwd.dpr_tech: "LSS,N",
     metis_kwd.dpr_type: "STD",
    })

# Science observations raw
n_lss_sci_raw_class = classification_rule("N_LSS_SCI_RAW",
    {metis_kwd.instrume: "METIS",
     metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "OBJECT",
     metis_kwd.dpr_tech: "LSS,N",
    })

n_lss_sky_raw_class = classification_rule("N_LSS_SKY_RAW",
    {metis_kwd.instrume: "METIS",
     # DPR.CATG can be either CALIB or SCIENCE.
     # metis_kwd.dpr_catg: "SCIENCE",
     metis_kwd.dpr_type: "SKY",
     metis_kwd.dpr_tech: "LSS,N",
    })

# N LSS product
n_lss_sci_flux_1d_class = classification_rule("N_LSS_SCI_FLUX_1D",
    {metis_kwd.instrume: "METIS",
     metis_kwd.pro_catg: "N_LSS_SCI_FLUX_1D",
    })

# Distortion solution 
n_lss_dist_sol_class = classification_rule("N_LSS_DIST_SOL",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_LSS_DIST_SOL",
    })

# First wavelength calibration guess 
n_lss_wave_guess_class = classification_rule("N_LSS_WAVE_GUESS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_LSS_WAVE_GUESS",
    })

# Static ADC Slitloss 
n_adc_slitloss_class = classification_rule("N_ADC_SLITLOSS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_ADC_SLITLOSS",
    })

# Static gain map for GEO detector
gain_map_geo_class = classification_rule("GAIN_MAP_GEO",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "GAIN_MAP_GEO",
    })

# Static linearity file for GEO detector
linearity_geo_class = classification_rule("LINEARITY_GEO",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LINEARITY_GEO",
    })

# Static bad pixel map for GEO detector
badpix_map_geo_class = classification_rule("BADPIX_MAP_GEO",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "BADPIX_MAP_GEO",
    })

# Synthetic transmission for the N LSS mode
n_synth_trans_class = classification_rule("N_SYNTH_TRANS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_SYNTH_TRANS",
    })


# ----- Master calibration products from processing tasks -----

# Master darks (pipeline products from metis_det_dark)
master_dark_2rg_class = classification_rule("MASTER_DARK_2RG",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_DARK_2RG",
    })

master_dark_geo_class = classification_rule("MASTER_DARK_GEO",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_DARK_GEO",
    })

# Master imaging flats (pipeline products from metis_lm_img_flat / metis_n_img_flat)
master_img_flat_lamp_lm_class = classification_rule("MASTER_IMG_FLAT_LAMP_LM",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_IMG_FLAT_LAMP_LM",
    })

master_img_flat_lamp_n_class = classification_rule("MASTER_IMG_FLAT_LAMP_N",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_IMG_FLAT_LAMP_N",
    })

# Master imaging flats (pipeline products from metis_lm_img_flat / metis_n_img_flat)
master_img_flat_twilight_lm_class = classification_rule("MASTER_IMG_FLAT_TWILIGHT_LM",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_IMG_FLAT_TWILIGHT_LM",
    })

master_img_flat_twilight_n_class = classification_rule("MASTER_IMG_FLAT_TWILIGHT_N",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_IMG_FLAT_TWILIGHT_N",
    })

# IMG distortion tables (pipeline products from metis_lm_img_distortion / metis_n_img_distortion)
lm_distortion_table_class = classification_rule("LM_DISTORTION_TABLE",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_DISTORTION_TABLE",
    })

n_distortion_table_class = classification_rule("N_DISTORTION_TABLE",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_DISTORTION_TABLE",
    })

# LM IMG intermediate / final products
lm_sci_basic_reduced_class = classification_rule("LM_SCI_BASIC_REDUCED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_SCI_BASIC_REDUCED",
    })

lm_sky_basic_reduced_class = classification_rule("LM_SKY_BASIC_REDUCED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_SKY_BASIC_REDUCED",
    })

lm_std_basic_reduced_class = classification_rule("LM_STD_BASIC_REDUCED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_STD_BASIC_REDUCED",
    })

lm_sci_bkg_subtracted_class = classification_rule("LM_SCI_BKG_SUBTRACTED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_SCI_BKG_SUBTRACTED",
    })

lm_std_bkg_subtracted_class = classification_rule("LM_STD_BKG_SUBTRACTED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_STD_BKG_SUBTRACTED",
    })

lm_std_combined_class = classification_rule("LM_STD_COMBINED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_STD_COMBINED",
    })

lm_sci_calibrated_class = classification_rule("LM_SCI_CALIBRATED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_SCI_CALIBRATED",
    })

# N IMG intermediate / final products
n_sci_bkg_subtracted_class = classification_rule("N_SCI_BKG_SUBTRACTED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_SCI_BKG_SUBTRACTED",
    })

n_std_bkg_subtracted_class = classification_rule("N_STD_BKG_SUBTRACTED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_STD_BKG_SUBTRACTED",
    })

n_std_combined_class = classification_rule("N_STD_COMBINED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_STD_COMBINED",
    })

n_sci_calibrated_class = classification_rule("N_SCI_CALIBRATED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_SCI_CALIBRATED",
    })

# LSS master / intermediate products
master_lm_lss_rsrf_class = classification_rule("MASTER_LM_LSS_RSRF",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_LM_LSS_RSRF",
    })

master_n_lss_rsrf_class = classification_rule("MASTER_N_LSS_RSRF",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_N_LSS_RSRF",
    })

lm_lss_trace_class = classification_rule("LM_LSS_TRACE",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_LSS_TRACE",
    })

n_lss_trace_class = classification_rule("N_LSS_TRACE",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_LSS_TRACE",
    })

lm_lss_std_1d_class = classification_rule("LM_LSS_STD_1D",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_LSS_STD_1D",
    })

n_lss_std_1d_class = classification_rule("N_LSS_STD_1D",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_LSS_STD_1D",
    })

master_lm_response_class = classification_rule("MASTER_LM_RESPONSE",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_LM_RESPONSE",
    })

master_n_response_class = classification_rule("MASTER_N_RESPONSE",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "MASTER_N_RESPONSE",
    })

std_transmission_class = classification_rule("STD_TRANSMISSION",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "STD_TRANSMISSION",
    })

# Synthetic transmission curve produced by molecfit calctrans (distinct from the static LM_SYNTH_TRANS)
lm_lss_synth_trans_class = classification_rule("LM_LSS_SYNTH_TRANS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_LSS_SYNTH_TRANS",
    })

n_lss_synth_trans_class = classification_rule("N_LSS_SYNTH_TRANS",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_LSS_SYNTH_TRANS",
    })

lm_lss_sci_flux_tellcorr_1d_class = classification_rule("LM_LSS_SCI_FLUX_TELLCORR_1D",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_LSS_SCI_FLUX_TELLCORR_1D",
    })

n_lss_sci_flux_tellcorr_1d_class = classification_rule("N_LSS_SCI_FLUX_TELLCORR_1D",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "N_LSS_SCI_FLUX_TELLCORR_1D",
    })

# Engineering products
lm_chophome_combined_class = classification_rule("LM_CHOPHOME_COMBINED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_CHOPHOME_COMBINED",
    })

lm_pupil_reduced_class = classification_rule("LM_PUPIL_REDUCED",
    {"instrume": "METIS",
     metis_kwd.pro_catg: "LM_PUPIL_REDUCED",
    })
