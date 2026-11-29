from flask import Flask, render_template, redirect, url_for
import firewall

app = Flask(__name__)


@app.route("/")
def dashboard():

    logs = firewall.firewall_logs

    total = len(logs)

    allowed = sum(1 for log in logs if log["Decision"] == "ALLOWED")

    blocked = sum(1 for log in logs if log["Decision"] == "BLOCKED")

    return render_template(
        "index.html",
        logs=logs,
        total=total,
        allowed=allowed,
        blocked=blocked
    )


@app.route("/simulate")
def simulate():

    firewall.simulate_traffic()

    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)