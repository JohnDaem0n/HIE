import requests
import os

# Load environment variables
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

def send_slack_alert(message: str):
    """
    Sends a message to a Slack channel using a webhook.
    Args:
        message (str): The message to send.
    """
    if not SLACK_WEBHOOK_URL:
        raise ValueError("Slack webhook URL is not configured in the environment.")
    payload = {"text": message}
    response = requests.post(SLACK_WEBHOOK_URL, json=payload)
    if response.status_code != 200:
        raise Exception(f"Failed to send Slack alert: {response.status_code}, {response.text}")

# Example usage
if __name__ == "__main__":
    send_slack_alert("Portfolio rebalancing completed successfully!")
