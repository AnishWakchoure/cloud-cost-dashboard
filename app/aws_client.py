import boto3

def get_cost_explorer_client(profile_name="cloud-cost-dashboard"):
    session = boto3.Session(profile_name=profile_name)
    return session.client("ce")
