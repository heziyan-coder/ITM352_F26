from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start():
    player_name = request.form.get("player_name", "").strip()

    if not player_name:
        return render_template("index.html", error="Please enter your name.")

    return render_template("character.html", player_name=player_name)


@app.route("/create_character", methods=["POST"])
def create_character():

    character = {
        "name": request.form["player_name"],
        "gender": request.form["gender"],
        "avatar": request.form["avatar"],
        "hair_color": request.form["hair_color"],
        "outfit": request.form["outfit"]
    }

    return render_template(
        "planner.html",
        player_name=character["name"],
        character=character
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)