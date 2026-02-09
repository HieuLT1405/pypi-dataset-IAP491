import tarfile
from pathlib import Path

RAW_DIR = Path(r"D:\chainguard_pypi\malicious_src_raw")
OUT_DIR = Path(r"D:\chainguard_pypi\malicious_src")
OUT_DIR.mkdir(parents=True, exist_ok=True)

def safe_extract(tar, path):
    for member in tar.getmembers():
        member_path = Path(path, member.name)
        if not str(member_path.resolve()).startswith(str(Path(path).resolve())):
            continue
        tar.extract(member, path)

def main():
    archives = list(RAW_DIR.glob("*.tar.gz"))
    print("Total archives to extract:", len(archives))

    for arch in archives:
        pkg_name = arch.stem  # bỏ .tar.gz
        target_dir = OUT_DIR / pkg_name
        if target_dir.exists():
            continue
        target_dir.mkdir(parents=True, exist_ok=True)
        try:
            with tarfile.open(arch, "r:gz") as tar:
                safe_extract(tar, target_dir)
        except Exception as e:
            print("Error extracting", arch, ":", e)

    print("Done extracting.")

if __name__ == "__main__":
    main()
