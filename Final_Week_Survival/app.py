from flask import Flask, render_template, request, session, redirect, url_for
from game import new_game, perform_activity, next_day

app = Flask(__name__)
app.secret_key = "final-week-survival-demo-key"


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Enter player name
@app.route("/start", methods=["POST"])
def start():
    player_name = request.form.get("player_name", "").strip()

    if not player_name:
        return render_template("index.html", error="Please enter your name.")

    return render_template("character.html", player_name=player_name)


# Create character and start game
@app.route("/create_character", methods=["POST"])
def create_character():
    character = {
        "name": request.form["player_name"],
        "gender": request.form["gender"],
        "hair_color": request.form["hair_color"],
        "outfit": request.form["outfit"],
        "avatar": request.form["avatar"]
    }

    session["game"] = new_game(character)
    session["message"] = "Finals are coming. How will you spend your day?"

    return redirect(url_for("planner"))


# Game page
@app.route("/planner")
def planner():
    if "game" not in session:
        return redirect(url_for("home"))

    game = session["game"]

    return render_template(
        "planner.html",
        game=game,
        character=game["character"],
        player_name=game["character"]["name"],
        message=session.get("message", "")
    )


# Perform daily activity
@app.route("/activity", methods=["POST"])
def activity():
    if "game" not in session:
        return redirect(url_for("home"))

    game = session["game"]
    selected_activity = request.form.get("activity", "")

    message = perform_activity(game, selected_activity)

    session["game"] = game
    session["message"] = message

    return redirect(url_for("planner"))


# Start the next day
@app.route("/next_day", methods=["POST"])
def advance_day():
    if "game" not in session:
        return redirect(url_for("home"))

    game = session["game"]
    message = next_day(game)

    session["game"] = game
    session["message"] = message

    if game["finished"]:
        return redirect(url_for("results"))

    return redirect(url_for("planner"))


# Final results
@app.route("/results")
def results():
    if "game" not in session:
        return redirect(url_for("home"))

    return render_template(
        "results.html",
        game=session["game"]
    )


# Restart game
@app.route("/restart")
def restart():
    session.clear()
    return redirect(url_for("home"))


# Run Flask
if __name__ == "__main__":
    app.run(debug=True, port=5001)