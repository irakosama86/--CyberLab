import json
import subprocess

from security_audit import BASE, REQUIRED_FILES, calculate_hash

BASELINE_FILE = BASE / "reports/hash_baseline.json"
SIGNATURE_FILE = BASE / "reports/hash_baseline.sig"
PUBLIC_KEY_FILE = BASE / "keys/public.pem"


def verify_baseline_signature():
    if not BASELINE_FILE.is_file():
        print("[ERROR] Baseline file not found.")
        return False

    if not SIGNATURE_FILE.is_file():
        print("[ERROR] Baseline signature not found.")
        return False

    if not PUBLIC_KEY_FILE.is_file():
        print("[ERROR] Public key not found.")
        return False

    try:
        result = subprocess.run(
            [
                "openssl", "dgst", "-sha256",
                "-verify", str(PUBLIC_KEY_FILE),
                "-signature", str(SIGNATURE_FILE),
                str(BASELINE_FILE)
            ],
            capture_output=True,
            text=True,
            timeout=10
        )

    except FileNotFoundError:
        print("[ERROR] OpenSSL executable not found.")
        return False

    except subprocess.TimeoutExpired:
        print("[ERROR] OpenSSL verification timed out.")
        return False

    except OSError as error:
        print(f"[ERROR] Unable to execute OpenSSL: {error}")
        return False

    if result.returncode == 0:
        print("[SIGNATURE OK] Baseline signature verified.")
        return True

    print("[SIGNATURE INVALID] Baseline verification failed.")
    return False


def check_integrity():
    print("\n====================================")
    print("     CYBERLAB HASH INTEGRITY CHECK")
    print("====================================\n")

    if not BASELINE_FILE.is_file():
        print("[ERROR] Baseline file not found.")
        return

    if not verify_baseline_signature():
        print("[ABORT] Integrity check cancelled.")
        return

    try:
        baseline = json.loads(
            BASELINE_FILE.read_text(encoding="utf-8")
        )

    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        print(f"[ERROR] Unable to read baseline JSON: {error}")
        print("[ABORT] Integrity check cancelled.")
        return

    if not isinstance(baseline, dict):
        print("[ERROR] Invalid baseline format. Expected a JSON object.")
        print("[ABORT] Integrity check cancelled.")
        return

    passed = 0
    failed = 0

    for filename in REQUIRED_FILES:
        filepath = BASE / filename

        if not filepath.is_file():
            print(f"[MISSING] {filename}")
            failed += 1
            continue

        try:
            current_hash = calculate_hash(filepath)

        except OSError as error:
            print(f"[ERROR] Unable to read {filename}: {error}")
            failed += 1
            continue

        original_hash = baseline.get(filename)

        if original_hash is None:
            print(f"[NO BASELINE] {filename}")
            failed += 1

        elif not isinstance(original_hash, str):
            print(f"[INVALID BASELINE] {filename}")
            failed += 1

        elif current_hash == original_hash:
            print(f"[INTEGRITY OK] {filename}")
            passed += 1

        else:
            print(f"[MODIFIED] {filename}")
            failed += 1

    print("\n====================================")
    print("INTEGRITY SUMMARY")
    print("====================================")
    print("Files Checked :", len(REQUIRED_FILES))
    print("Passed        :", passed)
    print("Failed        :", failed)

    if failed == 0:
        print("FINAL STATUS  : INTEGRITY VERIFIED")
    else:
        print("FINAL STATUS  : WARNING - CHANGES DETECTED")


if __name__ == "__main__":
    check_integrity()
