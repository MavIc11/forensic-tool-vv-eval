# Results

All values from a single dataset (`2020JimmyWilson.E01`), single examiner, single VM.

## Val-01 Repeatability

| Tool | Method | Runs | Result per run | Sample SD | Criterion met |
|---|---|---|---|---|---|
| Autopsy 4.22.1 | PhotoRec Carver on unallocated space | 3 valid (Run 1 retry, 2, 3) | 3254 deleted-files entries, 27 jpg, 1073 carved, 1 carved jpg matching ground-truth hash | 0 | Yes |
| FTK Imager (free) | Manual `$RECYCLE.BIN` review | 3 | 2 jpg (`$R8OPSCS.JPG` 14,708 B; `$RV0TPXM.jpg` 26,908 B) | 0 | Yes |

**Anomalous original Autopsy Run 1:** 2181 deleted-files entries, 26 jpg, 0 carved, no error shown. A retry with the scope setting verified gave the values above. The difference (3254 - 2181 = 1073) equals the carved-file count, consistent with the carver not having run in the original run. The run is excluded from the SD calculation but reported here.

Caveat: the two tools were measured on **different** recovery methods, so sigma = 0 means "consistent with itself", not a like-for-like comparison.

## Val-02 Accuracy

| Item | Value |
|---|---|
| Ground truth (standalone PhotoRec 7.2, unallocated space) | 38 files total, 1 jpg (`f0501416.jpg`) |
| Autopsy carving, correctly configured runs | 1 of 1 jpg recovered, hash match -> 100% (for this single file) |
| Autopsy carving, original misconfigured run | 0 carved |
| FTK Imager (free) carving | not available |
| Autopsy deleted-file entries, jpg/jpeg | 27 (26 metadata-based + 1 carved) |
| FTK Imager `$RECYCLE.BIN` deleted jpg | 2 |

> **TODO before publishing:** the original report quoted Autopsy carving accuracy as 0% (0/1) in Val-02. That figure came from the misconfigured ingest and is contradicted by the Val-01 retries. Re-run Val-02 with the verified scope setting and update this table. Also reconcile why Autopsy reports 1073 carved files against 38 in standalone PhotoRec (different scope / settings?).

Tool disagreement: `GreenBubbles.jpg` and `OrangeCircles.jpg` (`Users\Jimmy Wilson\AppData\Local\Microsoft\Windows Mail\Stationery`) are shown as deleted, 0-byte entries in Autopsy but as allocated files (6,406 and 6,381 bytes) in FTK Imager. Cause not established (candidates: stale MFT record vs live record; resident/non-resident attribute handling).

## Val-03 Time efficiency

| Tool | Task | Runs (s) | Mean (s) | Sample SD (s) | CV | RAM at completion |
|---|---|---|---|---|---|---|
| Autopsy | Ingest (File Type + PhotoRec Carver) | 18.12, 17.18, 17.73 | 17.68 | 0.47 | 2.7% | 71-76% |
| FTK Imager | Verify Image (MD5/SHA1) | 3.53, 2.96, 3.08 | 3.19 | 0.30 | 9.4% | 34-36% |

Note: the original report gave Autopsy SD 0.39 s (a population SD) and FTK SD 0.30 s (a sample SD). This table uses sample SD for both (`scripts/stats.py`). The tasks are not equivalent in scope, so this is not a speed ranking.

## Val-04 Error handling

| Corruption | Autopsy | FTK Imager |
|---|---|---|
| Truncated (90%) | Accepted; 141 read errors logged; carver: 0 files, 1 error | Rejected: "Image detection failed" |
| Header-corrupted | Rejected, reported as "Possible encryption detected. High entropy (8.00)" | Rejected: "Image detection failed" |
| Sector-corrupted | Accepted; 1 read error (`SYSTEM.LOG1`); carver: 5 files, 0 errors | Browsed normally; Verify Image: bad blocks, sectors 570560-570687 |

No test produced a silent failure in either tool's *error reporting*, but Autopsy's misleading encryption message and its silently skipped carver (Val-01) are both cases where an examiner could draw a wrong conclusion.
