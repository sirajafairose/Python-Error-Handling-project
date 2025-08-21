#Employee Attendance Register

import csv
import os
from datetime import datetime

FILENAME = "attendance.csv"

# Ensure file exists and has headers
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["EmployeeID", "Name", "Date", "Time", "Status"])

def mark_attendance(emp_id, name, status="Present"):
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    with open(FILENAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([emp_id, name, date_str, time_str, status])
    
    print(f"✅ Attendance marked for {name} ({emp_id}) on {date_str} at {time_str}")

def view_attendance(emp_id=None):
    if not os.path.exists(FILENAME):
        print("❌ No attendance records found.")
        return
    
    with open(FILENAME, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        records = list(reader)
    
    if not records:
        print("No records available.")
        return
    
    print("\n--- Attendance Records ---")
    for row in records:
        if emp_id is None or row["EmployeeID"] == emp_id:
            print(f"Employee: {row['Name']} ({row['EmployeeID']})")
            print(f"Date: {row['Date']} | Time: {row['Time']} | Status: {row['Status']}\n")

# Simple menu
while True:
    print("\n--- Employee Attendance Register ---")
    print("1. Mark Attendance")
    print("2. View Attendance")
    print("3. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        mark_attendance(emp_id, name)
    elif choice == "2":
        emp_id = input("Enter Employee ID to filter (leave blank for all): ")
        emp_id = emp_id if emp_id else None
        view_attendance(emp_id)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.")

