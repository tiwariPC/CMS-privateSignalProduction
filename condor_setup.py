import subprocess
import os
import sys

sys.path.append("Utils/python_utils/")

from color_style import style

"""Fields changed by user"""
StringToChange = "2024"
nEvents = 200  # number of output events per job
gs_efficiency = 1.0  # FSGen filter efficiency (filterEfficiency=1.0 in fragment)
nEventsInput = int(nEvents / gs_efficiency)  # input events for FSGen step
condor_file_name = 'privateSignalProduction'
storeAreaPath = "/eos/cms/store/group/phys_susy/sus-23-008/run3_tChannel_bbdm_PrivateSamples"
storeAreaPathForlogs = "."

"""Create log files"""
import infoCreaterGit

# SumamryOfCurrentSubmission = input("\n\nWrite summary for current job submission: ")
SumamryOfCurrentSubmission = "\n\nWrite summary for current job submission: "
infoLogFiles = infoCreaterGit.BasicInfoCreater(
    "summary.dat", SumamryOfCurrentSubmission
)
infoLogFiles.GenerateGitPatchAndLog()

"""Create directories for storing log files and output files at EOS."""
import fileshelper

dirsToCreate = fileshelper.FileHelper(
    "condor_logs/" + StringToChange, storeAreaPathForlogs
)
output_log_path = dirsToCreate.CreateLogDirWithDate()
dirTag = dirsToCreate.dirName
"""Create store directory at EOS. All tchannelDM grid points are mixed in one fragment (RandomizedParameters)."""
DirName = "tChannelDM"
storeDir = dirsToCreate.createStoreDirWithDate(StringToChange, DirName)
print("storeDir", storeDir)
infoLogFiles.SendGitLogAndPatchToEos(storeDir)


import condorJobHelper

if not os.path.exists("dummyFile"):
    open("dummyFile", "w").close()

listOfFilesToTransfer = "NPS-RunIII2024Summer24FSGenPremix-00047_1_cfg.py, NPS-RunIII2024Summer24MiniAODv6-01155_1_cfg.py, NPS-RunIII2024Summer24NanoAODv15-01155_1_cfg.py, dummyFile"
condorJobHelper = condorJobHelper.condorJobHelper(
    condor_file_name,
    listOfFilesToTransfer,
    12000,  # request_memory 12000
    8,  # request_cpus 8
    output_log_path,
    "test",  # logFileName
    "",  # Arguments
    2,  # Queue
)
submitFile = condorJobHelper.submitFileHeaderCreater()
print("===> Condor executable file: ", condor_file_name + ".sh")
print("===> Condor submit file: ", submitFile)
print("===> Eos Outdir: ", "root://eoscms.cern.ch/" + storeAreaPath + os.sep + StringToChange)
print("===> Log files directory: ", output_log_path)
print()

condorJobHelper.logFileName = DirName
condorJobHelper.Arguments = "NPS-RunIII2024Summer24FSGenPremix-00047_1_cfg.py " + DirName + os.sep + dirTag
condorJobHelper.submitJobsWriter()

FS = "NPS-RunIII2024Summer24FSGenPremix-00047"
MINI = "NPS-RunIII2024Summer24MiniAODv6-01155"
NANO = "NPS-RunIII2024Summer24NanoAODv15-01155"
OUTNAME = "BBDM-tChannelDM-fastsim_Par-LO-5f_TuneCP5_13p6TeV_madgraph-pythia8_RunIII2024Summer24NanoAODv15"

def newEnv(release):
    return [
        "eval $(scram unsetenv -sh)",
        "source /cvmfs/cms.cern.ch/cmsset_default.sh",
        "export SCRAM_ARCH=el8_amd64_gcc12",
        f"eval $(scramv1 project CMSSW {release})",
        f"cd {release}/src/",
        "eval $(scram runtime -sh)",
        "cd -",
    ]

sep = 'echo "+=============================="'
cmds = [
    "#!/bin/bash",
    'echo "Starting job on " `date`',
    'echo "Running on: `uname -a`"',
    'echo "System software: `cat /etc/redhat-release`"',
    "source /cvmfs/cms.cern.ch/cmsset_default.sh",
    'echo "' + "#" * 51 + '"',
    'echo "#    List of Input Arguments: "',
    'echo "' + "#" * 51 + '"',
    'echo "Input Arguments: $1"',
    'echo "Input Arguments: $2"',
    'echo "Input Arguments: $3"',
    'echo "Input Arguments: $4"',
    'echo "' + "#" * 51 + '"',
    "",
    "OUTDIR=root://eoscms.cern.ch/" + storeAreaPath + os.sep + StringToChange + "/",
    "",
    "export SCRAM_ARCH=el8_amd64_gcc12",
    "echo $PWD",
    "eval $(scramv1 project CMSSW CMSSW_14_0_22_patch1)",
    "cd CMSSW_14_0_22_patch1/src/",
    "eval $(scram runtime -sh)",
    "cd -",
    sep,
    "# Step 1: FSGen + Premix (events, seed and lumi block are unique per job)",
    f'sed -i "s/^    input = cms.untracked.int32.*/    input = cms.untracked.int32({nEventsInput}),/g" {FS}_1_cfg.py',
    f'sed -i "s/^    output = cms.untracked.int32.*/    output = cms.untracked.int32({nEvents})/g" {FS}_1_cfg.py',
    "SEED=$(( ($1 * 1000 + $2) % 900000000 + 1 ))",
    f'cat >> {FS}_1_cfg.py << EOF',
    "from IOMC.RandomEngine.RandomServiceHelper import RandomNumberServiceHelper",
    "randHelper = RandomNumberServiceHelper(process.RandomNumberGeneratorService)",
    "randHelper.resetSeeds($SEED)",
    "process.source.firstLuminosityBlock = cms.untracked.uint32($(( $2 + 1 )))",
    "EOF",
    sep,
    f'echo "cmsRun {FS}_1_cfg.py"',
    f"cmsRun {FS}_1_cfg.py",
    sep,
    'echo "List all root files = "',
    "ls *.root",
    sep,
    'echo "Loading CMSSW env for MiniAOD step"',
] + newEnv("CMSSW_15_0_19_patch2") + [
    # process all events of the previous step's output
    f'sed -i "s/^    input = cms.untracked.int32.*/    input = cms.untracked.int32(-1),/g" {MINI}_1_cfg.py',
    f'sed -i "s/^    output = cms.untracked.int32.*/    output = cms.untracked.int32(-1)/g" {MINI}_1_cfg.py',
    f'echo "==> cmsRun {MINI}_1_cfg.py"',
    f"cmsRun {MINI}_1_cfg.py",
    sep,
    'echo "List all root files = "',
    "ls *.root",
    sep,
    'echo "Loading CMSSW env for NanoAOD step"',
] + newEnv("CMSSW_15_0_22") + [
    f'sed -i "s/^    input = cms.untracked.int32.*/    input = cms.untracked.int32(-1),/g" {NANO}_1_cfg.py',
    f'sed -i "s/^    output = cms.untracked.int32.*/    output = cms.untracked.int32(-1)/g" {NANO}_1_cfg.py',
    # the McM cfg points at a DAS dataset; read the local MiniAOD instead
    f'echo "process.source.fileNames = cms.untracked.vstring(\'file:{MINI}.root\')" >> {NANO}_1_cfg.py',
    f'echo "==> cmsRun {NANO}_1_cfg.py"',
    f"cmsRun {NANO}_1_cfg.py",
    sep,
    'echo "List all root files = "',
    "ls *.root",
    sep,
    f"mv {NANO}.root {OUTNAME}_${{1}}_${{2}}.root",
    'echo "Do xrdcp output for condor"',
    f'outfile="{OUTNAME}_${{1}}_${{2}}.root"',
    'if [[ ! -f "$outfile" || ! -s "$outfile" ]]; then',
    '    echo "ERROR: $outfile missing or empty (zombie), skipping xrdcp"; exit 1',
    "fi",
    'echo "Copying $outfile to EOS"',
    'until xrdcp -f "$outfile" ${OUTDIR}/"$outfile"; do',
    "    sleep 60",
    '    echo "Retrying"',
    "done",
    sep,
    'echo "Done. Data Production Completed on $(date)"',
    sep,
]
with open(condor_file_name + ".sh", "w") as outScript:
    outScript.write("\n".join(cmds) + "\n")
os.chmod(condor_file_name + ".sh", 0o777)
print("===> Condor Executable File Created.")
print("===> Condor Submit File Created.")
print("===> Set Proxy Using:")
print("\tvoms-proxy-init --rfc --voms cms --valid 192:00")
print('\t"condor_submit ' + condor_file_name + '.submit" to submit')
