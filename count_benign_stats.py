import os
from pathlib import Path

def count_stats(dataset_name: str, dataset_path: Path):
    if not dataset_path.exists():
        print(f"Path not found: {dataset_path}")
        return

    packages = [p for p in dataset_path.iterdir() if p.is_dir()]
    num_packages = len(packages)

    num_py_files = 0
    num_lines = 0

    for pkg in packages:
        for path, dirs, files in os.walk(pkg):
            for f in files:
                if f.endswith(".py"):
                    num_py_files += 1
                    fp = Path(path) / f
                    try:
                        with fp.open("r", encoding="utf-8", errors="ignore") as fh:
                            num_lines += sum(1 for _ in fh)
                    except Exception:
                        # lỗi encoding thì bỏ qua file đó
                        pass

    print(f"{dataset_name}: {num_packages} packages, {num_py_files} .py files, {num_lines} lines of code")


def main():
    # Thống kê benign
    benign_path = Path(r"D:\chainguard_pypi\benign_src")
    count_stats("Benign", benign_path)

    # Thống kê malicious
    malicious_path = Path(r"D:\chainguard_pypi\malicious_src")
    count_stats("Malicious", malicious_path)


if __name__ == "__main__":
    main()
