import FWCore.ParameterSet.Config as cms


from Configuration.Generator.Pythia8CommonSettings_cfi import *
from Configuration.Generator.MCTunesRun3ECM13p6TeV.PythiaCP5Settings_cfi import *
from Configuration.Generator.PSweightsPythia.PythiaPSweightsSettings_cfi import *

generator = cms.EDFilter(
    "Pythia8GeneratorFilter",
    maxEventsToPrint=cms.untracked.int32(1),
    pythiaPylistVerbosity=cms.untracked.int32(1),
    filterEfficiency=cms.untracked.double(1.0),
    pythiaHepMCVerbosity=cms.untracked.bool(False),
    comEnergy=cms.double(13600.0),
    RandomizedParameters=cms.VPSet(),
)

# shortcut: cvmfs dir below is a guess, set it to where the tChannelDM gridpacks are installed
gridpack_dir = "/cvmfs/cms-griddata.cern.ch/phys_generator/gridpacks_tarball/pp/13p6TeV/madgraph/tChannelDM/"

grid_points = [
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_100_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_100_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_100_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_100_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_100_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_100_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_10_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_10_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_1500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_1500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_200_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_200_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_200_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_200_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_200_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_200_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_200_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_200_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_2000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_2000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_2500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_2500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_50_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_50_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_50_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_50_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_750_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_750_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_750_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_750_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_750_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_750_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_750_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_750_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_750_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_750_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p2_MMED_750_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p2_MMED_750_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_100_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_100_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_100_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_100_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_100_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_100_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_10_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_10_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_1500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_1500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_200_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_200_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_200_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_200_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_200_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_200_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_200_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_200_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_2000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_2000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_2500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_2500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_50_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_50_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_50_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_50_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_750_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_750_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_750_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_750_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_750_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_750_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_750_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_750_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_750_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_750_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_2p5_MMED_750_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_2p5_MMED_750_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_100_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_100_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_100_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_100_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_100_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_100_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_10_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_10_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_1500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_1500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_200_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_200_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_200_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_200_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_200_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_200_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_200_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_200_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_2000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_2000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_2500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_2500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_50_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_50_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_50_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_50_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_750_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_750_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_750_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_750_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_750_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_750_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_750_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_750_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_750_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_750_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p0_MMED_750_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p0_MMED_750_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_100_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_100_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_100_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_100_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_100_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_100_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_10_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_10_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_1500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_1500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_200_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_200_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_200_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_200_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_200_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_200_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_200_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_200_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_2000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_2000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_2500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_2500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_50_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_50_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_50_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_50_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_750_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_750_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_750_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_750_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_750_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_750_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_750_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_750_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_750_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_750_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_3p5_MMED_750_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_3p5_MMED_750_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_100_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_100_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_100_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_100_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_100_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_100_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_10_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_10_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_1500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_1500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_200_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_200_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_200_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_200_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_200_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_200_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_200_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_200_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_2000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_2000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_2500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_2500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_50_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_50_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_50_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_50_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_750_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_750_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_750_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_750_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_750_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_750_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_750_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_750_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_750_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_750_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p0_MMED_750_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p0_MMED_750_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_100_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_100_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_100_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_100_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_100_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_100_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_10_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_10_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_1500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_1500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_200_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_200_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_200_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_200_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_200_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_200_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_200_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_200_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_2000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_2000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_2500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_2500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_50_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_50_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_50_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_50_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_750_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_750_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_750_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_750_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_750_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_750_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_750_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_750_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_750_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_750_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_4p5_MMED_750_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_4p5_MMED_750_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_100_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_100_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_100_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_100_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_100_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_100_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_10_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_10_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_1500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_1500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2000_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2000_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_200_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_200_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_200_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_200_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_200_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_200_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_200_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_200_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_1000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_1000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_1500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_1500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_2000_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_2000_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_2500_MDM_750_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_2500_MDM_750_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_500_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_500_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_500_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_500_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_500_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_500_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_500_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_500_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_500_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_500_MDM_50_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_50_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_50_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_50_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_50_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_750_MDM_100_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_750_MDM_100_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_750_MDM_10_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_750_MDM_10_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_750_MDM_1_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_750_MDM_1_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_750_MDM_200_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_750_MDM_200_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_750_MDM_500_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_750_MDM_500_LO",
    },
    {
        "gridpack_path": gridpack_dir + "tChannelDM_S3M_bbMET_bMET_LAMBDA_5p0_MMED_750_MDM_50_LO_el9_amd64_gcc11_CMSSW_13_2_9_tarball.tar.xz",
        "name": "LAMBDA_5p0_MMED_750_MDM_50_LO",
    },
]

# equal weight per gridpack
grid_weight = 1.0 / len(grid_points)

for grid_point in grid_points:
    basePythiaParameters = cms.PSet(
        pythia8CommonSettingsBlock,
        pythia8CP5SettingsBlock,
        pythia8PSweightsSettingsBlock,
        processParameters = cms.vstring(
            'TauDecays:externalMode=2'
        ),
        parameterSets=cms.vstring(
            "pythia8CommonSettings",
            "pythia8CP5Settings",
            "pythia8PSweightsSettings",
        ),
    )

    generator.RandomizedParameters.append(
        cms.PSet(
            ConfigWeight=cms.double(grid_weight),
            ConfigDescription=cms.string(grid_point["name"]),
            PythiaParameters=basePythiaParameters,
            GridpackPath=cms.string(grid_point["gridpack_path"]),
        )
    )

ProductionFilterSequence = cms.Sequence(generator)