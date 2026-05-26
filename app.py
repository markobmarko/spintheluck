from flask import Flask, render_template, request, redirect, session
import random

app = Flask(__name__)

app.secret_key = "casino_secret_key"

# =========================
# SYMBOLS
# =========================

symbols = [
    "🍒",
    "🍋",
    "🍀",
    "💎",
    "7️⃣",
    "👑",
    "🔥"
]

# =========================
# SYMBOL VALUES
# =========================

symbol_values = {
    "🍒": 2,
    "🍋": 3,
    "🍀": 5,
    "💎": 10,
    "7️⃣": 20,
    "👑": 35,
    "🔥": 50
}

# =========================
# START BALANCE
# =========================

START_BALANCE = 100000

# =========================
# HOME
# =========================

@app.route("/")
def home():

    if "balance" not in session:
        session["balance"] = START_BALANCE

    if "bet" not in session:
        session["bet"] = 1000

    reels = ["❓", "❓", "❓"]

    return render_template(
        "index.html",
        reels=reels,
        balance=session["balance"],
        bet=session["bet"],
        result="SPIN TO PLAY",
        win=0,
        jackpot="GOOD LUCK!"
    )

# =========================
# INCREASE BET
# =========================

@app.route("/bet_up")
def bet_up():

    if "bet" not in session:
        session["bet"] = 1000

    session["bet"] += 1000

    if session["bet"] > 50000:
        session["bet"] = 50000

    return redirect("/")

# =========================
# DECREASE BET
# =========================

@app.route("/bet_down")
def bet_down():

    if "bet" not in session:
        session["bet"] = 1000

    session["bet"] -= 1000

    if session["bet"] < 1000:
        session["bet"] = 1000

    return redirect("/")

# =========================
# INSTAGRAM BONUS
# =========================

@app.route("/bonus")
def bonus():

    if "bonus_claimed" not in session:

        session["balance"] += 50000
        session["bonus_claimed"] = True

    return redirect("/")

# =========================
# SPIN
# =========================

@app.route("/spin")
def spin():

    if "balance" not in session:
        session["balance"] = START_BALANCE

    if "bet" not in session:
        session["bet"] = 1000

    bet = session["bet"]

    # =========================
    # GAME OVER
    # =========================

    if session["balance"] <= 0:

        return render_template(
            "index.html",
            reels=["💀", "💀", "💀"],
            balance=0,
            bet=bet,
            result="GAME OVER",
            win=0,
            jackpot="FOLLOW INSTAGRAM FOR BONUS COINS"
        )

    # =========================
    # REMOVE BET
    # =========================

    session["balance"] -= bet

    # =========================
    # MORE LOSSES THAN WINS
    # =========================

    chance = random.randint(1, 100)

    # 70% lose
    if chance <= 70:

        reels = [
            random.choice(symbols),
            random.choice(symbols),
            random.choice(symbols)
        ]

        while reels[0] == reels[1] == reels[2]:

            reels = [
                random.choice(symbols),
                random.choice(symbols),
                random.choice(symbols)
            ]

        result = "YOU LOST"
        win = 0
        jackpot = "CASINO ALWAYS WINS 😈"

    else:

        symbol = random.choice(symbols)

        reels = [symbol, symbol, symbol]

        multiplier = symbol_values[symbol]

        win = bet * multiplier

        session["balance"] += win

        result = "BIG WIN!"

        jackpot = f"{symbol} MULTIPLIER x{multiplier}"

    # =========================
    # HUGE JACKPOT CHANCE
    # =========================

    mega = random.randint(1, 300)

    if mega == 7:

        reels = ["🔥", "🔥", "🔥"]

        mega_win = bet * 200

        session["balance"] += mega_win

        win = mega_win

        result = "MEGA JACKPOT"

        jackpot = "YOU BROKE THE CASINO"

    return render_template(
        "index.html",
        reels=reels,
        balance=session["balance"],
        bet=bet,
        result=result,
        win=win,
        jackpot=jackpot
    )

# =========================
# RUN
# =========================

if __name__ == "__main__":
    app.run(debug=True)