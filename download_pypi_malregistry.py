import os
import random
import time
from pathlib import Path

import requests
from tqdm import tqdm

# Thư mục để lưu file .tar.gz tải về
RAW_DIR = Path(r"D:\chainguard_pypi\malicious_src_raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Thư mục đích sau khi giải nén (bước 3 mới dùng)
OUT_DIR = Path(r"D:\chainguard_pypi\malicious_src")
OUT_DIR.mkdir(parents=True, exist_ok=True)

BASE_API = "https://api.github.com"
REPO = "lxyeternal/pypi_malregistry"

GITHUB_TOKEN = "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" 

MAX_TARBALLS = 250

session = requests.Session()
if GITHUB_TOKEN:
    session.headers.update({"Authorization": f"token {GITHUB_TOKEN}"})


def github_get(url, params=None):
    while True:
        r = session.get(url, params=params)
        if r.status_code == 403 and "rate limit" in r.text.lower():
            print("Hit rate limit, sleeping 60s...")
            time.sleep(60)
            continue
        r.raise_for_status()
        return r.json()


def list_top_level_dirs():
    url = f"{BASE_API}/repos/{REPO}/contents"
    items = github_get(url)
    dirs = [it for it in items if it["type"] == "dir"]
    return dirs


def list_tarballs_for_package(pkg_dir):
    url = f"{BASE_API}/repos/{REPO}/contents/{pkg_dir['path']}"
    items = github_get(url)
    tarballs = []

    for it in items:
        if it["type"] == "file" and it["name"].endswith(".tar.gz"):
            tarballs.append(it)
        elif it["type"] == "dir":
            sub_url = f"{BASE_API}/repos/{REPO}/contents/{it['path']}"
            sub_items = github_get(sub_url)
            for sit in sub_items:
                if sit["type"] == "file" and sit["name"].endswith(".tar.gz"):
                    tarballs.append(sit)
    return tarballs


def main():
    existing_files = list(RAW_DIR.glob("*.tar.gz"))
    existing_count = len(existing_files)
    print("Existing tarballs in RAW_DIR:", existing_count)

    if existing_count >= MAX_TARBALLS:
        print(f"Đã có >= {MAX_TARBALLS} gói, không cần tải thêm.")
        return

    need_more = MAX_TARBALLS - existing_count
    print(f"Cần tải thêm {need_more} gói để đủ {MAX_TARBALLS}.")

    print("Listing top-level package directories...")
    pkg_dirs = list_top_level_dirs()
    print("Total package directories:", len(pkg_dirs))

    random.seed(42)
    random.shuffle(pkg_dirs)

    collected = []

    print("Collecting tar.gz entries (this may take a while)...")
    for pkg in tqdm(pkg_dirs):
        if len(collected) >= need_more:
            break
        tars = list_tarballs_for_package(pkg)
        for t in tars:
            if len(collected) >= need_more:
                break
            collected.append(t)

    print("Total tarballs collected this run:", len(collected))

    for item in tqdm(collected, desc="Downloading tarballs"):
        url = item["download_url"]
        name = item["name"]  
        dest = RAW_DIR / name
        if dest.exists():
            continue
        try:
            with session.get(url, stream=True) as r:
                r.raise_for_status()
                with open(dest, "wb") as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
        except Exception as e:
            print("Error downloading", url, ":", e)

    final_count = len(list(RAW_DIR.glob("*.tar.gz")))
    print("Done. Files in RAW_DIR:", final_count)


if __name__ == "__main__":
    main()
