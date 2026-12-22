
import subprocess
import sys
from pathlib import Path
from event_logger import log_event
from datetime import datetime

BASE = Path(__file__).resolve().parent.parent
SUITE = BASE / "src/security_suite.py"
REPORT = BASE / "reports/security_suite_report.txt"
HISTORY = BASE / "reports/history"

HISTORY.mkdir(parents=True, exist_ok=True)

result = subprocess.run(
    [sys.executable, str(SUITE)],
    capture_output=True,
    text=True
)

log_event(
    "Security Test Suite executed",
    "SUCCESS" if result.returncode == 0 else "FAILED"
)

now = datetime.now().astimezone()

report = f"""
CYBERLAB SECURITY SUITE REPORT
================================

Date: {now.isoformat()}

Exit Code: {result.returncode}

TEST RESULTS:
{result.stdout}

ERROR OUTPUT:
{result.stderr}

================================
"""

# Simpan laporan utama (tetap seperti sebelumnya)
REPORT.write_text(report)

# Simpan salinan laporan ke riwayat
history_file = HISTORY / f"security_suite_{now.strftime('%Y%m%d_%H%M%S')}.txt"
history_file.write_text(report)

print(report)
print("Report saved:", REPORT)
print("History saved:", history_file)

if result.returncode != 0:
    sys.exit(1)
