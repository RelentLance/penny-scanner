"""Home region for the Penny Scanner. Change this file to move the app to another area.

update_list.py writes this into penny-list.json ("home_area"), and app.js reads it from there,
so this is the only place the location lives.
"""

REGION = {
    "label": "McDonough / South Metro Atlanta",
    "short": "McDonough",
    "state": "GA",
    "state_name": "Georgia",
    "zip": "30253",
    # Store locations within roughly 45 minutes of McDonough, written "City, ST" (the format the Lowe's
    # penny list uses; matching is "starts with", case-insensitive). The Lowe's list names the Stockbridge
    # store "GA-Stockbridge, GA", so both spellings are here. Towns without a store are harmless.
    "near_cities": [
        "McDonough, GA", "Mcdonough, GA", "Stockbridge, GA", "GA-Stockbridge, GA", "Locust Grove, GA",
        "Hampton, GA", "Griffin, GA", "Jonesboro, GA", "Morrow, GA", "Lovejoy, GA", "Forest Park, GA",
        "Fayetteville, GA", "Peachtree City, GA", "Tyrone, GA", "Newnan, GA", "Union City, GA",
        "Camp Creek, GA", "East Point, GA", "Conyers, GA", "Covington, GA", "Lithonia, GA",
        "Stonecrest, GA", "Decatur, GA", "Snellville, GA", "Atlanta, GA",
    ],
    "home_store": {"name": "Lowe's McDonough #1153 (101 Willow Lane)", "state": "GA"},
}

HOME_STATE = REGION["state"]
