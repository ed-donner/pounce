from dotenv import load_dotenv
import requests
import os
import sys

load_dotenv(override=True)

def notify(message: str):
    """
    Sends a push notification to the user
    """
    response = requests.post(
        "https://api.pushover.net/1/messages.json",
        data={
            "token": os.getenv("PUSHOVER_TOKEN"),
            "user": os.getenv("PUSHOVER_USER"),
            "message": message,
        }
    )
    response.raise_for_status()


if __name__ == "__main__":
    message = sys.argv[1] if len(sys.argv) > 1 else "Empty notification"
    notify(message)