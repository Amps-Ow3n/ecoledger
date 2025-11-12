from datetime import datetime, timedelta
from .data_manager import read_logs

def get_streak():
    logs = read_logs()
    if not logs:
        return 0

    logs.sort(key=lambda x: x["date"], reverse=True)
    streak = 1
    last_date = datetime.strptime(logs[0]["date"], "%Y-%m-%d")

    for log in logs[1:]:
        current_date = datetime.strptime(log["date"], "%Y-%m-%d")
        if last_date - current_date == timedelta(days=1):
            streak += 1
            last_date = current_date
        else:
            break

    print(f"🔥 You’ve logged {streak} day(s) in a row!")
    return streak
