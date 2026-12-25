from pathlib import Path
import hashlib
BASE = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "keys/public.pem",
    "tests/license.json",
    "tests/license.sig",
    "src/security_suite.py",
    "src/event_logger.py",
]

def calculate_hash(filepath):
    sha256 = hashlib.sha256()

    with filepath.open("rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()

def run_audit():
    print("\n====================================")
    print("       CYBERLAB SECURITY AUDIT")
    print("====================================\n")

    passed = 0
    failed = 0

    for filename in REQUIRED_FILES:
        filepath = BASE / filename

        if not filepath.is_file():
            print(f"[MISSING] {filename}")
            failed += 1
            continue

        try:
            file_hash = calculate_hash(filepath)

        except OSError as error:
            print(f"[ERROR]   {filename}")
            print(f"          Unable to read file: {error}")
            failed += 1
            continue

        print(f"[OK]      {filename}")
        print(f"          SHA256: {file_hash}")

        passed += 1

    print("\n====================================")
    print("AUDIT SUMMARY")
    print("====================================")
    print("Files Checked :", len(REQUIRED_FILES))
    print("Passed        :", passed)
    print("Failed        :", failed)

    if failed == 0:
        print("FINAL STATUS  : PASSED")
    else:
        print("FINAL STATUS  : WARNING")


if __name__ == "__main__":
    run_audit()
