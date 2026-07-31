from flask import Flask, render_template, abort

from reports import (
    get_latest_report,
    get_complete_report,
    get_player_history,
)


app = Flask(__name__)


# ==========================================================
# Main page
# ==========================================================

@app.route("/")
def index():

    report = get_latest_report()

    if report is None:

        return render_template(
            "index.html",
            report=None,
            members=[]
        )

    complete_report = get_complete_report(
        report["report_id"]
    )

    return render_template(
        "index.html",
        report=report,
        members=complete_report["members"]
    )


# ==========================================================
# Player page
# ==========================================================

@app.route("/player/<int:player_id>")
def player(player_id):

    history = get_player_history(
        player_id
    )

    if not history:

        abort(404)

    return render_template(
        "player.html",
        player=history[0],
        history=history
    )


# ==========================================================
# Run
# ==========================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )