
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent.parent
LOG_FILE = BASE / "reports/security_events.log"


def log_event(event, status="INFO"):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().astimezone().isoformat()

    entry = f"[{timestamp}] [{status}] {event}\n"

    try:
        with LOG_FILE.open("a", encoding="utf-8") as file:
            file.write(entry)

    except OSError as error:
        print(f"[ERROR] Unable to write security event log: {error}")
        return False

    return True


if __name__ == "__main__":
    if log_event("Security Event Logger initialized"):
        print("Security Event Logger: READY")
    else:
        print("Security Event Logger: FAILED")

    print("Log file:", LOG_FILE)
