import csv
from pathlib import Path

BASE_DIR = Path(r"D:\chainguard_pypi")
MAL_DIR = BASE_DIR / "dataset_malicious_py"
BEN_DIR = BASE_DIR / "dataset_benign_py"
OUT_CSV = BASE_DIR / "dataset_labels.csv"

def main():
    rows = []

    # Malicious = 1
    for p in MAL_DIR.glob("*.py"):
        rows.append({
            "path": f"dataset_malicious_py/{p.name}",
            "label": "malicious",
            "label_int": 1,
        })

    # Benign = 0
    for p in BEN_DIR.glob("*.py"):
        rows.append({
            "path": f"dataset_benign_py/{p.name}",
            "label": "benign",
            "label_int": 0,
        })

    print("Total samples:", len(rows))

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["path", "label", "label_int"])
        writer.writeheader()
        writer.writerows(rows)

    print("Saved CSV to:", OUT_CSV)

if __name__ == "__main__":
    main()
