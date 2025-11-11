from argparse import ArgumentParser
from calculator import calculate_carbon
from data_manager import save_to_log
from reports import summary_report, calculate_average
from export import export_csv
from profile import setup_profile
from streaks import get_streak
from achievements import check_achievements

def main():
    setup_profile()

    parser = ArgumentParser(description="EcoLedger CLI")
    parser.add_argument("--add", action="store_true", help="Add a new log entry")
    parser.add_argument("--summary", action="store_true", help="View summary report")
    parser.add_argument("--average", choices=["7", "30"], help="View 7 or 30-day average")
    parser.add_argument("--export", action="store_true", help="Export data to CSV")
    parser.add_argument("--streak", action="store_true", help="Check daily streak")
    parser.add_argument("--badges", action="store_true", help="View unlocked achievements")

    args = parser.parse_args()

    if args.add:
        travel_km = float(input("Travel (km): "))
        mode = input("Mode (car/bus/walk): ")
        meals = int(input("Meals today: "))
        food_type = input("Food type (meat/vegan): ")
        energy_kwh = float(input("Energy (kWh): "))

        total = calculate_carbon(travel_km, mode, meals, food_type, energy_kwh)
        entry = {
            "travel_km": travel_km,
            "mode": mode,
            "meals": meals,
            "food_type": food_type,
            "energy_kwh": energy_kwh,
            "total_carbon": total
        }
        save_to_log(entry)
        print(f"✅ Logged {total:.2f} kgCO2e")

    elif args.summary:
        summary_report()
    elif args.average:
        calculate_average(int(args.average))
    elif args.export:
        export_csv()
    elif args.streak:
        get_streak()
    elif args.badges:
        check_achievements()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
