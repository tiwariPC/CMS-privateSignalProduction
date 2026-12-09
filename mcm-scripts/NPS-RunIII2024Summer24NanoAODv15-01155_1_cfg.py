# Auto generated configuration file
# using: 
# Revision: 1.19 
# Source: /local/reps/CMSSW/CMSSW/Configuration/Applications/python/ConfigBuilder.py,v 
# with command line options: --scenario pp --era Run3_2024_FastSim --customise Configuration/DataProcessing/Utils.addMonitoring --step NANO --conditions 150X_mcRun3_2024_realistic_v2 --datatier NANOAODSIM --eventcontent NANOEDMAODSIM1 --python_filename NPS-RunIII2024Summer24NanoAODv15-01155_1_cfg.py --fileout file:NPS-RunIII2024Summer24NanoAODv15-01155.root --filein dbs:/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/RunIII2024Summer24MiniAODv6-FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/MINIAODSIM --number 600 --number_out 600 --fast --no_exec --mc
import FWCore.ParameterSet.Config as cms

from Configuration.Eras.Era_Run3_2024_FastSim_cff import Run3_2024_FastSim
from Configuration.Eras.Modifier_fastSim_cff import fastSim

process = cms.Process('NANO',Run3_2024_FastSim,fastSim)

# import of standard configurations
process.load('Configuration.StandardSequences.Services_cff')
process.load('SimGeneral.HepPDTESSource.pythiapdt_cfi')
process.load('FWCore.MessageService.MessageLogger_cfi')
process.load('Configuration.EventContent.EventContent_cff')
process.load('SimGeneral.MixingModule.mixNoPU_cfi')
process.load('FastSimulation.Configuration.Geometries_MC_cff')
process.load('Configuration.StandardSequences.MagneticField_cff')
process.load('PhysicsTools.NanoAOD.nano_cff')
process.load('Configuration.StandardSequences.EndOfProcess_cff')
process.load('Configuration.StandardSequences.FrontierConditions_GlobalTag_cff')

process.maxEvents = cms.untracked.PSet(
    input = cms.untracked.int32(600),
    output = cms.untracked.int32(600)
)

# Input source
process.source = cms.Source("PoolSource",
    fileNames = cms.untracked.vstring(
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/0327c371-643e-48a0-87ba-e0034c82db03.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/04984e44-5e84-41af-a38c-1152ce6a748e.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/063aa2a9-b09d-4ae1-97a8-c77851e1f046.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/069fd810-54d8-4ff2-84aa-9be1150ffe55.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/0826baf5-1a7a-41f3-bb6b-44a9b863f41c.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/086f3d9c-a6e1-4490-b9b5-7aa2c085d759.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/08b07d11-37df-4980-bbaf-ff38c9317dc4.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/0a84e5dc-4981-45c6-8243-c4bf29711950.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/0ac99c8f-7a61-4522-a057-a0ab2779488f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/0bce5e53-4670-4dbf-be5f-72de0a6c4126.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/1373f425-9ab5-4026-a11c-5f858ec689e7.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/149be505-1846-44bd-a9c0-02bab8bdf15e.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/153032a9-eed6-4194-9928-a594a9222953.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/164af58a-9df9-4202-a07b-acc4b81fcf2d.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/193c628e-6900-4ab8-9bd3-923e3e33c29e.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/19819a16-e99f-4ba9-991c-4d7a5f8125b2.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/19cfff82-5a6b-4a96-b2ad-bee906a13f16.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/1a13f84f-c510-47e4-9d06-5b4cf979b5f6.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/1a148cd3-6df3-475e-95df-4bfbf09b9524.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/1a61d20a-caad-40d5-b595-e71f37c3f243.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/1e55d32a-2fb7-4181-b331-025a6c9f62d9.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/22cd65f6-e028-46dd-9e10-5d6df17ffe32.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/22e1a8b9-6bfe-4899-9bd2-56250db7d254.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/2457f553-dde2-4b81-8ad4-0c25ebd16b8c.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/2469eac0-83ab-4b03-8595-cce88840737f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/2583f778-3c3f-48d6-9704-00790b89f2c2.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/282187e2-efc9-4907-adad-f3603f172c05.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/28ebd94d-4315-4db4-a5a2-2a8c28164542.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/28f1608e-d868-43b8-ae83-9639fdc40a26.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/293e743b-f9ee-43ab-b207-931e81341779.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/29ea349b-befd-4705-b9ec-d74b199fcbf8.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/2ac5d3a9-3f58-447d-9613-eb27c1928735.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/2fdb3d09-ee27-42f7-bee7-32be04457f99.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/301384f1-b2d1-4997-b953-a895cf8f0f01.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3177d743-60c1-4f84-9eb0-4995635d2c62.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3270522f-433c-4b61-a8cc-04856dc3ca11.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/34978082-0880-42bf-9454-0ae8fd9e6419.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3a6054d8-ac43-4c0e-a51f-6b0ece4bb079.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3a97ca61-189e-4766-b82a-d7398f76c36f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3b30fd27-7dcb-4f93-8252-ad71106e82c2.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3b3e8f6f-bf50-4cfc-b381-a0c604e4aa59.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3b4e9904-e6fc-43c3-a830-f64e413d1c2a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3c2d88ab-7025-4c29-85ab-bda86aafd011.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3c6d5d66-911e-4b8b-9219-731209cdd917.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3ce529ff-838b-468b-b58e-6da46f7360ae.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/3d224cbf-c561-44d6-9837-c758bff93be0.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/41f605a4-3e3f-48dc-95e5-9f5be0be43f9.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/4b8578d2-ae23-418f-9008-a4c5b93d01ad.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/4d5aa9c9-ea43-4d96-915d-7e7bf575cc86.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/4d952864-2cdb-49c8-a5bc-c7442cb67b9a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/4dd9db33-c58e-4531-8f79-4fd8fce91f34.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/4e810d85-967a-4e87-b87e-1fc586e52787.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/4fd3ddd8-78ce-44a7-9abe-fbc1b5fa0418.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/52e5fd56-0cf8-4d92-8c8a-87845b221a99.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/53b00675-c0f6-4ad8-953c-0797c929d08f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/556e1051-ddb4-49f3-88d4-902358248c3f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/592c46fe-f328-4c2e-a19b-40d2fab09111.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/5d1d242f-f481-4a82-858d-916297191c2f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/61af4769-f1c0-4dad-bfba-35ece545c187.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/61d0183e-59dd-4d9f-931f-7183c0c4fa3a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/64ff3bb1-e0a2-46e9-86b2-2116bec0c39e.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/66c42d65-6fc3-4f75-9dcc-62dd25c565f8.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/66f469c8-3338-4d64-ba91-9fdc5f0ed893.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/692241a0-63f2-454f-bcb1-b0104487d718.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/69c76b00-2776-419d-817f-4a3e0acc2441.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/6e6757ea-679c-47d7-9b20-13299be59d02.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/70a10194-99bc-46d5-b50a-05f1c9790485.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/718d3021-7868-40ae-b5ea-3fd46a2d3d27.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/719b90f9-45e5-42ba-badc-b643d63b3091.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/75ec2a3a-28b1-4db4-b6ae-b99012424bbf.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/7772bc8f-345d-4828-ba28-c45a07c4f4fd.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/7e7141a2-9fbe-4fb0-9b90-6e5a66d44300.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/7fa958cc-aa74-439a-aeba-0d4dc90410c8.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/7fc76c01-174e-4e8b-8837-16f0a62eb8b5.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/818ab0c5-befa-4c4d-ace8-9152387a7e64.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/8273bc88-4489-401b-b307-308f7125e6e4.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/82e4588a-2ece-4bde-993b-ab106071c56e.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/87b08bd4-68df-4ed8-87f3-116240c41cba.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/8a5426bb-ac0e-41d9-ad5b-697f4e4db791.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/8a761a9b-ce5d-4acb-a443-9cba8045a4ce.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/8a8bda2c-9e14-4208-a610-9a765616263e.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/8bf79f0b-3244-4248-9962-20d70ce2bb76.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/8dc32cac-b2d1-4597-8807-2bee12ba6c58.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/8fe66a73-5f13-4c76-b146-ed1e9477536a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/91c17c98-1546-4394-b1e2-12193ed048b4.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/927daccc-dde6-4e51-99d7-19d9a33436c3.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/9440fd68-d7d7-4d2e-ba05-7ebfa226e7d9.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/948b8c56-c55e-45e2-bc97-8ea9a4d07221.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/94a94f03-1ca1-4553-a775-6cef4d1caf61.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/95e78e2c-5959-4a3f-ba60-b6ee5a2a12dc.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/9632856a-1345-4273-9180-8871c2b021cd.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/9656054d-8942-41d0-a2a9-fdd0f06355fc.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/9670bcd9-4e12-4891-a572-a77e7428e9c8.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/9c2f5464-b71e-41a5-bfd5-6d4597fe8246.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/9f803424-3bfe-44b6-a617-3d7087fe398d.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/a1069e51-1df0-47b5-a365-806c65a5f10f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/a15b6bcd-5096-4915-944b-9b9b08ed5c3d.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/a1a67f12-a589-467d-ad7c-ec4e3f701d7f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/a5bcde9d-7cfb-47c8-ab45-b3b9e2fa1f7a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/a7120a0d-3a79-4f23-a9a2-e42797935ea4.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/a90bf814-ccef-44e2-bc2b-fc516d5312ea.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/aa2cb721-975f-4ad8-aaf8-deb221055c7b.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/ab58951c-bdb6-46be-b49a-2bfe7ffc9693.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/ab6ded5b-496c-4f40-b3b1-bdcd794aaaef.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/ac85b19a-bf60-49f7-a128-356475d2f63f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/afd41bfd-85fe-4ebe-95b0-17e5840fd3a2.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/b0e81a5d-d8de-4014-b970-8187a9ae3f81.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/b2bf5099-8347-4a7b-82b7-e3fd85f22454.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/b4850663-9535-4d4d-a106-7c65b52f4308.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/b5a4f475-cbcb-4f61-8919-539b88aebe26.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/b6b67ce0-6e74-4cec-ba4a-d23a56ea7773.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/b88e5b1b-c94e-492f-8e6d-9feb9db28de4.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/b8cea144-f101-4e5c-8d7a-0578fda7e678.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/ba108694-59b8-4c95-8ac5-4bbc15bb419a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/ba39a007-9274-40c5-8165-ca930de59179.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/bbee4901-c08e-40f4-8d7f-c8c0fa138b03.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/bdab362e-ade2-451c-9b70-e13bb8c4a6e3.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/bdbc10c7-0a7c-47cb-a9fa-445093846d99.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/bde94f36-f767-4d12-86ac-0e87e1ad23f3.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/be58e489-fdeb-4017-8df9-2a5eee14137d.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/bf2c4eb0-4601-472a-84c5-42667729da5a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/bf450865-a738-4ece-954f-beb42b808fd3.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/c03eaee9-bf87-4138-b1a5-596e2b710dd7.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/c1cd77df-d4f5-4914-b4c1-59bea6f49abf.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/c57c7c60-698c-43f1-b749-ca296ed59b87.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/c73dbcc6-7373-40bb-8ef8-a5b1327c1cfd.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/c89cff32-4d51-4aa3-b778-e8fdca6d515c.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/c8cb85ff-f924-49d7-a53c-8e053ad04e0c.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/cad7fe81-29b2-47e8-92fe-3528c2c3ab5d.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/cbe755a7-b3b4-43d8-8fea-abf732b14c7e.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/cc377eff-9636-4b5b-a4d5-fa31e8a971fa.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/cd470835-0531-4cf4-97fd-7d5b0bc7fa61.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/ceeb3f08-bdb8-42f3-a12f-281b68865e86.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/cfb69781-3358-4636-acb7-036092f1f053.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/d6f91006-7be7-496e-9986-aeeeb15f18b8.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/d78b25af-ebc8-4e66-9b1c-61b2eacd7b4f.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/de089e24-905f-4fdc-be93-d6d9d745ea5b.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/de716924-7159-4865-b8cf-345ed6511da6.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/e06ab41c-357b-48c7-bc54-57b35703e0b5.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/e1e4a258-9817-4cf2-a246-bdcc20fc6fcc.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/e34e7f68-626e-46ed-a28d-b007c7dd9700.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/e4ea45dd-acf4-40e2-a498-a31b93d1e5e2.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/e58a3033-5ac8-4379-b3bf-702f40fe9278.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/e60fcfec-e084-42be-a315-07e1d60fd968.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/e753f61c-2877-4faf-bbf1-8be405ea61e9.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/ebfba4d1-e911-4ec3-984f-bd84b66a0c42.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/f1d7ecb0-a3fe-41a9-8d90-6276a85e1bce.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/f4b0b5cd-a7e4-4a46-be1f-20112f5b9e83.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/f5ba8f5a-2303-4f79-9bc9-86b51c6d6fbc.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/fb552061-23ab-4cd5-95bc-f489c8693c9c.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/fd23d705-46a0-42e1-b506-b812ece09fa3.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/fdc1a4ce-d72f-48bc-8c2b-0b7b67bbea2a.root',
        '/store/mc/RunIII2024Summer24MiniAODv6/BBDM-2HDMa-5f_TuneCP5_13p6TeV_madgraph-pythia8/MINIAODSIM/FSMiniv6_150X_mcRun3_2024_realistic_v2-v2/2550000/fe424389-eba9-4710-ae06-32e5e8535556.root'
    ),
    secondaryFileNames = cms.untracked.vstring()
)

process.options = cms.untracked.PSet(
    IgnoreCompletely = cms.untracked.vstring(),
    Rethrow = cms.untracked.vstring(),
    TryToContinue = cms.untracked.vstring(),
    accelerators = cms.untracked.vstring('*'),
    allowUnscheduled = cms.obsolete.untracked.bool,
    canDeleteEarly = cms.untracked.vstring(),
    deleteNonConsumedUnscheduledModules = cms.untracked.bool(True),
    dumpOptions = cms.untracked.bool(False),
    emptyRunLumiMode = cms.obsolete.untracked.string,
    eventSetup = cms.untracked.PSet(
        forceNumberOfConcurrentIOVs = cms.untracked.PSet(
            allowAnyLabel_=cms.required.untracked.uint32
        ),
        numberOfConcurrentIOVs = cms.untracked.uint32(0)
    ),
    fileMode = cms.untracked.string('FULLMERGE'),
    forceEventSetupCacheClearOnNewRun = cms.untracked.bool(False),
    holdsReferencesToDeleteEarly = cms.untracked.VPSet(),
    makeTriggerResults = cms.obsolete.untracked.bool,
    modulesToCallForTryToContinue = cms.untracked.vstring(),
    modulesToIgnoreForDeleteEarly = cms.untracked.vstring(),
    numberOfConcurrentLuminosityBlocks = cms.untracked.uint32(0),
    numberOfConcurrentRuns = cms.untracked.uint32(1),
    numberOfStreams = cms.untracked.uint32(0),
    numberOfThreads = cms.untracked.uint32(1),
    printDependencies = cms.untracked.bool(False),
    sizeOfStackForThreadsInKB = cms.optional.untracked.uint32,
    throwIfIllegalParameter = cms.untracked.bool(True),
    wantSummary = cms.untracked.bool(False)
)

# Production Info
process.configurationMetadata = cms.untracked.PSet(
    annotation = cms.untracked.string('--scenario nevts:600'),
    name = cms.untracked.string('Applications'),
    version = cms.untracked.string('$Revision: 1.19 $')
)

# Output definition

process.NANOEDMAODSIM1output = cms.OutputModule("PoolOutputModule",
    compressionAlgorithm = cms.untracked.string('LZMA'),
    compressionLevel = cms.untracked.int32(9),
    dataset = cms.untracked.PSet(
        dataTier = cms.untracked.string('NANOAODSIM'),
        filterName = cms.untracked.string('')
    ),
    fileName = cms.untracked.string('file:NPS-RunIII2024Summer24NanoAODv15-01155.root'),
    outputCommands = process.NANOAODSIMEventContent.outputCommands
)

# Additional output definition

# Other statements
from Configuration.AlCa.GlobalTag import GlobalTag
process.GlobalTag = GlobalTag(process.GlobalTag, '150X_mcRun3_2024_realistic_v2', '')

# Path and EndPath definitions
process.nanoAOD_step = cms.Path(process.nanoSequenceFS)
process.endjob_step = cms.EndPath(process.endOfProcess)
process.NANOEDMAODSIM1output_step = cms.EndPath(process.NANOEDMAODSIM1output)

# Schedule definition
process.schedule = cms.Schedule(process.nanoAOD_step,process.endjob_step,process.NANOEDMAODSIM1output_step)
from PhysicsTools.PatAlgos.tools.helpers import associatePatAlgosToolsTask
associatePatAlgosToolsTask(process)

# customisation of the process.

# Automatic addition of the customisation function from Configuration.DataProcessing.Utils
from Configuration.DataProcessing.Utils import addMonitoring 

#call to customisation function addMonitoring imported from Configuration.DataProcessing.Utils
process = addMonitoring(process)

# Automatic addition of the customisation function from PhysicsTools.NanoAOD.nano_cff
from PhysicsTools.NanoAOD.nano_cff import nanoAOD_customizeCommon 

#call to customisation function nanoAOD_customizeCommon imported from PhysicsTools.NanoAOD.nano_cff
process = nanoAOD_customizeCommon(process)

# End of customisation functions


# Customisation from command line

process.source.delayReadingEventProducts = cms.untracked.bool(False)

# Add early deletion of temporary data products to reduce peak memory need
from Configuration.StandardSequences.earlyDeleteSettings_cff import customiseEarlyDelete
process = customiseEarlyDelete(process)
# End adding early deletion
