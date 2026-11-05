# Review packet: figshare_24123303

- cid: figshare:24123303 | family: nirx | census format: nirx | device: NIRx | licence: CC-BY-4.0 | census hours 34.54 | census participants 18
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_24123303/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/fc1fc6c232/scripts/fnirs_bids (commit fc1fc6c232)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/fc1fc6c232/scripts/fnirs_bids/configs/figshare_24123303.json

## Gate report
```json
{
 "id": "figshare_24123303",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 2842,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 2679,
   "warning:JSON_KEY_RECOMMENDED": 163
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 141,
  "ok": 141,
  "data_exact": 141,
  "n_times_ok": 141,
  "time_equal": 141,
  "mne_ok": 141
 },
 "events": {
  "expected": 5816,
  "tsv": 5816,
  "src_stim_rows": 5816,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 606,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 606,
 "bytes": 402398283,
 "subjects": 18,
 "hours": 34.536,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format nirx; formats seen {'nirx': 131, 'duplicates_by_fingerprint': 0, 'added_from_listing': 10, 'listing_copies': 0}; selected 141; ok 141; fail 0; subjects 18 (census measured 18); hours 34.536; subject rules {'auto:census': 141}
- errors: 0
- first and last recordings (of 141):
  - {"bids": "sub-01/nirs/sub-01_task-motorimagery_run-1_nirs.snirf", "n_times_src": 35054, "n_times_out": 35054, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 200, "events_tsv": 200, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 4486.91, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-01/nirs/sub-01_task-motorimagery_run-5_nirs.snirf", "n_times_src": 6979, "n_times_out": 6979, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 40, "events_tsv": 40, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 893.312, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-01/nirs/sub-01_task-motorimagery_run-6_nirs.snirf", "n_times_src": 6182, "n_times_out": 6182, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 40, "events_tsv": 40, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 791.296, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-09/nirs/sub-09_task-motorimagery_run-7_nirs.snirf", "n_times_src": 6281, "n_times_out": 6281, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 40, "events_tsv": 40, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 803.968, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 48}}
  - {"bids": "sub-09/nirs/sub-09_task-motorimagery_run-8_nirs.snirf", "n_times_src": 6155, "n_times_out": 6155, "n_ch_src": 48, "data_exact": true, "time_equal": true, "events_src": 40, "events_tsv": 40, "events_from": "reader_stim", "fs": 7.8125, "duration_s": 787.84, "pos_dim": 0, "mne_ok": true, "notes": ["NIRx export: events from hdr; positions (probeInfo.mat) not converted"], "types": {"NIRSCWAMPLITUDE": 48}}
- aggregates over recordings: {'data_exact': 141, 'time_equal': 141, 'mne_ok': 141, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 141, 'events_from_reader_stim': 141}

## Tree (top level + first subject; tree total 606 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- sub-17
- sub-18
- task-motorimagery_events.json
- sub-01/nirs/sub-01_task-motorimagery_run-5_events.tsv

## dataset_description.json
```
{
  "Name": "A multi-modal dataset of electroencephalography and functional near-infrared spectroscopy recordings for motor imagery of multi-types of joints from unilateral upper limb (fNIRS part)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Yi, Weibo",
    "Chen, Jiaming",
    "Wang, Dan"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.24123303",
    "https://doi.org/10.1038/s41597-025-05286-0"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "fc1fc6c232",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.24123303",
      "URL": "https://doi.org/10.6084/m9.figshare.24123303"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1038/s41597-025-05286-0)."
}

```
## participants.tsv
```
participant_id
sub-01
sub-02
sub-03
sub-04
sub-05
sub-06
sub-07
sub-08
sub-09
sub-10
sub-11
sub-12
sub-13
sub-14
sub-15
sub-16
sub-17
sub-18

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# A multi-modal dataset of electroencephalography and functional near-infrared spectroscopy recordings for motor imagery of multi-types of joints from unilateral upper limb (fNIRS part)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

An open dataset including EEG and fNIRS recordings from 18 subjects performing eight MI tasks from four joints including hand open/close, wrist flexion/extension, wrist abduction/adduction, elbow pronation/supination, elbow flexion/extension, shoulder pronation/supination, shoulder [...]

## Source

- Repository: figshare (figshare:24123303)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.24123303
- URL: https://doi.org/10.6084/m9.figshare.24123303
- Creators (repository metadata): Yi, Weibo; Chen, Jiaming; Wang, Dan
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1038/s41597-025-05286-0 (A multi-modal dataset of electroencephalography and functional near-infrared spectroscopy recordings for motor imagery of multi-types of joints from unilateral upper limb) [dataset config (reviewed)]

## Contents of this copy

- Recordings converted: 141 of 141 selected (nirx files in the release); subjects: 18; total duration: 34.536 h.
- fNIRS recording files found by the census, by format: {'nirx': 131, 'added_from_listing': 10}. Only the nirx files were converted.
- 10 nirx files missing from the census inventory (same name and size as another file but different content) were found in the archive listing and converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'mat': 161, 'cnt': 141, 'locs': 1}. They stay available from the source repository.
- The release also contains simultaneous 64-channel EEG (Neuroscan .cnt per block, channel_location_64_neuroscan.locs) and per-subject processed files (subjectN_data_label.mat). These are not converted. run-N is the source block number.
- Tasks (BIDS task labels): motorimagery.
- Device (census): NIRx.
- Wavelengths (census, nm): 760; 850.
- Signal type (census): raw CW intensity (NIRx .wl1/.wl2).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 6768}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 18 converted subjects. Only participant_id is given as a column; see the notes below for what the release states about the participants.
- Paper: 18 right-handed healthy individuals (8 male, 10 female), aged 22-27. No per-subject table was converted.
- Census value, population: Healthy (source: paper (gold)).

## Conversion

- NIRx exports (.hdr + .wl1/.wl2) were written to SNIRF 1.1: channels are the S-D-Mask pairs in S-D-Key order, time = sample index / SamplingRate, events from the header marker table (or .evt file); durations are n/a.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 141 of 141 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: NIRx export: events from hdr; positions (probeInfo.mat) not converted.

## Optode positions

- The converted recording files carry no optode positions. Probe layouts or positions kept in other files of the release (for example probeInfo.mat or layout files) are not converted; optodes.tsv lists the optodes with n/a coordinates.
- Census position class: (a) MNI / template 3D.

## Events

- 5816 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- trial_type is the NIRx trigger code (1-8) from the header marker table. The repository description lists eight motor-imagery tasks of four joints of one upper limb; the code-to-task mapping is defined by the source release and paper. Durations are not stored in the NIRx markers.
- Condition labels found by the census (in the release files; not necessarily in events.tsv): 1; 2; 3; 4; 5; 6; 7; 8.

## Known gaps

- subject 1: blocks 1-4 are one recording in the source (run-1, 200 markers in four segments: 80/40/40/40)..
- Source note for subject 5: the first trial in block 6 needs to be dropped (it is kept here as recorded)..
- Optode positions (NIRx probeInfo.mat) are not converted..


```
## sample sub-01/nirs/sub-01_task-motorimagery_run-1_nirs.json
```
{
  "TaskName": "motorimagery",
  "SamplingFrequency": 7.8125,
  "NIRSChannelCount": 48,
  "NIRSSourceOptodeCount": 8,
  "NIRSDetectorOptodeCount": 8,
  "RecordingDuration": 4486.91,
  "RecordingType": "continuous",
  "Manufacturer": "NIRx Medizintechnik GmbH",
  "ManufacturersModelName": "NIRScout 16x24"
}

```
## sample sub-01/nirs/sub-01_task-motorimagery_run-1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 760	NIRSCWAMPLITUDE	S1	D1	760.0	n/a	good
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	n/a	good
S1_D2 760	NIRSCWAMPLITUDE	S1	D2	760.0	n/a	good
S1_D2 850	NIRSCWAMPLITUDE	S1	D2	850.0	n/a	good
S1_D5 760	NIRSCWAMPLITUDE	S1	D5	760.0	n/a	good
S1_D5 850	NIRSCWAMPLITUDE	S1	D5	850.0	n/a	good
S2_D1 760	NIRSCWAMPLITUDE	S2	D1	760.0	n/a	good
S2_D1 850	NIRSCWAMPLITUDE	S2	D1	850.0	n/a	good
S2_D2 760	NIRSCWAMPLITUDE	S2	D2	760.0	n/a	good
S2_D2 850	NIRSCWAMPLITUDE	S2	D2	850.0	n/a	good
S2_D3 760	NIRSCWAMPLITUDE	S2	D3	760.0	n/a	good
S2_D3 850	NIRSCWAMPLITUDE	S2	D3	850.0	n/a	good
S3_D2 760	NIRSCWAMPLITUDE	S3	D2	760.0	n/a	good
S3_D2 850	NIRSCWAMPLITUDE	S3	D2	850.0	n/a	good
S3_D3 760	NIRSCWAMPLITUDE	S3	D3	760.0	n/a	good
S3_D3 850	NIRSCWAMPLITUDE	S3	D3	850.0	n/a	good
S3_D4 760	NIRSCWAMPLITUDE	S3	D4	760.0	n/a	good
S3_D4 850	NIRSCWAMPLITUDE	S3	D4	850.0	n/a	good
S3_D7 760	NIRSCWAMPLITUDE	S3	D7	760.0	n/a	good
S3_D7 850	NIRSCWAMPLITUDE	S3	D7	850.0	n/a	good
S4_D3 760	NIRSCWAMPLITUDE	S4	D3	760.0	n/a	good
S4_D3 850	NIRSCWAMPLITUDE	S4	D3	850.0	n/a	good
S4_D4 760	NIRSCWAMPLITUDE	S4	D4	760.0	n/a	good
S4_D4 850	NIRSCWAMPLITUDE	S4	D4	850.0	n/a	good
S5_D5 760	NIRSCWAMPLITUDE	S5	D5	760.0	n/a	good
S5_D5 850	NIRSCWAMPLITUDE	S5	D5	850.0	n/a	good
S5_D6 760	NIRSCWAMPLITUDE	S5	D6	760.0	n/a	good
S5_D6 850	NIRSCWAMPLITUDE	S5	D6	850.0	n/a	good
S6_D2 760	NIRSCWAMPLITUDE	S6	D2	760.0	n/a	good
S6_D2 850	NIRSCWAMPLITUDE	S6	D2	850.0	n/a	good
S6_D5 760	NIRSCWAMPLITUDE	S6	D5	
```
## sample sub-01/nirs/sub-01_task-motorimagery_run-1_events.tsv
```
onset	duration	trial_type	value
111.616	n/a	1	1.0
131.584	n/a	8	1.0
150.528	n/a	6	1.0
170.624	n/a	2	1.0
189.568	n/a	3	1.0
209.664	n/a	1	1.0
227.712	n/a	3	1.0
246.656	n/a	4	1.0
265.728	n/a	8	1.0
283.648	n/a	7	1.0
303.744	n/a	3	1.0
322.688	n/a	1	1.0
342.784	n/a	4	1.0
362.752	n/a	8	1.0
382.72	n/a	3	1.0
400.768	n/a	7	1.0
419.84	n/a	5	1.0
437.76	n/a	6	1.0
455.808	n/a	8	1.0
475.776	n/a	2	1.0
495.872	n/a	5	1.0
513.92	n/a	1	1.0
531.84	n/a	4	1.0
550.912	n/a	1	1.0
568.96	n/a	7	1.0
588.928	n/a	6	1.0
608.0	n/a	2	1.0
625.92	n/a	4	1.0
644.992	n/a	7	1.0
664.96	n/a	5	1.0
685.056	n/a	6	1.0
705.024	n/a	5	1.0
725.12	n/a	3	1.0
744.064	n/a	6	1.0
763.136	n/a	2	1.0
781.056	n/a	8	1.0
801.152	n/a	4	1.0
820.096	n/a	5	1.0
839.168	n/a	2	1.0
858.112	n/a	7	1.0
890.752	n/a	3	1.0
908.8	n/a	8	1.0
928.768	n/a	1	1.0
948.736	n/a	8	1.0
967.808	n/a	4	1.0
985.856	n/a	7	1.0
1005.824	n/a	1	1.0
1023.872	n/a	6	1.0
1042.816	n/a	3	1.0
1061.888	n/a	1	1.0
1079.936	n/a	8	1.0
1097.984	n/a	6	1.0
1115.904	n/a	7	1.0
1136.0	n/a	5	1.0
1155.968	n/a	8	1.0
1175.936	n/a	5	1.0
1193.984	n/a	7	1.0
1212.032	n/a	6	1.0
1231.104	n/a	2	1.0
1251.072	n/a	7	1.0
1269.12	n/a	3	1.0
1287.04	n/a	2	1.0
1307.136	n/a	6	1.0
1327.104	n/a	5	1.0
1347.2	n/a	2	1.0
1367.168	n/a	1	1.0
1385.216	n/a	4	1.0
1405.184	n/a	3	1.0
1425.152	n/a	4	1.0
1444.224	n/a	5	1.0
1463.168	n/a	2	1.0
1483.264	n/a	4	1.0
1501.312	n/a	5	1.0
1520.256	n/a	6	1.0
1540.224	n/a	2	1.0
1560.32	n/a	3	1.0
1580.288	n/a	8	1.0
1599.36	n/a	7	1.0
1618.304	n/a	1	1.0
1638.4	n/a	4	1.0
1748.608	n/a	3	1.
```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
S2	source	n/a	n/a	n/a	n/a	n/a	n/a
S3	source	n/a	n/a	n/a	n/a	n/a	n/a
S4	source	n/a	n/a	n/a	n/a	n/a	n/a
S5	source	n/a	n/a	n/a	n/a	n/a	n/a
S6	source	n/a	n/a	n/a	n/a	n/a	n/a
S7	source	n/a	n/a	n/a	n/a	n/a	n/a
S8	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a
D2	detector	n/a	n/a	n/a	n/a	n/a	n/a
D3	detector	n/a	n/a	n/a	n/a	n/a	n/a
D4	detector	n/a	n/a	n/a	n/a	n/a	n/a
D5	detector	n/a	n/a	n/a	n/a	n/a	n/a
D6	detector	n/a	n/a	n/a	n/a	n/a	n/a
D7	detector	n/a	n/a	n/a	n/a	n/a	n/a
D8	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
