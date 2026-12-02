import random

# Game settings
TOTAL_DAYS = 14
DAILY_HOURS = 8
DAILY_EXPENSE = 30
EVENT_CHANCE = 0.40

# Character profiles
CHARACTERS = {
    "female1": {
        "type": "The Scholar",
        "gpa": 3.50,
        "money": 150,
        "energy": 80,
        "happiness": 65,
        "ability": "Extra GPA from studying."
    },
    "female2": {
        "type": "The Social Butterfly",
        "gpa": 2.80,
        "money": 180,
        "energy": 90,
        "happiness": 100,
        "ability": "Extra happiness from socializing."
    },
    "female3": {
        "type": "The Hard Worker",
        "gpa": 3.00,
        "money": 300,
        "energy": 75,
        "happiness": 65,
        "ability": "Earn more money from working."
    },
    "male1": {
        "type": "The Athlete",
        "gpa": 2.70,
        "money": 150,
        "energy": 100,
        "happiness": 85,
        "ability": "Recover more energy from resting."
    },
    "male2": {
        "type": "The Lucky Student",
        "gpa": 3.00,
        "money": 200,
        "energy": 80,
        "happiness": 80,
        "ability": "Reduce negative random event effects by 30%."
    },
    "male3": {
        "type": "The All-Rounder",
        "gpa": 3.10,
        "money": 200,
        "energy": 90,
        "happiness": 80,
        "ability": "Save $10 on daily living expenses."
    }
}

# Basic activity settings
ACTIVITIES = {
    "study": {
        "gpa": 0.08,
        "energy": -20,
        "happiness": -5
    },
    "work": {
        "money": 40,
        "energy": -20,
        "happiness": -5
    },
    "rest": {
        "energy": 30,
        "happiness": 5
    },
    "socialize": {
        "happiness": 25,
        "money": -20,
        "energy": -5
    }
}

# Random events
RANDOM_EVENTS = [
    {
        "name": "Surprise Quiz",
        "message": "Your professor announced a surprise quiz.",
        "weight": 15,
        "changes": {"gpa": -0.15}
    },
    {
        "name": "Scholarship",
        "message": "You received a scholarship!",
        "weight": 5,
        "changes": {"money": 100}
    },
    {
        "name": "Unexpected Bill",
        "message": "An unexpected bill arrived.",
        "weight": 10,
        "changes": {"money": -80}
    },
    {
        "name": "Getting Sick",
        "message": "You got sick during finals.",
        "weight": 10,
        "changes": {"energy": -30, "happiness": -10}
    },
    {
        "name": "Extra Credit",
        "message": "Your professor awarded extra credit!",
        "weight": 10,
        "changes": {"gpa": 0.15}
    },
    {
        "name": "Friend's Birthday",
        "message": "You celebrated your friend's birthday.",
        "weight": 10,
        "changes": {"money": -30, "happiness": 20}
    },
    {
        "name": "Bad Exam Result",
        "message": "Your exam was harder than expected.",
        "weight": 10,
        "changes": {"gpa": -0.20, "happiness": -15}
    },
    {
        "name": "Free Coffee",
        "message": "Someone bought you a coffee!",
        "weight": 10,
        "changes": {"energy": 15}
    },
    {
        "name": "Assignment Deadline",
        "message": "An assignment is due sooner than expected.",
        "weight": 15,
        "changes": {"energy": -20, "happiness": -10}
    },
    {
        "name": "Lucky Day",
        "message": "Everything went well today!",
        "weight": 5,
        "changes": {"happiness": 25}
    }
]


# Get activity effects based on character
def get_activities(avatar):

    activities = {
        name: changes.copy()
        for name, changes in ACTIVITIES.items()
    }

    if avatar == "female1":
        activities["study"]["gpa"] = 0.12

    elif avatar == "female2":
        activities["socialize"]["happiness"] = 35

    elif avatar == "female3":
        activities["work"]["money"] = 55

    elif avatar == "male1":
        activities["rest"]["energy"] = 45

    return activities


# Create a new game
def new_game(character):

    avatar = character["avatar"]
    profile = CHARACTERS[avatar]

    return {
        "character": character,
        "character_type": profile["type"],
        "ability": profile["ability"],
        "day": 1,
        "hours": DAILY_HOURS,
        "gpa": profile["gpa"],
        "money": profile["money"],
        "energy": profile["energy"],
        "happiness": profile["happiness"],
        "study_hours": 0,
        "daily_expense": 20 if avatar == "male3" else 30,
        "activities": get_activities(avatar),
        "events": [],
        "finished": False
    }


# Keep statistics within their limits
def check_stats(game):

    game["gpa"] = round(max(0, min(4.0, game["gpa"])), 2)
    game["energy"] = max(0, min(100, game["energy"]))
    game["happiness"] = max(0, min(100, game["happiness"]))
    game["money"] = max(0, game["money"])


# Perform an activity
def perform_activity(game, activity):

    if game["finished"]:
        return "The game has ended."

    if activity not in ACTIVITIES:
        return "Invalid activity."

    if game["hours"] < 2:
        return "You have no hours left today."

    avatar = game["character"]["avatar"]
    activities = get_activities(avatar)
    changes = activities[activity]

    if game["energy"] + changes.get("energy", 0) < 0:
        return "You are too tired. Get some rest!"

    if game["money"] + changes.get("money", 0) < 0:
        return "You do not have enough money."

    for stat, change in changes.items():
        game[stat] += change

    if activity == "study":
        game["study_hours"] = game.get("study_hours", 0) + 2

    game["hours"] -= 2

    check_stats(game)

    return f"You completed {activity}!"


# Apply random event effects
def apply_event(game, event):

    effects = {}
    avatar = game["character"]["avatar"]

    for stat, change in event["changes"].items():

        # Lucky Student special ability
        if avatar == "male2" and change < 0:

            change *= 0.70

            if stat == "gpa":
                change = round(change, 2)
            else:
                change = round(change)

        before = game[stat]
        game[stat] += change

        check_stats(game)

        effects[stat] = round(game[stat] - before, 2)

    game["events"].append({
        "name": event["name"],
        "message": event["message"],
        "changes": effects
    })


# Generate random events
def random_event(game):

    game["events"] = []

    low_energy = game["energy"] < 25
    low_happiness = game["happiness"] < 30
    high_gpa = game["gpa"] >= 3.80
    low_money = game["money"] < 30

    # General random event
    if random.random() < EVENT_CHANCE:

        weights = [
            event["weight"]
            for event in RANDOM_EVENTS
        ]

        event = random.choices(
            RANDOM_EVENTS,
            weights=weights,
            k=1
        )[0]

        apply_event(game, event)

    # Low energy risk
    if low_energy and random.random() < 0.30:

        apply_event(game, {
            "name": "Exhaustion",
            "message": "Lack of rest made you sick.",
            "changes": {
                "energy": -20,
                "happiness": -10
            }
        })

    # Low happiness risk
    if low_happiness and random.random() < 0.25:

        apply_event(game, {
            "name": "Severe Stress",
            "message": "Stress affected your GPA.",
            "changes": {"gpa": -0.10}
        })

    # High GPA reward
    if high_gpa and random.random() < 0.10:

        apply_event(game, {
            "name": "Academic Award",
            "message": "Your excellent GPA earned you a reward!",
            "changes": {"money": 100}
        })

    # Financial risk
    if low_money and random.random() < 0.20:

        apply_event(game, {
            "name": "Financial Stress",
            "message": "Financial problems affected your happiness.",
            "changes": {"happiness": -15}
        })


# Move to the next day
def next_day(game):

    if game["finished"]:
        return "The game has ended."

    messages = []

    # Daily academic pressure
    game["gpa"] -= 0.05

    # No studying penalty
    if game.get("study_hours", 0) == 0:

        game["gpa"] -= 0.15

        messages.append(
            "You forgot to study! GPA -0.15."
        )

    # Low energy penalty
    if game["energy"] < 25:

        game["gpa"] -= 0.10

        messages.append(
            "You are exhausted! GPA -0.10."
        )

    # Daily stress
    game["happiness"] -= 10

    # Character-specific living expenses
    avatar = game["character"]["avatar"]

    expense = 20 if avatar == "male3" else DAILY_EXPENSE

    if game["money"] < expense:

        game["happiness"] -= 15

        messages.append(
            "You cannot afford your living expenses!"
        )

    game["money"] -= expense

    messages.append(
        f"Daily expenses: ${expense}."
    )

    # Low happiness penalty
    if game["happiness"] < 30:

        game["gpa"] -= 0.05

        messages.append(
            "Stress affected your GPA."
        )

    check_stats(game)

    # Random events
    random_event(game)

    # Overnight recovery
    game["energy"] += 10

    check_stats(game)

    # Finish the game
    if game["day"] >= TOTAL_DAYS:

        game["finished"] = True

        return "Finals week is over! " + " ".join(messages)

    # Start a new day
    game["day"] += 1
    game["hours"] = DAILY_HOURS
    game["study_hours"] = 0

    return f"Welcome to Day {game['day']}! " + " ".join(messages)