# Receipt: the Status channel of sub-01 holds no trigger steps

**Claim**: in both sub-01 recordings, `Status` holds no trigger steps; typed `MISC` (was `TRIG`).

**Source**
- NEMAR nm001212 `origin/main` `17e083f2a1bd9a3462b9772dc378dbda6294b856`: `sub-*/eeg/*_channels.tsv`, `*_eeg.vhdr` (73 channels, `IEEE_FLOAT_32`, `MULTIPLEXED`, 1024 Hz for sub-01), `*_events.tsv` and the git-annex keys of `*_eeg.eeg`.
- `.eeg` content of `sub-01_task-pinprickprehfs` and `sub-01_task-pinprickposthfs`, downloaded from NEMAR on 2026-12-22 (at `9c21ad2`, before the 1.1.0 task relabelling; the keys are unchanged at main). Their size and sha256 equal the SHA256E key at main.
- The other 8 recordings with a `Status` channel (sub-02, sub-04, sub-11, sub-17) were not available and were not checked.

**Method** (`2026-12-24_status-channel-sub-01.py`, Python 3.12, NumPy, pandas, SciPy; reads only the two paths given)
- Samples read as float32 from the `.eeg`, in the `.vhdr` channel order (equal to `channels.tsv`). No scaling: every statistic below is scale-free.
- `Status`: number of distinct values; fraction of samples that differ from the previous one.
- Steps: threshold = 99.9 % quantile of |first difference| of `Status` over the recording. For each `Comment/65535` event in `events.tsv` (column `sample`): whether the largest |first difference| within ±5 samples exceeds it.
- Correlation: all 73 channels band-passed 1-40 Hz (4th-order Butterworth, zero-phase `sosfiltfilt`); largest |Pearson r| between `Status` and each other channel (EXG1 is constant and gives no r).

**Result**

```
nm001212 main: 17e083f2a1bd9a3462b9772dc378dbda6294b856

| recording | Status type at main | .eeg sha256 = annex key | samples | distinct Status values | fraction of samples that differ from the previous one | Comment/65535 events with a jump > 99.9% quantile of |diff| within ±5 samples | max |r| with another channel (1-40 Hz) | channel of max |r| |
|---|---|---|---|---|---|---|---|---|
| sub-01_task-pinprickposthfs | TRIG | True | 837632 | 3118 | 0.944 | 0 of 38 | 0.051 | EXG7 |
| sub-01_task-pinprickprehfs | TRIG | True | 846848 | 1906 | 0.945 | 0 of 40 | 0.049 | C1 |
| sub-02_task-pinprickposthfs | TRIG | not on disk |  |  |  |  |  |  |
| sub-02_task-pinprickprehfs | TRIG | not on disk |  |  |  |  |  |  |
| sub-04_task-pinprickposthfs | TRIG | not on disk |  |  |  |  |  |  |
| sub-04_task-pinprickprehfs | TRIG | not on disk |  |  |  |  |  |  |
| sub-11_task-pinprickposthfs | TRIG | not on disk |  |  |  |  |  |  |
| sub-11_task-pinprickprehfs | TRIG | not on disk |  |  |  |  |  |  |
| sub-17_task-pinprickposthfs | TRIG | not on disk |  |  |  |  |  |  |
| sub-17_task-pinprickprehfs | TRIG | not on disk |  |  |  |  |  |  |

2 of 10 recordings with a Status channel checked (on disk, sha256 = annex key)
```

At this head, `Status` is `MISC` in the two sub-01 `channels.tsv`, and their `eeg.json` give `MiscChannelCount` 9 and `TriggerChannelCount` 0 (8 EXG + `Status`; no trigger channel). The other 8 rows stay `TRIG`.

**Coverage**: 2 of the 2 recordings changed (sub-01); 2 of the 10 recordings with a `Status` channel.

Run: `python code/receipts/2026-12-24_status-channel-sub-01.py <nm001212 clone> <folder with the annexed .eeg files>`.
