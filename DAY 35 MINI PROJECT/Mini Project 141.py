#File Backup Utility

import os

def backup_file(source_file):
    try:
        if not os.path.exists(source_file):
            raise FileNotFoundError(f"Source file not found: {source_file}")

        base, ext = os.path.splitext(source_file)
        backup_file = f"{base}_backup{ext}"

        if os.path.exists(backup_file):
            print(f"⚠ Backup already exists: {backup_file}")
            return

        # Open with utf-8 encoding
        with open(source_file, "r", encoding="utf-8") as src:
            content = src.read()

        with open(backup_file, "w", encoding="utf-8") as dest:
            dest.write(content)

        print(f"✅ Backup created: {backup_file}")

    except FileNotFoundError as e:
        print(e)
    except PermissionError:
        print("❌ Permission denied.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

# Example usage
source = input("Enter source filename: ")
backup_file(source)

