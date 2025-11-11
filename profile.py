import json, os

PROFILE_FILE = "data/profile.json"

def setup_profile():
    os.makedirs("data", exist_ok=True)
    if os.path.exists(PROFILE_FILE):
        with open(PROFILE_FILE, "r") as f:
            profile = json.load(f)
    else:
        name = input("Enter your name: ")
        location = input("Enter your location: ")
        profile = {"name": name, "location": location}
        with open(PROFILE_FILE, "w") as f:
            json.dump(profile, f, indent=4)
    print(f"👋 Welcome back, {profile['name']} from {profile['location']}!")
    return profile
