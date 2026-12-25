import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

TEST_DIR = BASE_DIR / "tests"
PUBLIC_KEY = BASE_DIR / "keys" / "public.pem"

def verify(filename, signature):
    result = subprocess.run(
        [
            "openssl", "dgst", "-sha256",
            "-verify", str(PUBLIC_KEY),
            "-signature", str(signature),
            str(filename)
        ],
        capture_output=True,
        text=True
    )

    print(result.stdout or result.stderr)

print("=== CYBERLAB SIGNATURE CHECK ===")

verify(
    TEST_DIR / "license.json",
    TEST_DIR / "license.sig"
)

verify(
    TEST_DIR / "license-tampered.json",
    TEST_DIR / "license.sig"
)
