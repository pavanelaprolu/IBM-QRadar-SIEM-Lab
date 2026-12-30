
import csv
from pathlib import Path
from collections import defaultdict
from datetime import datetime

LOG_FILE = Path("data/raw/offense-events.csv")
ALERT_FILE = Path("data/processed/correlation-alerts.csv")

FAILURE_THRESHOLD = 5

def run_correlation_engine():

    if not LOG_FILE.exists():
        print(f"Error: Dataset not found: {LOG_FILE}")
        return

    grouped_events = defaultdict(list)

    with LOG_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        required = {
            "timestamp", "event_id", "username",
            "source_ip", "destination_ip",
            "event_name", "severity", "action"
        }

        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            print("Error: Required CSV columns are missing.")
            return

        for row in reader:
            key = (row["source_ip"], row["username"])
            grouped_events[key].append(row)

    alerts = []

    for (source_ip, username), events in grouped_events.items():

        events.sort(
            key=lambda event: datetime.strptime(
                event["timestamp"], "%Y-%m-%d %H:%M:%S"
            )
        )

        failed_events = [
            event for event in events
            if event["action"].lower() == "failure"
        ]

        successful_events = [
            event for event in events
            if event["action"].lower() == "success"
        ]

        if len(failed_events) >= FAILURE_THRESHOLD:

            alert = {
                "source_ip": source_ip,
                "username": username,
                "failed_attempts": len(failed_events),
                "successful_login": "Yes" if successful_events else "No",
                "destination_ip": failed_events[0]["destination_ip"],
                "alert_type": "Potential Brute-Force Activity",
                "priority": "High"
            }

            alerts.append(alert)

    ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "source_ip",
        "username",
        "failed_attempts",
        "successful_login",
        "destination_ip",
        "alert_type",
        "priority"
    ]

    with ALERT_FILE.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(alerts)

    print("\n========== SIEM CORRELATION ENGINE ==========")
    print(f"Total Alert(s) Generated: {len(alerts)}")

    for alert in alerts:
        print("\n[SECURITY ALERT]")
        for key, value in alert.items():
            print(f"{key}: {value}")

    print(f"\nAlert Report Saved: {ALERT_FILE}")
    print("\n========== CORRELATION COMPLETED ==========")

if __name__ == "__main__":
    run_correlation_engine()