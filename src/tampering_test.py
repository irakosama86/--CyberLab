import subprocess
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

result = subprocess.run(
    [
        "openssl", "dgst", "-sha256",
        "-verify", str(BASE / "keys/public.pem"),
        "-signature", str(BASE / "tests/license.sig"),
        str(BASE / "tests/license-tampered.json")
    ],
    capture_output=True,
    text=True
)

print("=== CYBERLAB TAMPERING TEST ===")

if result.returncode == 0:
    print("SECURITY RESULT: FAILED")
    print("Tampered license was accepted.")
else:
    print("SECURITY RESULT: PASSED")
    print("Tampered license was rejected.")
