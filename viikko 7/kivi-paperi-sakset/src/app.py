from uuid import uuid4

from flask import Flask, redirect, render_template, request, session

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


MOVES = ("k", "p", "s")
MOVE_NAMES = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
WINNING_SCORE = 5


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.update(SECRET_KEY="kivi-paperi-sakset", games={})
    if test_config:
        app.config.update(test_config)

    @app.get("/")
    def index():
        game = app.config["games"].get(session.get("game_id"))
        return render_template("index.html", game=game, move_names=MOVE_NAMES)

    @app.post("/new")
    def new_game():
        mode = request.form.get("mode")
        if mode not in ("kaksinpeli", "tekoaly", "parempi_tekoaly"):
            mode = "tekoaly"

        if mode == "tekoaly":
            opponent = Tekoaly()
        elif mode == "parempi_tekoaly":
            opponent = TekoalyParannettu(10)
        else:
            opponent = None

        game_id = uuid4().hex
        session["game_id"] = game_id
        app.config["games"][game_id] = {
            "mode": mode,
            "tuomari": Tuomari(),
            "opponent": opponent,
            "rounds": 0,
            "computer_move": None,
            "finished": False,
            "winner": None,
            "error": None,
        }
        return redirect("/")

    @app.post("/move")
    def move():
        game = app.config["games"].get(session.get("game_id"))
        if game is None:
            return redirect("/")

        if game["finished"]:
            return redirect("/")

        first_move = request.form.get("first_move", "").strip().lower()
        if first_move not in MOVES:
            game["finished"] = True
            game["error"] = "Virheellinen siirto. Peli päättyi."
            return redirect("/")

        if game["mode"] == "kaksinpeli":
            second_move = request.form.get("second_move", "").strip().lower()
            if second_move not in MOVES:
                game["finished"] = True
                game["error"] = "Virheellinen siirto. Peli päättyi."
                return redirect("/")
            computer_move = second_move
        else:
            opponent = game["opponent"]
            computer_move = opponent.anna_siirto()
            opponent.aseta_siirto(first_move)

        game["tuomari"].kirjaa_siirto(first_move, computer_move)
        game["computer_move"] = computer_move
        game["rounds"] += 1
        if game["tuomari"].ekan_pisteet >= WINNING_SCORE:
            game["finished"] = True
            game["winner"] = "Ensimmäinen pelaaja voitti!"
        elif game["tuomari"].tokan_pisteet >= WINNING_SCORE:
            game["finished"] = True
            game["winner"] = (
                "Toinen pelaaja voitti!"
                if game["mode"] == "kaksinpeli"
                else "Tietokone voitti!"
            )
        return redirect("/")

    @app.post("/reset")
    def reset():
        session.pop("game_id", None)
        return redirect("/")

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5001, debug=False)
