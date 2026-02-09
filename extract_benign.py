import zipfile
import tarfile
from pathlib import Path

SRC_DIR = Path(r"D:\chainguard_pypi\benign_popular_notyet")
OUT_DIR = Path(r"D:\chainguard_pypi\benign_src_full")
OUT_DIR.mkdir(parents=True, exist_ok=True)

for pkg in SRC_DIR.iterdir():
    if not pkg.is_file():
        continue

    suffix = pkg.suffix.lower()
    name = pkg.stem
    out_subdir = OUT_DIR / name

    # bỏ qua file .txt
    if suffix == ".txt":
        continue

    if out_subdir.exists():
        continue
    out_subdir.mkdir(parents=True, exist_ok=True)

    # .whl và .zip → dùng zipfile
    if suffix in {".whl", ".zip"}:
        with zipfile.ZipFile(pkg, "r") as zf:
            zf.extractall(out_subdir)
        print(f"Extracted (zip/wheel): {pkg.name}")

    # .tar, .tar.gz, .tar.bz2, .tar.xz → dùng tarfile
    elif suffix in {".gz", ".bz2", ".xz"} or pkg.name.endswith(".tar"):
        with tarfile.open(pkg, "r:*") as tf:
            tf.extractall(out_subdir)
        print(f"Extracted (tar): {pkg.name}")

    else:
        print(f"Skip unsupported: {pkg}")
