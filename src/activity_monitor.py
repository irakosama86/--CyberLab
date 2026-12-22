from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
LOG_FILE = BASE / "reports/security_events.log"


def show_activity():
    print("\n====================================")
    print("      CYBERLAB SECURITY ACTIVITY")
    print("====================================\n")

    if not LOG_FILE.exists():
        print("No security activity recorded.")
        return

    events = LOG_FILE.read_text(encoding="utf-8").splitlines()

    if not events:
        print("No security activity recorded.")
        return

    for event in events:
        print(event)

    print("\n====================================")
    print("Total Events:", len(events))
    print("====================================")


if __name__ == "__main__":
    show_activity()
