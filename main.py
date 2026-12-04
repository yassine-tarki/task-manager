# Task Manager - a simple console application to manage daily tasks.
# Course: Collaborative Tools with Git / GitHub - Part 2 (Version 2)

import json
import os

# The tasks are saved in this file so that they are still there
# the next time the program is started.
DATA_FILE = "tasks.json"

# The list that holds all the tasks.
# Each task is a dictionary, for example:
#     {"title": "Review Python", "completed": False}
# A task's number is its position in the list (the first task is number 1).
tasks = []


def show_menu():
    print()
    print("=== TASK MANAGER ===")
    print("1. Add a task   2. Display   3. Search")
    print("4. Edit a task   5. Delete a task   6. Mark as completed")
    print("7. Show the tasks to do   0. Exit")


def ask_task_number():
    # Ask for a task number and return its position in the list (0, 1, 2 ...).
    # Returns None and prints a clear message when the number does not exist,
    # so that the program never stops because of a wrong answer.
    if len(tasks) == 0:
        # display_tasks() has already said that the list is empty.
        return None
    answer = input("Task number: ").strip()
    if not answer.isdigit():
        print("Error: please type a task number (a whole number).")
        return None
    number = int(answer)
    if number < 1 or number > len(tasks):
        print(f"Error: task number {number} does not exist (choose from 1 to {len(tasks)}).")
        return None
    return number - 1


def save_tasks():
    # Write the whole task list to the JSON file.
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2, ensure_ascii=False)
    except OSError:
        print(f"Warning: the tasks could not be saved in {DATA_FILE}.")


def load_tasks():
    # Read the tasks saved by a previous run, if the file exists.
    if not os.path.exists(DATA_FILE):
        return
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            saved_tasks = json.load(file)
    except (OSError, ValueError):
        print(f"Warning: {DATA_FILE} cannot be read. Starting with an empty list.")
        return
    if not isinstance(saved_tasks, list):
        print(f"Warning: {DATA_FILE} does not contain a task list. Starting with an empty list.")
        return
    for task in saved_tasks:
        # Keep only the lines that really look like a task.
        if isinstance(task, dict) and "title" in task:
            tasks.append({
                "title": task["title"],
                "completed": bool(task.get("completed", False)),
            })
    print(f"{len(tasks)} task(s) loaded from {DATA_FILE}.")


def status_of(task):
    # Text shown in front of a task title.
    if task["completed"]:
        return "Completed"
    return "To Do"


def add_task():
    title = input("Task title: ").strip()
    if title == "":
        print("Error: the title cannot be empty.")
        return
    tasks.append({"title": title, "completed": False})
    save_tasks()
    print("Task added successfully.")


def display_tasks():
    if len(tasks) == 0:
        print("The task list is empty.")
        return
    print("--- Your tasks ---")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. [{status_of(task)}] {task['title']}")


def search_tasks():
    keyword = input("Keyword: ").strip()
    if keyword == "":
        print("Error: the keyword cannot be empty.")
        return
    found = False
    for number, task in enumerate(tasks, start=1):
        # Compare in lowercase so that "python" also finds "Python".
        if keyword.lower() in task["title"].lower():
            if not found:
                print("--- Tasks found ---")
            print(f"{number}. [{status_of(task)}] {task['title']}")
            found = True
    if not found:
        print(f'No task contains "{keyword}".')


def edit_task():
    display_tasks()
    index = ask_task_number()
    if index is None:
        return
    print(f"Current title: {tasks[index]['title']}")
    new_title = input("New title: ").strip()
    if new_title == "":
        print("Error: the title cannot be empty. Nothing was changed.")
        return
    tasks[index]["title"] = new_title
    save_tasks()
    print("Task updated successfully.")


def delete_task():
    display_tasks()
    index = ask_task_number()
    if index is None:
        return
    title = tasks[index]["title"]
    # Ask for a confirmation so that a task is never deleted by mistake.
    confirmation = input(f'Really delete "{title}"? (y/n): ').strip().lower()
    if confirmation != "y":
        print("Deletion cancelled.")
        return
    tasks.pop(index)
    save_tasks()
    print(f'Task "{title}" deleted successfully.')


def complete_task():
    display_tasks()
    index = ask_task_number()
    if index is None:
        return
    if tasks[index]["completed"]:
        print("This task is already marked as completed.")
        return
    tasks[index]["completed"] = True
    save_tasks()
    print(f'Task "{tasks[index]["title"]}" marked as completed.')


def show_pending_tasks():
    # Show only the tasks that are not completed yet.
    if len(tasks) == 0:
        print("The task list is empty.")
        return
    found = False
    for number, task in enumerate(tasks, start=1):
        if not task["completed"]:
            if not found:
                print("--- Tasks still to do ---")
            print(f"{number}. {task['title']}")
            found = True
    if not found:
        print("Well done: every task is completed.")


def main():
    load_tasks()
    choice = ""
    while choice != "0":
        show_menu()
        choice = input("Your choice: ").strip()
        if choice == "1":
            add_task()
        elif choice == "2":
            display_tasks()
        elif choice == "3":
            search_tasks()
        elif choice == "4":
            edit_task()
        elif choice == "5":
            delete_task()
        elif choice == "6":
            complete_task()
        elif choice == "7":
            show_pending_tasks()
        elif choice == "0":
            print("Goodbye!")
        else:
            print("Error: invalid option. Please choose a number from the menu.")


main()
