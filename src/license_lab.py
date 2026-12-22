import json
import subprocess
from pathlib import Path
from datetime import date

BASE_DIR = Path(__file__).resolve().parent.parent

PUBLIC_KEY = BASE_DIR / "keys/public.pem"
LICENSE_FILE = BASE_DIR / "tests/license.json"
SIGNATURE_FILE = BASE_DIR / "tests/license.sig"

def verify_signature():

    result = subprocess.run(
        [
            "openssl", "dgst", "-sha256",
            "-verify", str(PUBLIC_KEY),
            "-signature", str(SIGNATURE_FILE),
            str(LICENSE_FILE)
        ],
        capture_output=True,
        text=True
    )

    return result.returncode == 0

def check_license():

    print("\n=== CYBERLAB LICENSE VERIFICATION ===")

    try:
        with open(LICENSE_FILE, "r") as file:
            data = json.load(file)

        print("Owner:", data["owner"])
        print("Product:", data["product"])

        if not verify_signature():
            print("Signature: INVALID")
            print("Final Status: REJECTED")
            return

        print("Signature: VERIFIED")

        expiry = date.fromisoformat(data["expiry"])

        if expiry < date.today():
            print("Expiry: EXPIRED")
            print("Final Status: REJECTED")
        else:
            print("Expiry: VALID")
            print("Final Status: ACCEPTED")

    except Exception as error:
        print("Verification Error:", error)
        print("Final Status: REJECTED")

if __name__ == "__main__":
    check_license()
