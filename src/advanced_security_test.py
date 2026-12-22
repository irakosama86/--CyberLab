import json
import subprocess
import tempfile
from pathlib import Path
from datetime import date
from event_logger import log_event

BASE = Path(__file__).resolve().parent.parent

PUBLIC_KEY = BASE / "keys/public.pem"
SIGNATURE = BASE / "tests/license.sig"
LICENSE = BASE / "tests/license.json"


def verify_signature(filename):
    result = subprocess.run(
        [
            "openssl", "dgst", "-sha256",
            "-verify", str(PUBLIC_KEY),
            "-signature", str(SIGNATURE),
            str(filename)
        ],
        capture_output=True,
        text=True
    )

    return result.returncode == 0


def check_expiry(data):
    expiry = date.fromisoformat(data["expiry"])
    return expiry >= date.today()


print("\n=== CYBERLAB ADVANCED SECURITY TEST ===")

with open(LICENSE) as file:
    original = json.load(file)

# TEST 1: Original license
result = verify_signature(LICENSE)
print("\nTEST 1 - Original License:",
      "PASSED" if result else "FAILED")

log_event(
    "Advanced Test - Original License",
    "SUCCESS" if result else "FAILED"
)

# TEST 2: Modified owner
modified = original.copy()
modified["owner"] = "Unauthorized User"

with tempfile.TemporaryDirectory() as temp:
    modified_file = Path(temp) / "modified.json"

    modified_file.write_text(
        json.dumps(modified, indent=4)
    )

    result = verify_signature(modified_file)

    print("TEST 2 - Modified Owner:",
          "PASSED" if not result else "FAILED")

log_event(
    "Advanced Test - Modified Owner",
    "SUCCESS" if not result else "FAILED"
)

# TEST 3: Expired license
expired = original.copy()
expired["expiry"] = "2020-01-01"

result = not check_expiry(expired)

print("TEST 3 - Expired License:",
      "PASSED" if result else "FAILED")

log_event(
    "Advanced Test - Expired License",
    "SUCCESS" if result else "FAILED"
)

print("\n=== SECURITY TEST COMPLETED ===")
