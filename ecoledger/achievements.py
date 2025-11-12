from .data_manager import read_logs

def check_achievements():
    logs = read_logs()
    if not logs:
        return []

    badges = []
    if len(logs) >= 7:
        badges.append("🌟 First Week Logged!")
    if any(e["energy_kwh"] < 5 for e in logs):
        badges.append("💧 Low Energy Day!")

    if badges:
        print("🏅 Achievements Unlocked:")
        for b in badges:
            print(f" - {b}")
    else:
        print("No badges yet — keep going!")
