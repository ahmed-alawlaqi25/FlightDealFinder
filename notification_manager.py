import os
from dotenv import load_dotenv
from twilio.rest import Client
load_dotenv()

class NotificationManager:
    def __init__(self):
        self.account_sid = os.getenv("TWILIO_ACCOUNT_SID")
        self.auth_token = os.getenv("TWILIO_AUTH_TOKEN")
        self.client = Client(self.account_sid, self.auth_token)

    def message_sending(self):
        message = self.client.messages.create(
            from_=f"whatsapp:{os.getenv("TWILIO_NUMBER")}",
            to=f"whatsapp:{os.getenv("MY_NUMBER")}",
            body="Join Earth's mightiest heroes. Like Kevin Bacon.",
        )
        print(message.body)
