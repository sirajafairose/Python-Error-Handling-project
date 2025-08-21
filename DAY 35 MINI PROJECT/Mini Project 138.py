#Daily Task Manager App

import os
from datetime import date


today = date.today().strftime("%Y-%m-%d") + ".txt"

def add_task(task):
    with open(today, "a") as file: 
        file.write(task + "\n")
    print(f"Task added: {task}")

def view_tasks():
    if not os.path.exists(today):
        print("No tasks for today yet.")
        return
    
    with open(today, "r") as file: 
        tasks = file.readlines()
    
    if tasks:
        print("\nToday's Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task.strip()}")
    else:
        print("No tasks found.")

def delete_task(task_number):
    if not os.path.exists(today):
        print("No task file found.")
        return
    
    with open(today, "r") as file:
        tasks = file.readlines()
    
    if 0 < task_number <= len(tasks):
        removed = tasks.pop(task_number - 1)
        
        with open(today, "w") as file:
            file.writelines(tasks)
        
        print(f"Deleted task: {removed.strip()}")
    else:
        print("Invalid task number.")


while True:
    print("\n--- Daily Task Tracker ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        view_tasks()
        try:
            num = int(input("Enter task number to delete: "))
            delete_task(num)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.")
