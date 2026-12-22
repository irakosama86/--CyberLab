from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent.parent
LOG_FILE = BASE / "reports/security_events.log"
ALERT_FILE = BASE / "reports/security_alerts.log"


def run_alert_system():
    print("\n====================================")
    print("       CYBERLAB SECURITY ALERT")
    print("====================================\n")

    if not LOG_FILE.exists():
        print("[ERROR] Security event log not found.")
        return

    events = LOG_FILE.read_text(
        encoding="utf-8"
    ).splitlines()

    failed_events = [
        event for event in events
        if "[FAILED]" in event
    ]

    existing_alerts = set()

    if ALERT_FILE.exists():
        for line in ALERT_FILE.read_text(
            encoding="utf-8"
        ).splitlines():
            if "] [ALERT] " in line:
                event = line.split("] [ALERT] ", 1)[1]
                existing_alerts.add(event)

    new_alerts = []

    for event in failed_events:
        if event not in existing_alerts:
            new_alerts.append(event)

    if new_alerts:
        ALERT_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with ALERT_FILE.open(
            "a",
            encoding="utf-8"
        ) as file:
            for alert in new_alerts:
                timestamp = datetime.now().astimezone().isoformat()
                file.write(f"[{timestamp}] {alert}\n")

        print("[WARNING] Failed security events detected!")

        for alert in new_alerts:
            print(alert)

    elif failed_events:
        print("[INFO] No new alerts. Previous alerts already recorded.")

    else:
        print("[NORMAL] No failed security events detected.")

    print("\nTotal Failed Events :", len(failed_events))
    print("New Alerts           :", len(new_alerts))
    print("Alert History        :", ALERT_FILE)
    print("\n====================================")


if __name__ == "__main__":
    run_alert_system()
