import random

def run_automation_task():
    possible_errors = ["API_TIMEOUT", "AUTH_EXPIRED", "INVALID_SCHEMA", None]
    error = random.choice(possible_errors)

    if error:
        raise Exception(error)

    return "Automation task executed successfully"