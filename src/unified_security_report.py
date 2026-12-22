from pathlib import Path
from datetime import datetime
import subprocess
import sys
import re

BASE = Path(__file__).resolve().parent.parent

REPORT = BASE / "reports/unified_security_report.txt"
HISTORY = BASE / "reports/history"

LOG_FILE = BASE / "reports/security_events.log"


def get_timestamp():
    return datetime.now().astimezone().isoformat(
        timespec="seconds"
    )


def get_event_summary():
    summary = {
        "total": 0,
        "success": 0,
        "failed": 0,
        "info": 0
    }

    if not LOG_FILE.is_file():
        return summary

    events = LOG_FILE.read_text(
        encoding="utf-8"
    ).splitlines()

    summary["total"] = len(events)

    for event in events:
        if "[SUCCESS]" in event:
            summary["success"] += 1

        elif "[FAILED]" in event:
            summary["failed"] += 1

        elif "[INFO]" in event:
            summary["info"] += 1

    return summary


def run_integrity_check():
    script = BASE / "src/hash_integrity_check.py"

    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True
    )

    output = result.stdout + result.stderr

    passed = (
        "FINAL STATUS  : INTEGRITY VERIFIED" in output
    )

    return {
        "passed": passed,
        "output": output,
        "returncode": result.returncode
    }
def run_security_suite():
    script = BASE / "src/security_suite.py"

    result = subprocess.run(
        [sys.executable, str(script)],
        capture_output=True,
        text=True
    )

    output = result.stdout + result.stderr

    passed = 0
    failed = 0

    match_passed = re.search(
        r"PASSED:\s*(\d+)",
        output
    )

    match_failed = re.search(
        r"FAILED:\s*(\d+)",
        output
    )

    if match_passed:
        passed = int(match_passed.group(1))

    if match_failed:
        failed = int(match_failed.group(1))

    return {
        "passed": passed,
        "failed": failed,
        "total": passed + failed,
        "success": result.returncode == 0,
        "output": output
    }

def generate_unified_report():
    suite = run_security_suite()
    integrity = run_integrity_check()
    events = get_event_summary()

    final_status = (
        "PASSED"
        if suite["success"] and integrity["passed"]
        else "FAILED"
    )

    report = f"""
========================================
       CYBERLAB UNIFIED SECURITY REPORT
========================================

Generated : {get_timestamp()}

[1] SECURITY TEST SUITE
-----------------------
Total  : {suite["total"]}
Passed : {suite["passed"]}
Failed : {suite["failed"]}
Status : {"PASSED" if suite["success"] else "FAILED"}

[2] HASH INTEGRITY CHECK
------------------------
Status : {"PASSED" if integrity["passed"] else "FAILED"}

{integrity["output"]}

[3] SECURITY EVENT SUMMARY
--------------------------
Total   : {events["total"]}
Success : {events["success"]}
Failed  : {events["failed"]}
Info    : {events["info"]}

========================================
FINAL SECURITY ASSESSMENT: {final_status}
========================================
"""

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(report, encoding="utf-8")

    save_report_history(report)

    return report
def save_report_history(report):
    HISTORY.mkdir(parents=True, exist_ok=True)

    filename = (
        "unified_security_report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".txt"
    )

    history_file = HISTORY / filename

    history_file.write_text(
        report,
        encoding="utf-8"
    )

    return history_file
if __name__ == "__main__":
    print(generate_unified_report())
