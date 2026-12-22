import json
import subprocess
import tempfile
from pathlib import Path
from datetime import date
from event_logger import log_event

BASE = Path(__file__).resolve().parent.parent

PRIVATE_KEY = BASE / "keys/private.pem"
PUBLIC_KEY = BASE / "keys/public.pem"


def run_openssl(args):
    return subprocess.run(
        args,
        capture_output=True,
        text=True
    )


with tempfile.TemporaryDirectory() as temp:
    temp = Path(temp)

    license_file = temp / "expired.json"
    signature_file = temp / "expired.sig"

    data = {
        "owner": "CyberLab Security Student",
        "product": "CyberLab Demo",
        "expiry": "2020-01-01"
    }

    license_file.write_text(
        json.dumps(data, indent=4)
    )

    signed = run_openssl([
        "openssl", "dgst", "-sha256",
        "-sign", str(PRIVATE_KEY),
        "-out", str(signature_file),
        str(license_file)
    ])

    if signed.returncode != 0:
        raise RuntimeError("Signing failed")

    verified = run_openssl([
        "openssl", "dgst", "-sha256",
        "-verify", str(PUBLIC_KEY),
        "-signature", str(signature_file),
        str(license_file)
    ])

    signature_valid = verified.returncode == 0
    expiry_valid = date.fromisoformat(data["expiry"]) >= date.today()

    print("\n=== EXPIRY SECURITY TEST ===")
    print("Signature:", "VERIFIED" if signature_valid else "INVALID")
    print("Expiry:", "VALID" if expiry_valid else "EXPIRED")

    accepted = signature_valid and expiry_valid

    print("Final Status:", "ACCEPTED" if accepted else "REJECTED")
    print("Security Test:", "PASSED" if not accepted else "FAILED")

log_event(
    "Expiry Security Test",
    "SUCCESS" if not accepted else "FAILED"
)
