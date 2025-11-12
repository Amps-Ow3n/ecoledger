import json, os

CONFIG_FILE = "data/config.json"

default_config = {
    "emission_factors": {
        "travel": {"car": 0.21, "bus": 0.1, "walk": 0.0},
        "food": {"meat": 5.0, "vegan": 2.0},
        "energy": 0.5
    }
}

def load_config():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(CONFIG_FILE):
        save_config(default_config)
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def save_config(config):
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)
