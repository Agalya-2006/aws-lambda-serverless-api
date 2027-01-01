
import json

def lambda_handler(event, context):
    name = event.get("name", "Student")
    feedback = event.get("feedback", "No feedback")

    response = {
        "message": "Feedback submitted successfully!",
        "student_name": name,
        "feedback": feedback
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response)
    }
