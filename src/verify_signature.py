import subprocess

BASE = "../tests/"
PUBLIC_KEY = "../keys/public.pem"

def verify(filename, signature):
    result = subprocess.run(
        [
            "openssl", "dgst", "-sha256",
            "-verify", PUBLIC_KEY,
            "-signature", signature,
            filename
        ],
        capture_output=True,
        text=True
    )

    print(result.stdout or result.stderr)

print("=== CYBERLAB SIGNATURE CHECK ===")

verify(
    BASE + "license.json",
    BASE + "license.sig"
)

verify(
    BASE + "license-tampered.json",
    BASE + "license.sig"
)
