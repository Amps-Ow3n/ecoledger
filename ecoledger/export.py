import csv
from .data_manager import read_logs

def export_csv(filename="data/export.csv"):
    logs = read_logs()
    if not logs:
        print("No logs to export.")
        return

    keys = logs[0].keys()
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(logs)

    print(f"✅ Data exported to {filename}")
