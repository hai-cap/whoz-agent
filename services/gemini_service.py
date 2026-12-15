import vertexai
from vertexai.generative_models import GenerativeModel

vertexai.init(
    project="geglobal-level-program",
    location="us-central1"
)

model = GenerativeModel("gemini-2.5-flash")


def create_reminder(employee):

    prompt = f"""
    You are an enterprise profile compliance assistant.

    Generate a short Microsoft Teams notification.

    Employee:
    {employee['employee_name']}

    Employee ID:
    {employee['employee_id']}

    Days Since Last Profile Update:
    {employee['days_since_update']}

    Requirements:

    - Maximum 60 words
    - Professional tone
    - Friendly tone
    - DO NOT write an email
    - DO NOT include a subject line
    - DO NOT include greetings
    - DO NOT include signatures
    - Mention the importance of keeping the profile updated
    - Mention:
        • Skills
        • Certifications
        • Tools
        • Project Experience
        • Use Cases

    Return only the notification message.
    """

    response = model.generate_content(
        prompt
    )

    return response.text