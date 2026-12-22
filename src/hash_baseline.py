import json
from pathlib import Path
from security_audit import BASE, REQUIRED_FILES, calculate_hash

BASELINE_FILE = BASE / "reports/hash_baseline.json"


def create_baseline():
    baseline = {}

    for filename in REQUIRED_FILES:
        filepath = BASE / filename

        if filepath.is_file():
            baseline[filename] = calculate_hash(filepath)

    BASELINE_FILE.write_text(
        json.dumps(baseline, indent=4),
        encoding="utf-8"
    )

    print("\nSHA-256 BASELINE CREATED")
    print("Files recorded:", len(baseline))
    print("Saved to:", BASELINE_FILE)


if __name__ == "__main__":
    create_baseline()
