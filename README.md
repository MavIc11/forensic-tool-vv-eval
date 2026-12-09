# Forensic Tool V&V: Autopsy vs FTK Imager (small comparative evaluation)

A small, reproducible verification & validation (V&V) study of two widely used
digital forensic tools, **Autopsy** (open source) and **FTK Imager** (free, proprietary),
tested against a public NIST CFReDS image. Originally a final year project
(Bachelor of Computer Science, Network Technology & Cyber Security).

> **Scope note:** this is a single-dataset, single-examiner study of two tools.
> It shows how a repeatable test protocol surfaces tool behaviours worth knowing about.
> It is **not** a certification of either tool.

## What was tested

| ID | Test | Question |
|----|------|----------|
| Val-01 | Repeatability | Does the same tool give the same result across repeated runs? |
| Val-02 | Accuracy | How do results compare with an independent reference (ground truth)? |
| Val-03 | Time efficiency | How long does each tool take, and with what resource use? |
| Val-04 | Error handling | What happens on truncated, header-corrupted and sector-corrupted images? |

## Headline findings

1. Both tools were repeatable (sample sigma = 0 on file counts) once configured correctly.
2. Autopsy's ingest can **complete with no error while the carving module did not run** (one observed instance, caused by an unstated scope setting).
3. Autopsy reported a header-corrupted image as **"possible encryption (entropy 8.00)"**, which could mislead an examiner.
4. FTK Imager's *Verify Image* **pinpointed the exact bad sector range** (570560-570687) in a sector-corrupted image; Autopsy only logged one file-level read error.
5. The tools **disagreed on file status** for two files (deleted/0-byte in Autopsy, allocated in FTK Imager).
6. Hashing the E01 file with PowerShell and hashing its contents in a forensic tool give different values by design.

Details: [`docs/results.md`](docs/results.md). Method: [`docs/protocols.md`](docs/protocols.md).
Caveats: [`docs/limitations.md`](docs/limitations.md).

## Repository layout

```
docs/protocols.md      test protocols Val-01..Val-04 and acceptance criteria
docs/results.md        result tables
docs/limitations.md    limitations and known issues
results/*.csv          raw summary data
scripts/make_corrupted_images.py   builds the 3 corrupted working copies
scripts/stats.py                   mean / sample SD / CV from run times
```

## Reproducing

1. Download `2020JimmyWilson.E01` from NIST CFReDS (https://cfreds.nist.gov/).
2. Record its SHA-256 (`Get-FileHash` / `sha256sum`) before doing anything else.
3. Use a VM with a clean snapshot, reverting before each run.
4. Tools: Autopsy 4.22.1, FTK Imager 4.7.x, PhotoRec 7.2 (ground truth).
5. Follow `docs/protocols.md`. Create corrupted copies with `scripts/make_corrupted_images.py` (never modify the original).

## Author

Pratyush Aryal ([@MavIc11](https://github.com/MavIc11))

Repo: https://github.com/MavIc11/forensic-tool-vv-eval

## Licence

MIT (see `LICENSE`). The dataset belongs to NIST CFReDS and is not redistributed here.
