from datetime import datetime

def validate_task_title(title):
    if not title or len(title) == 0:
        print("Error: Task title cannot be empty.")
        return False
    if len(title) < 3:
        print("Error: Task title must be at least 3 characters long.")
        return False
    if len(title) > 100:
        print("Error: Task title cannot exceed 100 characters.")
        return False
    return True

def validate_task_description(description):
    if not description or len(description) == 0:
        print("Error: Task description cannot be empty.")
        return False
    if len(description) < 5:
        print("Error: Task description must be at least 5 characters long.")
        return False
    if len(description) > 500:
        print("Error: Task description cannot exceed 500 characters.")
        return False
    return True

def validate_due_date(due_date):
    if not due_date or len(due_date) == 0:
        print("Error: Due date cannot be empty.")
        return False
    try:
        parsed_date = datetime.strptime(due_date, "%Y-%m-%d")
        if parsed_date.date() < datetime.now().date():
            print("Error: Due date cannot be in the past.")
            return False
        return True
    except ValueError:
        print("Error: Invalid date format. Please use YYYY-MM-DD.")
        return False