from flask import *
app = Flask(__name__)

mike_bets = []
jake_bets = []


@app.route("/")
def diplay():
    return render_template("index.html", Mike = mike_bets, Jake = jake_bets)

@app.route("/action", methods = ["POST", "GET"])
def action():
    mike_bet = int(request.form.get("Mike"))
    jake_bet = int(request.form.get("Jake"))
    if mike_bet < 0 or jake_bet < 0:
            return redirect("/error")
        
    else:
        mike_bets.append(mike_bet)
        jake_bets.append(jake_bet)
    
    return redirect("/success")

@app.route("/success")
def success():
    return render_template("success.html")

@app.route("/error")
def error():
     return render_template("error.html")

if __name__ == "__main__":
    app.run()