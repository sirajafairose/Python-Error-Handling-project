#JSON-Based Profile Storage App

import json
import os

FILENAME = "profiles.json"

def load_profiles():
    """Load profiles from JSON file."""
    if not os.path.exists(FILENAME):
        raise FileNotFoundError("⚠ profiles.json not found. Add a profile first.")
    
    with open(FILENAME, "r") as file:
        return json.load(file)

def save_profiles(profiles):
    """Save profiles to JSON file."""
    with open(FILENAME, "w") as file:
        json.dump(profiles, file, indent=4)

def add_profile(name, email, age, phone):
    try:
        profiles = load_profiles()
    except FileNotFoundError:
        profiles = {}
    
    profiles[email] = {"name": name, "age": age, "phone": phone}
    save_profiles(profiles)
    print(f"✅ Profile for {name} added/updated.")

def view_profiles():
    try:
        profiles = load_profiles()
    except FileNotFoundError as e:
        print(e)
        return
    
    if not profiles:
        print("No profiles available.")
        return
    
    print("\n--- Stored Profiles ---")
    for email, data in profiles.items():
        print(f"📧 Email: {email}")
        print(f"   👤 Name: {data['name']}")
        print(f"   🎂 Age: {data['age']}")
        print(f"   📱 Phone: {data['phone']}\n")

def update_profile(email, name=None, age=None, phone=None):
    try:
        profiles = load_profiles()
        if email not in profiles:
            raise KeyError(f"No profile found with email: {email}")
        
        if name: profiles[email]['name'] = name
        if age: profiles[email]['age'] = age
        if phone: profiles[email]['phone'] = phone
        
        save_profiles(profiles)
        print(f"✅ Profile updated for {email}")
    except (FileNotFoundError, KeyError) as e:
        print(e)

def delete_profile(email):
    try:
        profiles = load_profiles()
        if email not in profiles:
            raise KeyError(f"No profile found with email: {email}")
        
        removed = profiles.pop(email)
        save_profiles(profiles)
        print(f"🗑 Deleted profile of {removed['name']} ({email})")
    except (FileNotFoundError, KeyError) as e:
        print(e)

while True:
    print("\n--- JSON Profile Storage ---")
    print("1. Add Profile")
    print("2. View Profiles")
    print("3. Update Profile")
    print("4. Delete Profile")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter name: ")
        email = input("Enter email: ")
        age = input("Enter age: ")
        phone = input("Enter phone number: ")
        add_profile(name, email, age, phone)
    elif choice == "2":
        view_profiles()
    elif choice == "3":
        email = input("Enter email to update: ")
        name = input("Enter new name (leave blank to keep): ")
        age = input("Enter new age (leave blank to keep): ")
        phone = input("Enter new phone (leave blank to keep): ")
        update_profile(email, name or None, age or None, phone or None)
    elif choice == "4":
        email = input("Enter email to delete: ")
        delete_profile(email)
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
