import json
from datetime import datetime

FILENAME = "tasks.json"

def load_tasks():
    try:
        with open(FILENAME, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(tasks):
    task = input("Enter task name: ")
    deadline = input("Enter deadline (YYYY-MM-DD): ")
    try:
        datetime.strptime(deadline, "%Y-%m-%d")
        tasks.append({"task": task, "deadline": deadline, "completed": False})
        print("Task added successfully.")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")

def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return
    print("\nTo-Do List:")
    for i, task in enumerate(tasks):
        due = datetime.strptime(task["deadline"], "%Y-%m-%d")
        days_left = (due - datetime.now()).days
        status = "✔ Done" if task["completed"] else f"⏳ Due in {days_left} days"
        print(f"{i+1}. {task['task']} - {task['deadline']} - {status}")
    print()

def mark_complete(tasks):
    view_tasks(tasks)
    try:
        task_no = int(input("Enter task number to mark as completed: ")) - 1
        if 0 <= task_no < len(tasks):
            tasks[task_no]["completed"] = True
            print("Task marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    tasks = load_tasks()
    while True:
        print("\n1. View Tasks\n2. Add Task\n3. Mark Completed\n4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
            save_tasks(tasks)
        elif choice == "3":
            mark_complete(tasks)
            save_tasks(tasks)
        elif choice == "4":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()