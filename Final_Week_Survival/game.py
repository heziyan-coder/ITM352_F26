# Game settings
TOTAL_DAYS = 14
DAILY_HOURS = 8

# Activity settings
ACTIVITIES = {
    "study": {"gpa": 0.10, "energy": -15},
    "work": {"money": 40, "energy": -15},
    "rest": {"energy": 25},
    "socialize": {"happiness": 20, "money": -15}
}


# Create a new game
def new_game(character):
    return {
        "character": character,
        "day": 1,
        "hours": DAILY_HOURS,
        "gpa": 3.00,
        "money": 200,
        "energy": 100,
        "happiness": 80,
        "finished": False
    }


# Perform an activity
def perform_activity(game, activity):
    if game["finished"]:
        return "The game has ended."

    if activity not in ACTIVITIES:
        return "Invalid activity."

    if game["hours"] < 2:
        return "You have no hours left today."

    changes = ACTIVITIES[activity]

    if game["energy"] + changes.get("energy", 0) < 0:
        return "You are too tired. Get some rest!"

    if game["money"] + changes.get("money", 0) < 0:
        return "You do not have enough money."

    for stat, change in changes.items():
        game[stat] += change

    game["gpa"] = round(max(0, min(4.0, game["gpa"])), 2)
    game["energy"] = max(0, min(100, game["energy"]))
    game["happiness"] = max(0, min(100, game["happiness"]))

    game["hours"] -= 2

    return f"You completed {activity}!"


# Move to the next day
def next_day(game):
    if game["finished"]:
        return "The game has ended."

    if game["day"] >= TOTAL_DAYS:
        game["finished"] = True
        return "Finals week is over!"

    game["day"] += 1
    game["hours"] = DAILY_HOURS
    game["energy"] = min(100, game["energy"] + 20)
    game["happiness"] = max(0, game["happiness"] - 10)

    return f"Welcome to Day {game['day']}!"