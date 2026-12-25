import json
import subprocess
import tempfile
from pathlib import Path
from datetime import date
from event_logger import log_event

BASE = Path(__file__).resolve().parent.parent

PUBLIC_KEY = BASE / "keys/public.pem"
LICENSE = BASE / "tests/license.json"
SIGNATURE = BASE / "tests/license.sig"

results = []


def verify_signature(
    license_file,
    signature_file,
    public_key=PUBLIC_KEY
):
    result = subprocess.run(
        [
            "openssl", "dgst", "-sha256",
            "-verify", str(public_key),
            "-signature", str(signature_file),
            str(license_file)
        ],
        capture_output=True,
        text=True
    )
    return result.returncode == 0


def check_expiry(data):
    expiry = date.fromisoformat(data["expiry"])
    return expiry >= date.today()


def record(name, passed):
    status = "PASSED" if passed else "FAILED"
    results.append((name, passed))
    print(f"{name}: {status}")

    log_event(
        f"{name} security test",
        "SUCCESS" if passed else "FAILED"
    )

print("\n=== CYBERLAB SECURITY TEST SUITE ===\n")

# TEST 1: Original license
original_valid = verify_signature(LICENSE, SIGNATURE)
record("Original License", original_valid)

# TEST 2: Modified owner
with open(LICENSE) as file:
    original = json.load(file)

modified = original.copy()
modified["owner"] = "Unauthorized User"

with tempfile.TemporaryDirectory() as temp:
    temp = Path(temp)
    modified_file = temp / "modified.json"

    modified_file.write_text(json.dumps(modified, indent=4))

    modified_valid = verify_signature(modified_file, SIGNATURE)
    record("Tampering Detection", not modified_valid)


# TEST 3: Expired license with valid signature
with tempfile.TemporaryDirectory() as temp:
    temp = Path(temp)

    expired_file = temp / "expired.json"
    expired_signature = temp / "expired.sig"
    test_private_key = temp / "test_private.pem"
    test_public_key = temp / "test_public.pem"

    expired = original.copy()
    expired["expiry"] = "2020-01-01"

    expired_file.write_text(json.dumps(expired, indent=4))

    # Generate temporary test private key
    keygen = subprocess.run(
        [
            "openssl", "genpkey",
            "-algorithm", "RSA",
            "-pkeyopt", "rsa_keygen_bits:2048",
            "-out", str(test_private_key)
        ],
        capture_output=True,
        text=True
    )

    if keygen.returncode != 0:
        raise RuntimeError(
            f"Test key generation failed: {keygen.stderr}"
        )

    # Export temporary test public key
    pubgen = subprocess.run(
        [
            "openssl", "pkey",
            "-in", str(test_private_key),
            "-pubout",
            "-out", str(test_public_key)
        ],
        capture_output=True,
        text=True
    )

    if pubgen.returncode != 0:
        raise RuntimeError(
            f"Test public key generation failed: {pubgen.stderr}"
        )

    # Sign expired license using temporary test key
    signed = subprocess.run(
        [
            "openssl", "dgst", "-sha256",
            "-sign", str(test_private_key),
            "-out", str(expired_signature),
            str(expired_file)
        ],
        capture_output=True,
        text=True
    )

    if signed.returncode != 0:
        raise RuntimeError(
            f"Expired license signing failed: {signed.stderr}"
        )

    # Verify using matching test public key
    signature_valid = verify_signature(
        expired_file,
        expired_signature,
        test_public_key
    )

    expiry_valid = check_expiry(expired)

    record(
        "Expired License Rejection",
        signature_valid and not expiry_valid
    )




# FINAL RESULT
passed = sum(result for _, result in results)
total = len(results)

print("\n================================")
print(f"TOTAL TESTS: {total}")
print(f"PASSED: {passed}")
print(f"FAILED: {total - passed}")

print(
    "FINAL ASSESSMENT:",
    "PASSED" if passed == total else "FAILED"
)
print("================================")
