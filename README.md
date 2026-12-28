[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000785-blue)](https://doi.org/10.82901/nemar.nm000785)

# Data: Right Upper-Limb Motor Imagery fNIRS Dataset (141 SNIRF runs, Figshare v3)

This BIDS-NIRS release contains all 141 raw continuous-wave fNIRS recordings from 18 adults performing motor imagery tasks with the right upper limb. The simultaneous EEG recordings and processed MATLAB files remain on Figshare. Only the fNIRS recordings were converted to BIDS.

## Source

Weibo Yi, Jiaming Chen and Dan Wang (2025). *Data*. [Figshare, version 3](https://figshare.com/articles/dataset/Data/24123303/3). Dataset DOI [10.6084/m9.figshare.24123303.v3](https://doi.org/10.6084/m9.figshare.24123303.v3).

Please cite the dataset and the [Scientific Data descriptor](https://doi.org/10.1038/s41597-025-05286-0). The [DataCite record for this version](https://api.datacite.org/dois/10.6084/m9.figshare.24123303.v3) specifies Creative Commons Attribution 4.0 International (CC-BY-4.0). See LICENSE for the terms.

## Coverage and privacy

The conversion used all 141 NIRx recording folders in FineMI.zip. Each contains a pair of wavelength files, a header and event information. The BIDS files contain the raw light intensities in SNIRF 1.1 format, trigger events and template optode positions. The current release excludes FineMI.zip and its 141 native NIRx headers because the headers contain acquisition dates. In every SNIRF file, both `MeasurementDate` and `MeasurementTime` contain `unknown`.

Earlier Git revisions include the archive, 18 MATLAB files and earlier copies of the 141 SNIRF recordings. Those copies represent the same runs and should not be counted as additional recordings.

The 141 EEG recordings in Neuroscan CNT format, the EEG electrode location file and the 18 separate processed MATLAB files are available in the source release. This tree contains no EEG signals or original source archive. The EEG recordings of the same experiment are available in BIDS format as NEMAR dataset [nm000160](https://nemar.org/dataset/nm000160). The two datasets share no recordings.

## Recordings

The NIRx NIRScout 16x24 sampled at 7.8125 Hz (7.81 Hz rounded). The 8 sources and 8 detectors formed 24 source–detector pairs over the left sensorimotor cortex. Each pair was measured at 760 and 850 nm, giving 48 amplitude channels per run. The optode coordinates in millimetres describe the ICBM152 template cap layout. They are shared template positions.

The recordings total 34.536 hours. The label `task-motorimagery` covers all eight imagery conditions. Run numbers follow the source blocks. For one participant, run 1 contains blocks 1–4 in a single recording with 200 markers, followed by runs 5–8. The other 17 participants each have eight runs. The source note for sub-05 recommends excluding the first trial of run 6 from analysis. This release preserves it.

## Channel quality

All 6,768 channels are marked `good`. In no channel is the signal, for at least half of the recording, zero or negative, constant, flat at a ceiling (standard deviation below 0.01% of the mean in windows of one second), or below 1% of the typical light of the recording.

**Check sub-10, run 3, before computing HbO and HbR.** This run is much brighter than the other seven runs of the participant: the median of the 850 nm channels is 2.76, against 0.37 to 0.46. In 20 of the 24 channels at 850 nm the values stay above 2.6 all the time, and the pulse is only 6 to 59% as strong as in the other runs. They are probably near the upper limit of the detector, although they are not flat. These 20 channels are all 850 nm channels except S1_D2, S3_D4, S8_D4 and S8_D8.

## Events

The 141 events tables contain 5,816 markers. Of these tables, 131 have 40 markers, seven have 41, and one each has 42, 47 or 200. Marker counts need not equal the number of usable trials. The paper defines the following trigger codes, also documented in task-motorimagery_events.json.

| trial_type | Imagined movement |
| --- | --- |
| 1 | Hand opening and closing |
| 2 | Wrist flexion and extension |
| 3 | Wrist abduction and adduction |
| 4 | Elbow pronation and supination |
| 5 | Elbow flexion and extension |
| 6 | Shoulder pronation and supination |
| 7 | Shoulder abduction and adduction |
| 8 | Shoulder flexion and extension |

## Ethics and consent

Yi et al. report in the Subjects section of the [data descriptor](https://doi.org/10.1038/s41597-025-05286-0)

> All the experiments conducted in this study were approved by the ethical committee of Tianjin University (approved number: TJUE-210).

> Before the experiment, all participants signed the informed consent.

## Conversion and quality control

See [the conversion instructions](code/README) and [the NeuralReport summary](derivatives/neuralreport/README.md). The [interactive report](derivatives/neuralreport/report.html) uses a subset for figures. The loading checks cover all 141 recordings.
