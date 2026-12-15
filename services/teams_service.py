import os
import requests
from datetime import datetime


def send_teams_message(employee, generated_message):

    webhook_url = os.getenv(
        "TEAMS_WEBHOOK_URL"
    )

    payload = {
        "type": "message",
        "attachments": [
            {
                "contentType": "application/vnd.microsoft.card.adaptive",
                "content": {
                    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
                    "type": "AdaptiveCard",
                    "version": "1.4",
                    "body": [

                        {
                            "type": "TextBlock",
                            "text": "⚠️ WHOZ PROFILE COMPLIANCE ALERT",
                            "weight": "Bolder",
                            "size": "Large",
                            "color": "Attention"
                        },

                        {
                            "type": "FactSet",
                            "facts": [
                                {
                                    "title": "Employee",
                                    "value": employee["employee_name"]
                                },
                                {
                                    "title": "Employee ID",
                                    "value": employee["employee_id"]
                                },
                                {
                                    "title": "Email",
                                    "value": employee["email_tracker"]
                                },
                                {
                                    "title": "Days Since Update",
                                    "value": str(
                                        employee["days_since_update"]
                                    )
                                }
                            ]
                        },

                        {
                            "type": "TextBlock",
                            "text": "AI Recommendation",
                            "weight": "Bolder",
                            "spacing": "Medium"
                        },

                        {
                            "type": "TextBlock",
                            "text": generated_message,
                            "wrap": True
                        },

                        {
                            "type": "TextBlock",
                            "text": (
                                f"Generated: "
                                f"{datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}"
                            ),
                            "isSubtle": True
                        }

                    ]
                }
            }
        ]
    }

    response = requests.post(
        webhook_url,
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    return True