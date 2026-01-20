from app.aws_client import get_cost_explorer_client
from datetime import datetime, timedelta

def get_last_n_days_cost(n_days=7):
    """
    Fetch AWS cost for the last n days (daily granularity).
    """
    ce = get_cost_explorer_client()

    end_date = datetime.utcnow().date()
    start_date = end_date - timedelta(days=n_days)

    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": start_date.strftime("%Y-%m-%d"),
            "End": end_date.strftime("%Y-%m-%d")
        },
        Granularity="DAILY",
        Metrics=["UnblendedCost"]
    )

    dates = []
    costs = []

    for day in response["ResultsByTime"]:
        date = day["TimePeriod"]["Start"]
        amount = float(day["Total"]["UnblendedCost"]["Amount"])

        dates.append(date)
        costs.append(amount)

    return dates, costs
