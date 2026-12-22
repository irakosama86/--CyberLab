from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent.parent
LOG_FILE = BASE / "reports/security_events.log"
REPORT_FILE = BASE / "reports/security_event_analysis.txt"


def analyze_events():
    print("\n====================================")
    print("       CYBERLAB SECURITY EVENT ANALYZER")
    print("====================================\n")

    if not LOG_FILE.exists():
        print("Security event log not found.")
        return

    events = LOG_FILE.read_text(
        encoding="utf-8"
    ).splitlines()

    success = []
    failed = []
    info = []

    for event in events:
        if "[SUCCESS]" in event:
            success.append(event)
        elif "[FAILED]" in event:
            failed.append(event)
        elif "[INFO]" in event:
            info.append(event)

    total = len(events)

    print("Total Events :", total)
    print("SUCCESS      :", len(success))
    print("FAILED       :", len(failed))
    print("INFO         :", len(info))

    print("\n=== FAILED EVENT ANALYSIS ===")

    if failed:
        for event in failed:
            print(event)
        status = "WARNING"
    else:
        print("No failed security events detected.")
        status = "NORMAL"

    report = [
        "CYBERLAB SECURITY EVENT ANALYSIS",
        f"Generated: {datetime.now().astimezone().isoformat()}",
        f"Total Events: {total}",
        f"SUCCESS: {len(success)}",
        f"FAILED: {len(failed)}",
        f"INFO: {len(info)}",
        f"Security Status: {status}",
        "",
        "FAILED EVENTS:",
        *failed
    ]

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text(
        "\n".join(report) + "\n",
        encoding="utf-8"
    )

    print("\nSecurity Status:", status)
    print("Analysis Report:", REPORT_FILE)
    print("\n====================================")


if __name__ == "__main__":
    analyze_events()
