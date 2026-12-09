#!/bin/bash

# Binds for singularity containers
# Mount /afs, /eos, /cvmfs, /etc/grid-security for xrootd
export APPTAINER_BINDPATH='/afs,/cvmfs,/cvmfs/grid.cern.ch/etc/grid-security:/etc/grid-security,/eos,/etc/pki/ca-trust,/run/user,/var/run/user'

#############################################################
#   This script is used by McM when it performs automatic   #
#  validation in HTCondor or submits requests to computing  #
#                                                           #
#      !!! THIS FILE IS NOT MEANT TO BE RUN BY YOU !!!      #
# If you want to run validation script yourself you need to #
#     get a "Get test" script which can be retrieved by     #
#  clicking a button next to one you just clicked. It will  #
# say "Get test command" when you hover your mouse over it  #
#      If you try to run this, you will have a bad time     #
#############################################################

cd /afs/cern.ch/cms/PPD/PdmV/work/McM/submit/NPS-RunIII2024Summer24FSGenPremix-00047/

# Make voms proxy
voms-proxy-init --voms cms --out $(pwd)/voms_proxy.txt --hours 4
export X509_USER_PROXY=$(pwd)/voms_proxy.txt

# Download fragment from McM
# curl -s -k https://cms-pdmv-prod.web.cern.ch/mcm/public/restapi/requests/get_fragment/NPS-RunIII2024Summer24FSGenPremix-00047 --retry 3 --create-dirs -o Configuration/GenProduction/python/NPS-RunIII2024Summer24FSGenPremix-00047-fragment.py
# [ -s Configuration/GenProduction/python/NPS-RunIII2024Summer24FSGenPremix-00047-fragment.py ] || exit $?;

install -D BBDM-tChannelDM-fastsim_Par-LO-5f_TuneCP5_13p6TeV_madgraph-pythia8-fragment.py Configuration/GenProduction/python/NPS-RunIII2024Summer24FSGenPremix-00047-fragment.py

# Dump actual test code to a NPS-RunIII2024Summer24FSGenPremix-00047_test.sh file that can be run in Singularity
cat <<'EndOfTestFile' > NPS-RunIII2024Summer24FSGenPremix-00047_test.sh
#!/bin/bash

export SCRAM_ARCH=el8_amd64_gcc12

source /cvmfs/cms.cern.ch/cmsset_default.sh
echo $HOSTNAME
if [ -r CMSSW_14_0_22_patch1/src ] ; then
  echo release CMSSW_14_0_22_patch1 already exists
else
  scram p CMSSW CMSSW_14_0_22_patch1
fi
cd CMSSW_14_0_22_patch1/src
eval `scram runtime -sh`

mv ../../Configuration .
scram b
cd ../..

# Maximum validation runtime: 28800s
# Minimum validation runtime: 600s
# Output events to run for the validation job (from application's setting): 100
# Event efficiency: Computed using the request efficiency and its error.
# Event efficiency: `efficiency - (2 * efficiency_error)`: `1 - (2 * 0)` = 1
# Input events: `int(output_events / event_efficiency)`: `int(100 / 1)` = 100
# Time per event (s): Computed adding all the time_per_event values on every sequence
# Time per event (s): 4.39
# Initial target input events: 100
# Initial target output events: 100
# Validation runtime will not run for long enough than expected, extending the time
# Target input events changed to: `minimum_runtime / time_per_event * number_of_threads`: `600 / 4.39 * 1` = 137
# Target output events changed to: `target_input_events * event_efficiency`: `137 * 1` = 137
# Final target input events: 136
# Final target output events: 136
# This validation will be computed based on the target output events!
EVENTS=136


# cmsDriver command
cmsDriver.py Configuration/GenProduction/python/NPS-RunIII2024Summer24FSGenPremix-00047-fragment.py --eventcontent AODSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier AODSIM --conditions 140X_mcRun3_2024_realistic_v26 --beamspot DBrealistic --step GEN,SIM,RECOBEFMIX,DIGI:pdigi_valid,DATAMIX,L1,DIGI2RAW,L1Reco,RECO --geometry DB:Extended --datamix PreMix --era Run3_2024_FastSim --procModifiers premix_stage2 --python_filename NPS-RunIII2024Summer24FSGenPremix-00047_1_cfg.py --fileout file:NPS-RunIII2024Summer24FSGenPremix-00047.root --number 136 --number_out 136 --pileup_input "dbs:/Neutrino_E-10_gun/RunIIISummer24PrePremix-Premixlib2024FastSIM_140X_mcRun3_2024_realistic_v26-v1/PREMIX" --fast --no_exec --mc || exit $? ;

# End of NPS-RunIII2024Summer24FSGenPremix-00047_test.sh file
EndOfTestFile

# Make file executable
chmod +x NPS-RunIII2024Summer24FSGenPremix-00047_test.sh

if [ -e "/cvmfs/unpacked.cern.ch/registry.hub.docker.com/cmssw/el8:amd64" ]; then
  CONTAINER_NAME="el8:amd64"
elif [ -e "/cvmfs/unpacked.cern.ch/registry.hub.docker.com/cmssw/el8:x86_64" ]; then
  CONTAINER_NAME="el8:x86_64"
else
  echo "Could not find amd64 or x86_64 for el8"
  exit 1
fi
export SINGULARITY_CACHEDIR="/tmp/$(whoami)/singularity"
singularity run --no-home /cvmfs/unpacked.cern.ch/registry.hub.docker.com/cmssw/$CONTAINER_NAME $(echo $(pwd)/NPS-RunIII2024Summer24FSGenPremix-00047_test.sh)
