from .config_manager import load_config

def calculate_carbon(travel_km, mode, meals, food_type, energy_kwh):
    config = load_config()
    ef = config["emission_factors"]

    travel_emission = travel_km * ef["travel"].get(mode, 0)
    food_emission = meals * ef["food"].get(food_type, 0)
    energy_emission = energy_kwh * ef["energy"]

    total = travel_emission + food_emission + energy_emission
    return round(total, 2)
