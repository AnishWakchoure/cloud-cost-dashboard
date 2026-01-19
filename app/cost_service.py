from app.aws_client import get_cost_explorer_client

def get_daily_cost(start_date, end_date):
    ce = get_cost_explorer_client()

    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": start_date,
            "End": end_date
        },
        Granularity="DAILY",
        Metrics=["UnblendedCost"]
    )

    return response["ResultsByTime"]
