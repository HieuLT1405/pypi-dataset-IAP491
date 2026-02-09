import random
import shutil
from pathlib import Path

SRC_DIR = Path(r"D:\chainguard_pypi\benign_src_full")
DST_DIR = Path(r"D:\chainguard_pypi\benign_src")
DST_DIR.mkdir(parents=True, exist_ok=True)

MAX_PACKAGES = 300

def main():
    # Lấy danh sách thư mục con trực tiếp (mỗi thư mục = 1 package)
    all_pkgs = [p for p in SRC_DIR.iterdir() if p.is_dir()]
    total = len(all_pkgs)
    print("Total benign packages found:", total)

    if total <= MAX_PACKAGES:
        print(f"Số package lành ({total}) <= {MAX_PACKAGES}, sẽ copy hết.")
        selected = all_pkgs
    else:
        print(f"Chọn ngẫu nhiên {MAX_PACKAGES} package trong số {total}.")
        random.seed(42)
        selected = random.sample(all_pkgs, MAX_PACKAGES)

    count = 0
    for pkg_dir in selected:
        dst_pkg_dir = DST_DIR / pkg_dir.name
        if dst_pkg_dir.exists():
            continue
        try:
            shutil.copytree(pkg_dir, dst_pkg_dir)
            count += 1
        except Exception as e:
            print("Error copying", pkg_dir, ":", e)

    print("Total benign packages copied:", count)

if __name__ == "__main__":
    main()
