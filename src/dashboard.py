import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SRC = BASE / "src"
REPORT = BASE / "reports/security_suite_report.txt"
HISTORY = BASE / "reports/history"

def run_program(filename):
    path = SRC / filename

    print(f"\n[*] Running {filename}\n")

    subprocess.run([sys.executable, str(path)])


def show_report():
    print("\n=== SECURITY REPORT ===\n")

    if REPORT.exists():
        print(REPORT.read_text())
    else:
        print("Report not found.")


def show_history():
    print("\n=== TEST HISTORY ===\n")

    if not HISTORY.exists():
        print("History folder not found.")
        return

    files = sorted(
        HISTORY.glob("security_suite_*.txt"),
        reverse=True
    )

    if not files:
        print("No test history available.")
        return

    for index, file in enumerate(files, start=1):
        print(f"[{index}] {file.name}")

    print("\n[0] Back")

    choice = input("\nSelect report number: ").strip()

    if choice == "0":
        return

    if not choice.isdigit():
        print("Invalid selection.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(files):
        print("Report number not found.")
        return

    selected_file = files[index]

    print("\n=== HISTORY REPORT ===\n")
    print(selected_file.read_text())

def show_unified_history():
    print("\n=== UNIFIED SECURITY REPORT HISTORY ===\n")

    if not HISTORY.exists():
        print("History folder not found.")
        return

    files = sorted(
        HISTORY.glob("unified_security_report_*.txt"),
        reverse=True
    )

    if not files:
        print("No unified report history available.")
        return

    for index, file in enumerate(files, start=1):
        print(f"[{index}] {file.name}")

    print("\n[0] Back")

    choice = input("\nSelect report number: ").strip()

    if choice == "0":
        return

    if not choice.isdigit():
        print("Invalid selection.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(files):
        print("Report number not found.")
        return

    selected_file = files[index]

    print("\n=== UNIFIED HISTORY REPORT ===\n")
    print(selected_file.read_text(encoding="utf-8"))

def show_statistics():
    print("\n=== CYBERLAB SECURITY STATISTICS ===\n")

    if not HISTORY.exists():
        print("History folder not found.")
        return

    files = sorted(
        HISTORY.glob("security_suite_*.txt"),
        reverse=True
    )

    if not files:
        print("No test history available.")
        return

    total_reports = len(files)
    total_passed = 0
    total_failed = 0

    for file in files:
        content = file.read_text()

        for line in content.splitlines():
            if line.startswith("PASSED:"):
                total_passed += int(line.split(":")[1].strip())

            elif line.startswith("FAILED:"):
                total_failed += int(line.split(":")[1].strip())

    total_tests = total_passed + total_failed

    success_rate = (
        (total_passed / total_tests) * 100
        if total_tests > 0 else 0
    )

    print(f"Total Reports : {total_reports}")
    print(f"Total Tests   : {total_tests}")
    print(f"Passed        : {total_passed}")
    print(f"Failed        : {total_failed}")
    print(f"Success Rate  : {success_rate:.2f}%")

    print("\n====================================")

    if total_failed == 0 and total_tests > 0:
        print("OVERALL STATUS: PASSED")
    else:
        print("OVERALL STATUS: CHECK REQUIRED")

def show_activity():
    print("\n[*] Running Security Activity Monitor\n")

    run_program("activity_monitor.py")

def show_security_audit():
    print("\n[*] Running CyberLab Security Audit\n")

    run_program("security_audit.py")

def syntax_check():
    print("\n[*] Checking Python syntax...\n")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "compileall",
            "-q",
            str(SRC)
        ]
    )

    print(
        "SYNTAX CHECK: PASSED"
        if result.returncode == 0
        else "SYNTAX CHECK: FAILED"
    )


def show_activity_statistics():
    print("\n=== SECURITY ACTIVITY STATISTICS ===\n")

    LOG_FILE = BASE / "reports/security_events.log"

    if not LOG_FILE.exists():
        print("Security event log not found.")
        return

    total = 0
    success = 0
    failed = 0
    info = 0

    with LOG_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            total += 1

            if "[SUCCESS]" in line:
                success += 1
            elif "[FAILED]" in line:
                failed += 1
            elif "[INFO]" in line:
                info += 1

    success_rate = success / total * 100 if total else 0

    print(f"Total Activity : {total}")
    print(f"SUCCESS        : {success}")
    print(f"FAILED         : {failed}")
    print(f"INFO           : {info}")
    print(f"Success Rate   : {success_rate:.2f}%")


def show_unified_statistics():
    print("\n=== UNIFIED SECURITY STATISTICS ===\n")

    if not HISTORY.exists():
        print("History folder not found.")
        return

    files = sorted(
        HISTORY.glob("unified_security_report_*.txt"),
        reverse=True
    )

    if not files:
        print("No unified reports available.")
        return

    total_reports = len(files)
    passed = 0
    failed = 0

    for file in files:
        content = file.read_text(encoding="utf-8")

        if "FINAL SECURITY ASSESSMENT: PASSED" in content:
            passed += 1
        elif "FINAL SECURITY ASSESSMENT: FAILED" in content:
            failed += 1

    success_rate = passed / total_reports * 100

    print(f"Total Reports : {total_reports}")
    print(f"Passed        : {passed}")
    print(f"Failed        : {failed}")
    print(f"Success Rate  : {success_rate:.2f}%")


def menu():
    while True:
        print("""
====================================
       CYBERLAB SECURITY DASHBOARD
====================================

[1] Security Test Suite
[2] Advanced Security Test
[3] Expiry Security Test
[4] View Security Report
[5] Python Syntax Check
[6] View Test History
[7] Security Statistics
[8] Security Activity Monitor
[9] Security Audit
[10] Unified Security Report
[11] Unified Report History
[12] Unified Security Statistics
[13] Security Activity Statistics
[14] Security Event Analyzer
[15] Security Alert System
[0] Exit

====================================
""")

        choice = input("Select option: ").strip()

        if choice == "1":
            run_program("save_suite_report.py")

        elif choice == "2":
            run_program("advanced_security_test.py")

        elif choice == "3":
            run_program("expiry_security_test.py")

        elif choice == "4":
            show_report()

        elif choice == "5":
            syntax_check()
        elif choice == "6":
            show_history()
        elif choice == "7":
            show_statistics()
        elif choice == "8":
            show_activity()
        elif choice == "9":
            show_security_audit()
        elif choice == "10":
            run_program("unified_security_report.py")
        elif choice == "11":
            show_unified_history()
        elif choice == "12":
            show_unified_statistics()
        elif choice == "13":
            show_activity_statistics()
        elif choice == "14":
            run_program("security_event_analyzer.py")
        elif choice == "15":
            run_program("security_alert_system.py")
        elif choice == "0":
            print("\nCyberLab Dashboard closed.")
            break

        else:
            print("\nInvalid option.")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":
    menu()
