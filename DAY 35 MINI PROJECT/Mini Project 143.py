#Simple Text-Based Diary App

import os
from datetime import date

DIARY_FOLDER = "diary"
os.makedirs(DIARY_FOLDER, exist_ok=True)

def get_filename(entry_date=None):
    """Return filename for the diary entry."""
    if entry_date is None:
        entry_date = date.today()
    filename = entry_date.strftime("%Y-%m-%d") + ".txt"
    return os.path.join(DIARY_FOLDER, filename)

def write_entry():
    """Write a new diary entry for today."""
    filename = get_filename()
    note = input("Write your diary entry:\n")
    try:
        with open(filename, "a", encoding="utf-8") as file:
            file.write(note + "\n")
        print(f"✅ Entry saved to {filename}")
    except Exception as e:
        print(f"❌ Error saving entry: {e}")

def view_entry():
    """View diary entry for a specific date."""
    date_str = input("Enter date to view (YYYY-MM-DD): ")
    try:
        entry_date = date.fromisoformat(date_str)
        filename = get_filename(entry_date)
        if not os.path.exists(filename):
            print("No entry found for this date.")
            return
        with open(filename, "r", encoding="utf-8") as file:
            print(f"\n--- Diary Entry {date_str} ---")
            print(file.read())
    except ValueError:
        print("❌ Invalid date format.")
    except Exception as e:
        print(f"❌ Error reading entry: {e}")

def edit_entry():
    """Edit diary entry for a specific date."""
    date_str = input("Enter date to edit (YYYY-MM-DD): ")
    try:
        entry_date = date.fromisoformat(date_str)
        filename = get_filename(entry_date)
        if not os.path.exists(filename):
            print("No entry found for this date.")
            return
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
        print(f"\n--- Current Entry ({date_str}) ---")
        print(content)
        new_content = input("\nEnter new content (will overwrite old entry):\n")
        with open(filename, "w", encoding="utf-8") as file:
            file.write(new_content + "\n")
        print(f"✅ Entry updated for {date_str}")
    except ValueError:
        print("❌ Invalid date format.")
    except Exception as e:
        print(f"❌ Error editing entry: {e}")

# Simple menu
while True:
    print("\n--- Diary App ---")
    print("1. Write Today's Entry")
    print("2. View Entry")
    print("3. Edit Entry")
    print("4. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        write_entry()
    elif choice == "2":
        view_entry()
    elif choice == "3":
        edit_entry()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
