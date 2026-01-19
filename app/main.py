import boto3

# Create a session using your named profile
session = boto3.Session(profile_name="cloud-cost-dashboard")

# Create Cost Explorer client
ce = session.client("ce")

# Make a safe, read-only API call
response = ce.get_cost_and_usage(
    TimePeriod={
        "Start": "2025-01-01",
        "End": "2025-01-02"
    },
    Granularity="DAILY",
    Metrics=["UnblendedCost"]
)

print("✅ Connected to AWS Cost Explorer successfully")
print(response)
