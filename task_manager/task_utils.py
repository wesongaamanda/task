from datetime import datetime

# Import validation functions
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        return
    if not validate_task_description(description):
        return
    if not validate_due_date(due_date):
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")

# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if len(tasks) == 0:
        print("No tasks available.")
        return
    if index < 1 or index > len(tasks):
        print(f"Error: Invalid task number. Please enter a number between 1 and {len(tasks)}.")
        return
    tasks[index - 1]["completed"] = True
    print("Task marked as complete!")

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task["completed"]]
    if len(pending) == 0:
        print("No pending tasks.")
        return
    print("\nPending Tasks:")
    for i, task in enumerate(pending, start=1):
        print(f"{i}. Title: {task['title']}")
        print(f"   Description: {task['description']}")
        print(f"   Due Date: {task['due_date']}")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        print("No working currently.")
        return 0
    completed = sum(1 for task in tasks if task["completed"])
    progress = (completed / len(tasks)) * 100
    print(f"Progress: {completed}/{len(tasks)} tasks completed ({progress:.1f}%)")
    return progress