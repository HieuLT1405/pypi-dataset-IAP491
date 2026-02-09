import shutil
from pathlib import Path

SRC_DIR = Path(r"D:\chainguard_pypi\malicious_src")
DST_DIR = Path(r"D:\chainguard_pypi\dataset_malicious_py")
DST_DIR.mkdir(parents=True, exist_ok=True)

def main():
    count = 0
    for pkg_dir in SRC_DIR.iterdir():
        if not pkg_dir.is_dir():
            continue
        for py_file in pkg_dir.rglob("*.py"):
            count += 1
            new_name = f"mal_{count:05d}__{py_file.name}"
            dst_path = DST_DIR / new_name
            try:
                shutil.copy2(py_file, dst_path)
            except Exception as e:
                print("Error copying", py_file, ":", e)
    print("Total .py files collected (malicious):", count)

if __name__ == "__main__":
    main()
