# Test protocols

## Environment
- Host: Windows 11, 16 GB RAM. Guest VM: Windows 11, 8 GB RAM, 100 GB disk, VMware Workstation.
- Network isolated during testing. Snapshots: `Clean_OS` -> `Tools_Installed`; revert to `Tools_Installed` before every run.
- Dataset: `2020JimmyWilson.E01` (NIST CFReDS), 309,818,835 bytes. Original never modified.

## Dataset integrity (before any test)
1. Hash the E01 file with `Get-FileHash` (MD5, SHA1, SHA256) and record the values.
2. Load the image in Autopsy and FTK Imager; compare the **content** hashes they report.
3. Expect the file hash and content hash to differ: the first covers the whole E01 container, the second the evidence data inside it. Tool-vs-tool content hashes should match.

## Val-01 Repeatability
- 3 runs per tool, fresh case / fresh tool instance each time, same configuration.
- Autopsy: File Type Identification + PhotoRec Carver, **"Run ingest modules on: All files, directories and unallocated space"** (this dropdown resets to "Not Unallocated Space" for every new case; verify it each time).
- Autopsy metrics: Deleted Files (All), Deleted jpg/jpeg, carved file count, carved jpg hash vs ground truth.
- FTK Imager (free): manual `$RECYCLE.BIN` review of every SID folder (no automated deleted-file filter in the free version).
- Acceptance: sample SD <= 1 file OR SD/mean <= 2%.
- Any run that deviates is **reported**, investigated, repeated, and only then excluded with the reason stated.

## Val-02 Accuracy
- Ground truth: raw (.dd) conversion of the E01 (FTK Imager export, format conversion only), then standalone PhotoRec 7.2 on unallocated space. Record counts and MD5s of recovered files.
- Report **carving-based** and **metadata-based** recovery separately; never blend them.
- Accuracy = correct matches / ground-truth files x 100, matched by hash.
- Report cases of tool disagreement on file status separately from accuracy.

## Val-03 Time efficiency
- 3 runs per tool. Autopsy: full ingest (File Type + PhotoRec Carver). FTK Imager: Verify Image (MD5/SHA1).
- Time with stopwatch (start at task launch, stop at tool-reported completion). Record RAM % at completion from Task Manager.
- Report **sample** SD and CV. Tasks are not equivalent in scope; do not claim one tool is "faster" at the same work.

## Val-04 Error handling
Work on copies only; record the SHA-256 of the original before and after.
| Variant | Corruption |
|---|---|
| HEADER_CORRUPT.E01 | first 512 bytes overwritten with random bytes |
| SECTOR_CORRUPT.E01 | 4096 bytes at the file midpoint overwritten with random bytes |
| TRUNCATED.E01 | file cut to 90% of original length |

For each tool and variant record: accepted/rejected, message shown, errors logged, partial results, whether the failure was silent.
