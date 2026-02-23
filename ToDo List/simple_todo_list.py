import os
import json
from datetime import datetime, timedelta

filename = "tasks.json"

# Load existing tasks
if os.path.exists(filename):
    with open(filename, "r") as f:
        tasks = json.load(f)
else:
    tasks = []
# Proirty mapping for sorting
priority_map = {"high": 1, "medium": 2, "low": 3}


def save_tasks():
    tasks.sort(key=lambda t: (priority_map.get(
        t["priority"], 4), -t.get("streak", 0)))
    with open(filename, "w") as f:
        json.dump(tasks, f, indent=4)


def get_today():
    return datetime.now().date()


def reset_daily_tasks():
    today = get_today()
    for t in tasks:
        last_date = t.get("last_completed_date")
        if last_date:
            last_date_obj = datetime.fromisoformat(last_date).date()
            if last_date_obj < today:
                t["completed"] = False
                if last_date_obj < today - timedelta(days=1):
                    t["streak"] = 0  # reset streak if missed a day


while True:
    print("--- To-Do List ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")
    print("4. Mark task as completed")
    print("5. Delete task")

    choice = input("Enter your choice: ").strip()

    if choice == "1":  # Add task
        new_task = input("Enter a new task: ").strip()
        priority = input(
            "Enter priority (high, medium, low) [medium]: ").strip().lower() or "medium"
        if priority not in ["high", "medium", "low"]:
            print("Invalid priority. Defaulting to 'medium'.")
            priority = "medium"
        todo = {
            "task": new_task,
            "priority": priority,
            "completed": False,
            "streak": 0,
            "last_completed_date": None
        }
        tasks.append(todo)
        save_tasks()
        print(f"Added: {new_task} ({priority})")

    elif choice == "2":  # View tasks
        if not tasks:
            print("\nNo tasks to display.\n")
        else:
            print("\nYour Tasks:\n")
            for idx, t in enumerate(tasks):
                status = "[✓]" if t["completed"] else "[ ]"
                priority_icon = "🔴" if t["priority"] == "high" else "🟡" if t["priority"] == "medium" else "🟢"
                streak_info = f"Streak: {t['streak']}" if t.get(
                    "streak", 0) > 0 else ""
                print(
                    f"{idx + 1}. {status} {t['task']}  ({priority_icon}) {streak_info}")

    elif choice == "3":  # Exit
        print("Goodbye!")
        break

    elif choice == "4":  # Mark as completed
        if not tasks:
            print("\nNo tasks to mark as completed.\n")
        else:
            try:
                task_num = int(
                    input("Enter the task number to mark as completed: ")) - 1
                if 0 <= task_num < len(tasks):
                    t = tasks[task_num]
                    today = get_today()
                    last_date = t.get("last_completed_date")

                    # Update streak
                    if last_date:
                        last_date_obj = datetime.fromisoformat(
                            last_date).date()
                        if last_date_obj == today - timedelta(days=1):
                            t["streak"] += 1  # continue streak
                        elif last_date_obj == today:
                            print("Task already completed today!")
                            continue
                        else:
                            t["streak"] = 1  # missed days, reset streak
                    else:
                        t["streak"] = 1  # first completion

                    t["completed"] = True
                    t["last_completed_date"] = today.isoformat()
                    save_tasks()
                    print(
                        f"Marked task '{t['task']}' as completed. Streak: {t['streak']}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "5":  # Delete task
        if not tasks:
            print("\nNo tasks to delete.\n")
        else:
            try:
                task_num = int(input("Enter the task number to delete: ")) - 1
                if 0 <= task_num < len(tasks):
                    removed = tasks.pop(task_num)
                    save_tasks()
                    print(f"Deleted task: {removed['task']}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    else:
        print("Invalid choice. Please try again.")
