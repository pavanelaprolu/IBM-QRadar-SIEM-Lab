
import csv
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "data" / "raw" / "offense-events.csv"

FAILURE_THRESHOLD = 5


def investigate_offenses():

    if not LOG_FILE.exists():
        print(f"Error: Dataset not found: {LOG_FILE}")
        return

    failed_attempts = defaultdict(list)
    successful_logins = []
    total_events = 0

    required_columns = {
        "timestamp", "event_id", "username",
        "source_ip", "destination_ip",
        "event_name", "severity", "action"
    }

    with LOG_FILE.open(
        "r", newline="", encoding="utf-8-sig"
    ) as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("Error: CSV file is empty.")
            return

        # Normalize CSV headers
        reader.fieldnames = [
            header.strip().lower()
            for header in reader.fieldnames
        ]

        print("CSV Headers:", reader.fieldnames)

        missing_columns = required_columns - set(reader.fieldnames)

        if missing_columns:
            print("Missing columns:", missing_columns)
            return

        for row in reader:

            # Normalize CSV values
            row = {
                key.strip().lower(): (value or "").strip()
                for key, value in row.items()
                if key is not None
            }

            total_events += 1

            key = (row["source_ip"], row["username"])

            if row["action"].lower() == "failure":
                failed_attempts[key].append(row)

            elif row["action"].lower() == "success":
                successful_logins.append(row)

    print("\n========== QRADAR OFFENSE INVESTIGATION ==========")

    print(f"\nTotal Events Analyzed: {total_events}")

    print("\n--- Suspicious Authentication Patterns ---")

    suspicious_cases = []

    for key, events in failed_attempts.items():

        if len(events) >= FAILURE_THRESHOLD:

            source_ip, username = key

            matching_success = [
                event for event in successful_logins
                if event["source_ip"] == source_ip
                and event["username"] == username
                and event["destination_ip"] == events[0]["destination_ip"]
                and event["timestamp"] > events[-1]["timestamp"]
            ]

            suspicious_cases.append(key)

            print(f"\nUsername: {username}")
            print(f"Source IP: {source_ip}")
            print(f"Failed Attempts: {len(events)}")
            print(
                "Successful Login After Failures: "
                f"{'Yes' if matching_success else 'No'}"
            )
            print(f"Destination IP: {events[0]['destination_ip']}")

    print("\n--- Investigation Summary ---")

    print(f"Suspicious Authentication Cases: {len(suspicious_cases)}")
    print(f"Successful Login Events: {len(successful_logins)}")

    if suspicious_cases:
        print("\nRecommendation:")
        print("Review account activity and verify successful logins.")
        print("Escalate according to incident response procedures.")
    else:
        print("\nNo authentication pattern exceeded the threshold.")

    print("\n========== INVESTIGATION COMPLETED ==========")


if __name__ == "__main__":
    investigate_offenses()
