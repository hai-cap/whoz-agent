from flask import Flask

from services.bigquery_service import get_stale_profiles
from services.gemini_service import create_reminder
from services.reminder_service import save_reminder
from services.teams_service import send_teams_message

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():

    return {
        "status": "ok"
    }


@app.route("/process", methods=["POST"])
def process():

    try:

        employees = get_stale_profiles()

        # Limitar registros durante pruebas
        employees = employees[:5]

        results = []

        for employee in employees:

            try:

                generated_message = create_reminder(
                    employee
                )

                send_teams_message(
                    employee,
                    generated_message
                )

                save_reminder(
                    employee,
                    generated_message
                )

                results.append({
                    "employee_id": employee["employee_id"],
                    "employee_name": employee["employee_name"],
                    "days_since_update": employee["days_since_update"],
                    "status": "SUCCESS"
                })

            except Exception as e:

                results.append({
                    "employee_id": employee["employee_id"],
                    "employee_name": employee["employee_name"],
                    "status": "ERROR",
                    "error": str(e)
                })

        return {
            "status": "success",
            "employees_processed": len(results),
            "results": results
        }

    except Exception as e:

        return {
            "status": "error",
            "message": str(e)
        }, 500