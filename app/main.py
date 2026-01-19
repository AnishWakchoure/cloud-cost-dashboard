from app.cost_service import get_daily_cost

if __name__ == "__main__":
    costs = get_daily_cost("2025-01-01", "2025-01-02")

    print("Daily Cost Data:")
    for day in costs:
        amount = day["Total"]["UnblendedCost"]["Amount"]
        print(f"{day['TimePeriod']['Start']} → ${amount}")
