"""Create the three corrupted working copies used in Val-04.
The original E01 is only read, never modified.

Usage: python make_corrupted_images.py ORIGINAL.E01 OUTPUT_DIR
"""
import hashlib, os, shutil, sys

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main(src, outdir):
    os.makedirs(outdir, exist_ok=True)
    before = sha256(src)
    print("original SHA-256 (before):", before)
    size = os.path.getsize(src)

    # 1) header corruption: first 512 bytes -> random
    p = os.path.join(outdir, "HEADER_CORRUPT.E01")
    shutil.copyfile(src, p)
    with open(p, "r+b") as f:
        f.write(os.urandom(512))

    # 2) sector corruption: 4096 random bytes at the midpoint
    p = os.path.join(outdir, "SECTOR_CORRUPT.E01")
    shutil.copyfile(src, p)
    with open(p, "r+b") as f:
        f.seek(size // 2)
        f.write(os.urandom(4096))

    # 3) truncation: keep 90% of the file
    p = os.path.join(outdir, "TRUNCATED.E01")
    shutil.copyfile(src, p)
    with open(p, "r+b") as f:
        f.truncate(int(size * 0.9))

    after = sha256(src)
    print("original SHA-256 (after): ", after)
    assert before == after, "original was modified!"
    print("OK: original unchanged; corrupted copies in", outdir)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
