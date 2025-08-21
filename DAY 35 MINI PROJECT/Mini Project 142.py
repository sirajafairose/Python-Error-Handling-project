#System Log Tracker

import os
from datetime import datetime

LOG_FOLDER = "logs"
MAX_ENTRIES = 10

# Ensure logs folder exists
os.makedirs(LOG_FOLDER, exist_ok=True)

def get_log_filename():
    """Get today's log filename with rotation if more than MAX_ENTRIES."""
    today = datetime.now().strftime("%Y-%m-%d")
    index = 0
    while True:
        if index == 0:
            filename = f"{today}.txt"
        else:
            filename = f"{today}_{index}.txt"
        filepath = os.path.join(LOG_FOLDER, filename)
        # Check number of lines in the file
        if not os.path.exists(filepath):
            return filepath
        with open(filepath, "r", encoding="utf-8") as file:
            lines = file.readlines()
            if len(lines) < MAX_ENTRIES:
                return filepath
        index += 1

def log_event(event):
    """Write a log entry with timestamp."""
    filepath = get_log_filename()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filepath, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {event}\n")
    print(f"Logged: {event} → {os.path.basename(filepath)}")

# Example function to track
def my_function():
    print("Function is running...")
    log_event("my_function executed")

# Example usage
if __name__ == "__main__":
    for _ in range(25):  # simulate multiple runs
        my_function()
