#Student Marks Recorder (CSV-based)

import csv
import os

FILENAME = "students.csv"

def add_student(name, roll, marks):
   
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, roll, marks])
    print(f"Student {name} added successfully!")

def view_students():
    if not os.path.exists(FILENAME):
        raise FileNotFoundError("⚠ No student records found. Please add data first.")
    
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        records = list(reader)
    
    if records:
        print("\n--- Student Records ---")
        for row in records:
            print(f"Name: {row[0]}, Roll: {row[1]}, Marks: {row[2]}")
    else:
        print("No records available.")

def calculate_average_and_topper():
    if not os.path.exists(FILENAME):
        raise FileNotFoundError("⚠ No student records found.")
    
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        records = list(reader)
    
    if not records:
        print("No data to calculate.")
        return
    
    marks_list = [int(row[2]) for row in records]
    avg = sum(marks_list) / len(marks_list)
    
    topper_index = marks_list.index(max(marks_list))
    topper = records[topper_index]
    
    print(f"\n📊 Average Marks: {avg:.2f}")
    print(f"🏆 Topper: {topper[0]} (Roll: {topper[1]}, Marks: {topper[2]})")


while True:
    print("\n--- Student Records System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Calculate Average & Topper")
    print("4. Exit")

    choice = input("Choose an option: ")

    try:
        if choice == "1":
            name = input("Enter name: ")
            roll = input("Enter roll number: ")
            marks = input("Enter marks: ")
            add_student(name, roll, marks)
        elif choice == "2":
            view_students()
        elif choice == "3":
            calculate_average_and_topper()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
    except FileNotFoundError as e:
        print(e)
        print("Invalid choice, try again.")
