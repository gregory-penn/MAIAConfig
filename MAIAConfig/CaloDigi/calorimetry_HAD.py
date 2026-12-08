from GaudiKernel.Constants import INFO, WARNING
from Configurables import RealisticCaloDigiScinPpd, RealisticCaloRecoScinPpd
from Common.overlay_utils import overlay_input

# SiPM pixels per HCAL cell (ppd_npix; must be the same in the digitizer and the reconstruction). 
# Previously we had problems with saturation due to low n_pixels, so I am choosing a high and justifiable number 
# This probably needs a closer look in the long term
# 89984 is the Hamamatsu S14160-3010PS (3.0 x 3.0 mm2, 10 um pixel pitch; Hamamatsu MPPC datasheet KAPD0006E).
# This removes the saturation issue up to 5 TeV charged pions
HCAL_PPD_NPIX = 89984
# The electronics range cap (elec_range_mip, applied in photoelectrons: MIP x 15) has a code default of 2500 MIP
# (72 GeV per cell). With 2000 pixels it was never reached; with 89984 pixels it would become the limit, so it is
# switched off (0).
HCAL_ELEC_RANGE_MIP = 0.0

def HCalBarrelDigi_cfg(args):
    """
    Create a new HCal barrel digitiser instance with the given parameters.
    """
    inputHitCollections = overlay_input("HCalBarrelCollection", args)
    return RealisticCaloDigiScinPpd(
        "HCalBarrelDigi",
        calibration_mip = 0.0004925,
        threshold = 0.5,
        thresholdUnit = "MIP",
        timingCorrectForPropagation = 1,
        timingCut = 1,
        timingResolution = 0.0,
        timingWindowMax = 10.0,
        timingWindowMin = -0.5,
        ppd_mipPe = 15.0,
        ppd_npix = HCAL_PPD_NPIX,
        elec_range_mip = HCAL_ELEC_RANGE_MIP,
        ppd_npix_uncert = 0.0,
        ppd_pix_spread = 0.0,
        CaloType = "had", CaloID = "hcal", CaloLayout = "barrel",
        inputHitCollections = inputHitCollections,
        outputHitCollections = ["HcalBarrelCollectionDigi"],
        outputRelationCollections = ["HcalBarrelRelationsSimDigi"],
        OutputLevel = INFO
    )

def HCalBarrelReco_cfg():
    """
    Create a new HCal barrel reco instance with the given parameters.
    """
    return RealisticCaloRecoScinPpd(
        "HCalBarrelReco",
        calibration_factorsMipGev = [0.0287783798145],
        calibration_layergroups = [100],
        ppd_mipPe = 15.0,
        ppd_npix = HCAL_PPD_NPIX,
        inputLinkCollections = ["HcalBarrelRelationsSimDigi"],
        outputHitCollections = ["HcalBarrelCollectionRec"],
        outputRelationCollections = ["HcalBarrelRelationsSimRec"],
        OutputLevel = INFO
    )

def HCalEndcapDigi_cfg(args):
    """
    Create a new HCal endcap digitiser instance with the given parameters.
    """
    inputHitCollections = overlay_input("HCalEndcapCollection", args)
    return RealisticCaloDigiScinPpd(
        "HCalEndcapDigi",
        calibration_mip = 0.0004725,
        threshold = 0.5,
        thresholdUnit = "MIP",
        timingCorrectForPropagation = 1,
        timingCut = 1,
        timingResolution = 0.0,
        timingWindowMax = 10.0,
        timingWindowMin = -0.5,
        ppd_mipPe = 15.0,
        ppd_npix = HCAL_PPD_NPIX,
        elec_range_mip = HCAL_ELEC_RANGE_MIP,
        ppd_npix_uncert = 0.0,
        ppd_pix_spread = 0.0,
        CaloType = "had", CaloID = "hcal", CaloLayout = "endcap",
        inputHitCollections = inputHitCollections,
        outputHitCollections = ["HcalEndcapCollectionDigi"],
        outputRelationCollections = ["HcalEndcapRelationsSimDigi"],
        OutputLevel = INFO
    )

def HCalEndcapReco_cfg():
    """
    Create a new HCal endcap reco instance with the given parameters.
    """
    return RealisticCaloRecoScinPpd(
        "HCalEndcapReco",
        calibration_factorsMipGev = [0.0285819096797],
        calibration_layergroups = [100],
        ppd_mipPe = 15.0,
        ppd_npix = HCAL_PPD_NPIX,
        inputLinkCollections = ["HcalEndcapRelationsSimDigi"],
        outputHitCollections = ["HcalEndcapCollectionRec"],
        outputRelationCollections = ["HcalEndcapRelationsSimRec"],
        OutputLevel = INFO
    )
