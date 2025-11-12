import typer
from .calculator import calculate_carbon
from .data_manager import save_to_log
from .reports import summary_report, calculate_average
from .export import export_csv
from .profile import setup_profile
from .streaks import get_streak
from .achievements import check_achievements

app = typer.Typer()

@app.command()
def add():
    setup_profile()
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

@app.command()
def summary():
    summary_report()

@app.command()
def average(days: int):
    calculate_average(days)

@app.command()
def export():
    export_csv()

@app.command()
def streak():
    get_streak()

@app.command()
def badges():
    check_achievements()

def main():
    app()

if __name__ == "__main__":
    main()
