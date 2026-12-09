# CMS Private Signal Production

## MCM Info

### 2024
- Campaign: `RunIII2024Summer24`, fast simulation, t-channel DM (tChannelDM, S3M `bbMET`)
- Gridpacks: `tchannelDM` list in `gridpackList.py` (`LAMBDA >= 2p2`; `LAMBDA` 1p0, 1p5 and 2p0 are commented out). The earlier 2HDMa gridpacks are under the `2hdma` key: `/eos/cms/store/group/phys_susy/sus-23-008/run3_2HDMa_typeII_bbdm_gridpacks_LHAID325300`
- Fragment: `mcm-scripts/BBDM-tChannelDM-fastsim_Par-LO-5f_TuneCP5_13p6TeV_madgraph-pythia8-fragment.py`
   - One `grid_points` entry per gridpack, all with equal weight `grid_weight = 1.0 / len(grid_points)`
   - Set `gridpack_dir` to where the tChannelDM gridpacks are installed (check before use)
   - Regenerate the entries if `gridpackList.py` changes
- McM steps (all `el8_amd64_gcc12`):
   - FSGenPremix (CMSSW_14_0_22_patch1, `140X_mcRun3_2024_realistic_v26`): `mcm-scripts/step1_NPS-RunIII2024Summer24FSGenPremix-00047.sh`
   - MiniAODv6 (CMSSW_15_0_19_patch2, `150X_mcRun3_2024_realistic_v2`, era `Run3_2024_FastSim`): `mcm-scripts/step2_NPS-RunIII2024Summer24MiniAODv6-01155.sh`
   - NanoAODv15 (CMSSW_15_0_22, `150X_mcRun3_2024_realistic_v2`, era `Run3_2024_FastSim`): `mcm-scripts/step3_NPS-RunIII2024Summer24NanoAODv15-01155.sh`
- `condor_setup.py` runs the three fast-sim steps (FSGenPremix, MiniAODv6, NanoAODv15) using the `NPS-RunIII2024Summer24*_cfg.py` files in the top directory. The `tchannelDM` grid points are mixed in the fragment, so each job gets a unique seed and lumi block instead of a per-gridpack argument.

### 2022
- Full simulation scripts download from: [GEN-chain_Run3Summer22wmLHEGS_flowRun3Summer22DRPremix_flowRun3Summer22MiniAODv4_flowRun3Summer22NanoAODv12-00313](https://cms-pdmv-prod.web.cern.ch/mcm/chained_requests?prepid=GEN-chain_Run3Summer22wmLHEGS_flowRun3Summer22DRPremix_flowRun3Summer22MiniAODv4_flowRun3Summer22NanoAODv12-00313)
   - wmLHEGENSIM (CMSSW_12_4_14_patch3): https://cms-pdmv-prod.web.cern.ch/mcm/requests?prepid=GEN-Run3Summer22wmLHEGS-00481
   - DIGIPremix (CMSSW_12_4_14_patch3): https://cms-pdmv-prod.web.cern.ch/mcm/requests?prepid=GEN-Run3Summer22DRPremix-00328
   - MiniAOD (CMSSW_13_0_13): https://cms-pdmv-prod.web.cern.ch/mcm/requests?prepid=GEN-Run3Summer22MiniAODv4-00317
   - NanoAOD (CMSSW_13_0_13): https://cms-pdmv-prod.web.cern.ch/mcm/requests?prepid=GEN-Run3Summer22NanoAODv12-00317

## Inputs

1. Number of steps:
  - Step:1: CMSSWVersion, Python Config, Number of events, RandomSeed, Gridpack Name with path, Output File name
  - Step:2: CMSSWVersion, Python Config
  - Step:3: CMSSWVersion, Python Config
  - Step:4: CMSSWVersion, Python Config
  - Step:5: CMSSWVersion, Python Config
  - Step:6: CMSSWVersion, Python Config

# General Information

For the CMSSW full simulation, first choose the campaign which is closest to your analysis.

1. Select one campaign. For example I choose: https://cms-pdmv-prod.web.cern.ch/mcm/requests?prepid=GEN-Run3Summer22NanoAODv12-00317

2. Go to the chains and select each chain one by one and do the following for each of them.

   1. On "Actions" click on "view chains": you will see a chain of McM processes connected by arrows and ending with your chosen NanoAOD sample.
   1. For *each* of these processes (click on them one by one), on "Actions" click on "get setup command" to get a piece of bash script - in this case 4 pieces.
   1. Save each pieced in different `<filename>_1.sh, <filename>_2.sh, <filename>_3.sh, <filename>_4.sh` files, as present in the mcm-scripts/ directory.
   1. In the last script, which produces the configuration file for nanoAOD, the string `NANOEDMAODSIM` has to be replaced with `NANOAODSIM` in cmsDriver command
   1. Brief introduction of each file is given here[^intro_files].

[^intro_files]: First step is known as the GEN-SIM step. Second one is DR1 and DR2 third one will generate MINIAOD and finally the fourth one will create the NanoAOD files.

3. Now run each script one by one. First script will give you one *.py file 2nd one should give you two *.py files and third and fourth one should give you one *.py files each.

3. Now append the random number generator at the end of first *.py file. So, that each time when you generate the GEN-SIM file from the gridpack it will generate independent set of events else it will just generate the same copies each time.

   patch to add random number generator:

   ```bash
   cat << EOF >> testLHE-GEN.py
   from IOMC.RandomEngine.RandomServiceHelper import RandomNumberServiceHelper
   randSvc = RandomNumberServiceHelper(process.RandomNumberGeneratorService)
   randSvc.populate()
   EOF
   ```

   where, `testLHE-GEN.py` is the name of first configuration file.

   **NOTE**: Also in the first *.py you need to see if the initial, final and intermediate states are not same then you might need to edit the pythia fragment part. Generally, this part [B2G-RunIIFall18wmLHEGS-01725_1_cfg.py#L98-L162](https://github.com/ram1123/CMS_FulllSimulation/blob/3fb13d4dffe1b3160b1616a4b2ac569f42b84207/B2G-RunIIFall18wmLHEGS-01725_1_cfg.py#L98-L162)

4. Test each python configuration one after another in appropriate sequence to check if its fine. *There might be an issue of name of input root files. The script might not taking the input of previous step automatically because of naming difference. So you need to fix it.*

5. Finally submit the condor job.


# Condor Job Submission

```sh
git clone https://github.com/tiwariPC/CMS-privateSignalProduction.git
cd CMS-privateSignalProduction
```

1. place all the python configuration file inside the directory `CMS-privateSignalProduction`.
2. Update the `privateSignalProduction.submit` and `privateSignalProduction.sh` files.
    1. In file `privateSignalProduction.sh` you need to replace the python configuration file name at appropriate places.
    1. Add the appropriate number of events and jobs. For example:
        1. If you want 50k events then you can change `Queue 50` in the submit file and put 1000 in each python configuration files.
3. To create ```.sh``` and ```.submit``` file for the condor submission
```python condor_setup.py ```

4. submit the condor jobs.

```sh
voms-proxy-init --rfc --voms cms --valid 192:00
condor_submit privateSignalProduction.submit
```
