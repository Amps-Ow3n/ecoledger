from datetime import datetime, timedelta
from .data_manager import read_logs

def calculate_average(days=7):
    logs = read_logs()
    if not logs:
        print("No logs yet!")
        return

    cutoff = datetime.now() - timedelta(days=days)
    recent = [e for e in logs if datetime.strptime(e["date"], "%Y-%m-%d") >= cutoff]

    if not recent:
        print(f"No entries for the last {days} days.")
        return

    avg = sum(e["total_carbon"] for e in recent) / len(recent)
    print(f"Average carbon ({days} days): {avg:.2f} kgCO2e")

def summary_report():
    logs = read_logs()
    if not logs:
        print("No logs found!")
        return

    total = sum(e["total_carbon"] for e in logs)
    print("\n=== EcoLedger Summary ===")
    print(f"Total entries: {len(logs)}")
    print(f"Total carbon recorded: {total:.2f} kgCO2e")
    calculate_average(7)
