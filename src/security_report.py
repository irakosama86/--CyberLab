from datetime import datetime
from pathlib import Path
import subprocess

BASE = Path(__file__).resolve().parent.parent
REPORT = BASE / "reports/security_report.txt"

def run_test(filename):
    result = subprocess.run(
        [
            "openssl", "dgst", "-sha256",
            "-verify", str(BASE / "keys/public.pem"),
            "-signature", str(BASE / "tests/license.sig"),
            str(BASE / "tests" / filename)
        ],
        capture_output=True,
        text=True
    )
    return result.returncode == 0

original = run_test("license.json")
tampered = run_test("license-tampered.json")

report = f"""
====================================
       CYBERLAB SECURITY REPORT
====================================

Date: {datetime.now().astimezone().isoformat(timespec="seconds")}

Original License:
{"VERIFIED" if original else "INVALID"}

Tampered License:
{"REJECTED" if not tampered else "ACCEPTED"}

Security Assessment:
{"PASSED" if original and not tampered else "FAILED"}

====================================
"""

REPORT.write_text(report)

print(report)
print("Report saved:", REPORT)
