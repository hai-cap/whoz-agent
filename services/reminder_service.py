from google.cloud import bigquery
from datetime import datetime
import uuid

client = bigquery.Client()

TABLE_ID = (
    "geglobal-level-program."
    "whoz_monitoring."
    "reminder_history"
)

def save_reminder(employee, message):

    row = {
        "reminder_id": str(uuid.uuid4()),
        "employee_id": employee["employee_id"],
        "employee_name": employee["employee_name"],
        "email": employee["email_tracker"],
        "reminder_date": datetime.utcnow().isoformat(),
        "days_since_update": employee["days_since_update"],
        "generated_message": message,
        "status": "GENERATED"
    }

    errors = client.insert_rows_json(
        TABLE_ID,
        [row]
    )

    return errors