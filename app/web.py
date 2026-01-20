from flask import Flask, render_template
from app.cost_service import get_last_n_days_cost
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates"),
    static_folder=os.path.join(BASE_DIR, "static")
)

@app.route("/")
def dashboard():
    dates, costs = get_last_n_days_cost(n_days=7)
    total_cost = round(sum(costs), 2)

    return render_template(
        "dashboard.html",
        total_cost=total_cost,
        dates=dates,
        costs=costs
    )

if __name__ == "__main__":
    app.run(debug=True)
