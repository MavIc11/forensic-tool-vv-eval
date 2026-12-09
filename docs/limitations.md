# Limitations and known issues

- **One dataset.** Results may not generalise to other file systems, mobile images, RAID or heavily fragmented media.
- **Two tools, one not open source.** FTK Imager is free but proprietary, and the free version lacks carving and deleted-file filters. Findings about it do not apply to full FTK.
- **Weak ground truth.** The reference is a single jpg found by another tool (PhotoRec), not a pre-documented answer key. Planting known files in a purpose-built image would be stronger.
- **Different methods compared.** Autopsy was measured on carving, FTK Imager on metadata review; repeatability and timing are not like-for-like.
- **Deterministic tools.** Sample SD = 0 over three runs is an expected result, not strong evidence.
- **Hand timing.** Stopwatch timing is noisy for sub-5-second tasks; resource figures are visual Task Manager estimates, not logs.
- **Small corruption sample.** One instance of each corruption type, one location.
- **Single examiner and environment.**
- **Open items:** the Val-02 re-run; reconciling 1073 carved files with 38 ground-truth files; the GreenBubbles/OrangeCircles disagreement.
