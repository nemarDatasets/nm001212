"""nm001212: content of the `Status` channel typed TRIG in channels.tsv (receipt).

python receipt.py <nm001212 clone> <dir holding annexed .eeg files, any layout>

Reads only the paths given; the .eeg files are found by their annex key.
Prints per-recording statistics, no signal values.
"""

import hashlib
import io
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import signal

clone, data = Path(sys.argv[1]), Path(sys.argv[2])
WINDOW = 5  # samples on each side of an onset
STEP_QUANTILE = 0.999


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 24), b""):
            h.update(chunk)
    return h.hexdigest()


head = git("rev-parse", "origin/main").strip()
print("nm001212 main:", head)
on_disk = {p.name: p for p in data.rglob("SHA256E-*.eeg") if p.is_file()}
rows = []
tracked = git("ls-tree", "-r", "--name-only", head).split()
for tsv in sorted(p for p in tracked if p.startswith("sub-") and p.endswith("_channels.tsv")):
    channels = pd.read_csv(io.StringIO(git("show", f"{head}:{tsv}")), sep="\t")
    if "Status" not in set(channels.name):
        continue
    stem = tsv.removesuffix("_channels.tsv")
    status_type = channels.set_index("name").at["Status", "type"]
    key = git("show", f"{head}:{stem}_eeg.eeg").strip().rsplit("/", 1)[-1]
    if key not in on_disk:
        rows.append((stem.rsplit("/", 1)[-1], status_type, "not on disk", *[""] * 6))
        continue
    path = on_disk[key]
    size, digest = key.removeprefix("SHA256E-s").removesuffix(".eeg").split("--")
    ok = path.stat().st_size == int(size) and sha256(path) == digest
    vhdr = git("show", f"{head}:{stem}_eeg.vhdr")
    n_ch = int(vhdr.split("NumberOfChannels=")[1].split()[0])
    sfreq = 1e6 / float(vhdr.split("SamplingInterval=")[1].split()[0])
    assert "BinaryFormat=IEEE_FLOAT_32" in vhdr and "DataOrientation=MULTIPLEXED" in vhdr, stem
    names = [line.split("=", 1)[1].split(",")[0] for line in vhdr.splitlines() if line.startswith("Ch") and "=" in line]
    assert names == list(channels.name), f"{stem}: .vhdr and channels.tsv channel order differ"
    x = np.fromfile(path, dtype="<f4").reshape(-1, n_ch).T.astype(np.float64)
    status = x[names.index("Status")]
    others = [i for i, name in enumerate(names) if name != "Status"]

    jumps = np.abs(np.diff(status))
    threshold = np.quantile(jumps, STEP_QUANTILE)
    events = pd.read_csv(io.StringIO(git("show", f"{head}:{stem}_events.tsv")), sep="\t")
    onsets = events.loc[events.trial_type == "Comment/65535", "sample"].to_numpy(int)
    stepped = sum(jumps[max(s - WINDOW, 0) : s + WINDOW].max() > threshold for s in onsets)

    sos = signal.butter(4, [1, 40], btype="bandpass", fs=sfreq, output="sos")
    filtered = signal.sosfiltfilt(sos, x[[names.index("Status"), *others]], axis=1)
    r = np.corrcoef(filtered)[0, 1:]
    best = int(np.nanargmax(np.abs(r)))
    rows.append((
        stem.rsplit("/", 1)[-1], status_type, ok, x.shape[1], len(np.unique(status)),
        f"{(jumps > 0).mean():.3f}", f"{stepped} of {len(onsets)}", f"{np.nanmax(np.abs(r)):.3f}", names[others[best]],
    ))

head_row = ("recording", "Status type at main", ".eeg sha256 = annex key", "samples", "distinct Status values",
            "fraction of samples that differ from the previous one",
            f"Comment/65535 events with a jump > {STEP_QUANTILE:.1%} quantile of |diff| within ±{WINDOW} samples",
            "max |r| with another channel (1-40 Hz)", "channel of max |r|")
print("\n| " + " | ".join(head_row) + " |\n|" + "---|" * len(head_row))
for row in rows:
    print("| " + " | ".join(str(v) for v in row) + " |")
print(f"\n{sum(r[2] is True for r in rows)} of {len(rows)} recordings with a Status channel checked (on disk, sha256 = annex key)")
