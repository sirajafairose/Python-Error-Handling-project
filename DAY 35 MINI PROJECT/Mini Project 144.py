#File Explorer with Metadata Viewer

import os
from datetime import datetime

def list_files_with_metadata(folder_path):
    """List files with size, creation, and modification date."""
    if not os.path.exists(folder_path):
        print("❌ Folder does not exist.")
        return []

    files_data = []
    for item in os.listdir(folder_path):
        full_path = os.path.join(folder_path, item)
        if os.path.isfile(full_path):
            size = os.path.getsize(full_path)
            ctime = os.path.getctime(full_path)
            mtime = os.path.getmtime(full_path)
            files_data.append({
                "name": item,
                "size": size,
                "created": datetime.fromtimestamp(ctime).strftime("%Y-%m-%d %H:%M:%S"),
                "modified": datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M:%S")
            })
    return files_data

def display_files(files_data):
    """Display file metadata nicely."""
    if not files_data:
        print("No files found.")
        return
    print("\n--- File Metadata ---")
    for f in files_data:
        print(f"Name: {f['name']}")
        print(f"  Size: {f['size']} bytes")
        print(f"  Created: {f['created']}")
        print(f"  Modified: {f['modified']}\n")

def export_report(files_data, report_file="file_report.txt"):
    """Export metadata to a text file."""
    with open(report_file, "w", encoding="utf-8") as f:
        for file in files_data:
            f.write(f"Name: {file['name']}\n")
            f.write(f"  Size: {file['size']} bytes\n")
            f.write(f"  Created: {file['created']}\n")
            f.write(f"  Modified: {file['modified']}\n\n")
    print(f"✅ Report saved to {report_file}")

# Main program
if __name__ == "__main__":
    folder = input("Enter folder path: ")
    files = list_files_with_metadata(folder)
    display_files(files)
    
    save = input("Do you want to export the report? (y/n): ").lower()
    if save == "y":
        export_report(files)
