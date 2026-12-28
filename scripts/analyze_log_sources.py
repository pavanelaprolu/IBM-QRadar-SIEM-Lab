
import csv
from collections import Counter
from pathlib import Path

LOG_FILE = Path("data/raw/security-events.csv")

def analyze_logs():
    if not LOG_FILE.exists():
        print(f"Error: Log file not found: {LOG_FILE}")
        return

    total_events = 0
    source_counts = Counter()
    severity_counts = Counter()
    failed_events = []
    critical_events = []

    with LOG_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "timestamp", "log_source", "device_type",
            "event_name", "username", "source_ip",
            "destination_ip", "severity", "action"
        }

        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            print("Error: CSV file is missing required columns.")
            return

        for row in reader:
            total_events += 1

            source_counts[row["log_source"]] += 1
            severity_counts[row["severity"]] += 1

            if row["action"].lower() == "failure":
                failed_events.append(row)

            if row["severity"].lower() == "critical":
                critical_events.append(row)

    print("\n========== IBM QRADAR LOG SOURCE ANALYSIS ==========")

    print(f"\nTotal Security Events: {total_events}")

    print("\n--- Events by Log Source ---")
    for source, count in source_counts.most_common():
        print(f"{source}: {count}")

    print("\n--- Events by Severity ---")
    for severity, count in severity_counts.most_common():
        print(f"{severity}: {count}")

    print(f"\nFailed Authentication Events: {len(failed_events)}")

    print("\n--- Failed Authentication Details ---")
    for event in failed_events:
        print(
            f"{event['timestamp']} | "
            f"{event['username']} | "
            f"{event['source_ip']} | "
            f"{event['log_source']}"
        )

    print(f"\nCritical Security Events: {len(critical_events)}")

    print("\n--- Critical Event Details ---")
    for event in critical_events:
        print(
            f"{event['event_name']} | "
            f"{event['source_ip']} -> "
            f"{event['destination_ip']}"
        )

    print("\n========== ANALYSIS COMPLETED ==========")

if __name__ == "__main__":
    analyze_logs()