[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001212-blue)](https://doi.org/10.82901/nemar.nm001212)

# Pinprick-induced gamma-band oscillations are not a useful electrophysiological marker of pinprick hypersensitivity in humans: EEG dataset.

Continuous EEG, re-referenced to the nose by the source authors, of healthy volunteers during robot-controlled mechanical pinprick stimulation of the right volar forearm, before and after high-frequency electrical stimulation (HFS) of the skin (Gousset et al., Clinical Neurophysiology, 2023). Task `pinprickprehfs` is the recording before HFS and `pinprickposthfs` the recording after HFS, following the upstream file names.

## Contents
- 20 participants, 40 EEG recordings, 9.0 hours in total (from the sidecar `RecordingDuration` values).
- Task label(s): pinprickprehfs, pinprickposthfs. There are no sessions.
- Channels: 2 recording(s) with 64 channels; 28 recording(s) with 65 channels; 10 recording(s) with 73 channels.
- Subject labels follow the upstream file numbering; no participant was added, merged or split.

## Signals
The source EEGLAB `.set` files (1024 Hz) were rewritten as BrainVision (IEEE float32) with MNE-Python and pybv; sample values agree to float32 precision. EEG was acquired at 1024 Hz with a 64-electrode BioSemi system (10-10 layout). The source authors re-referenced it offline to an external nose electrode before deposition, so the dataset is marked as a derivative; the upstream record otherwise calls the signals raw. Every recording has 64 EEG channels; the number of additional external inputs (EXG, typed MISC) and the presence of a Status channel differ between recordings as in the source files (see Channels above and `channels.tsv`).

## Events
`trial_type` in `events.tsv` keeps the marker names of the source files; `value` is an integer code assigned in this conversion, the same for each name in every recording. The upstream record does not document the marker names.

## Not included
The upstream archive provides no per-participant demographics; `participants.tsv` lists subject labels only. The paper reports 4 men and 16 women aged 19-35 years.

## Channel types and sampling rates
Channel types in `channels.tsv`: EEG, MISC, TRIG. EEG sidecar `SamplingFrequency` values: 1024 Hz.

## Status channel (added in 1.1.2)
Ten recordings have a `Status` channel. Only in sub-11 (2 recordings) is it a clean trigger, typed `TRIG`. In the other 8 it is typed `MISC` since version 1.1.2:
- sub-02, sub-04, sub-17: the values of `EXG1` were subtracted from `Status`, probably when the source authors re-referenced all channels, so it looks like an EEG signal. `Status` + `EXG1` restores the trigger: it rises by one unit at the events.
- sub-01: `Status` holds no trigger steps. They cannot be restored, because `EXG1` is zero in both recordings.

The event tables are not affected; use `events.tsv` for the event times.

## Directory layout
- `dataset_description.json`, `participants.tsv`, `participants.json`, `README`, `CHANGES`, `LICENSE` at the top level.
- `sub-<label>/eeg/`: signal files with their `_eeg.json`, `_channels.tsv` and `_events.tsv`/`.json` files; `sub-<label>/*_scans.tsv` lists them.
- `derivatives/neuralreport/`: automated signal quality report.

## Source
Upstream record: https://figshare.com/articles/dataset/EEG_dataset_Pinprick-induced_gamma-band_oscillations_are_not_a_useful_electrophysiological_marker_of_pinprick_hypersensitivity_in_humans/23690877/2 (DOI 10.6084/m9.figshare.23690877.v2, version 2), CC-BY-4.0. The figshare API record states no licence; CC-BY-4.0 is taken from the DataCite rights of the record DOI.
Associated publication: https://doi.org/10.1016/j.clinph.2023.06.018

Please cite the upstream record and the associated publication. Record creators: Emanuel van den broeke.

## Ethics
The associated paper (https://doi.org/10.1016/j.clinph.2023.06.018) states: "Approval for the experiment was obtained from the local Ethical Committee (Commission d’Éthique Biomédicale Hospitalo-Facultaire) of the Université catholique de Louvain (UCL) (B403201316436)." It also states that all participants signed an informed consent form.

## Licence
CC-BY-4.0, see `LICENSE`.

## Quality report
`derivatives/neuralreport/` holds an automated signal quality report.
