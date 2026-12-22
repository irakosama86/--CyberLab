
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent.parent
LOG_FILE = BASE / "reports/security_events.log"


def log_event(event, status="INFO"):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().astimezone().isoformat()

    entry = f"[{timestamp}] [{status}] {event}\n"

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(entry)


if __name__ == "__main__":
    log_event("Security Event Logger initialized")
    print("Security Event Logger: READY")
    print("Log file:", LOG_FILE)
