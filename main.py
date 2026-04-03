import os
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

# Folder path
folder_path = "C:/Users/Dell/Desktop/file_organizer_tool"

# File type mapping
file_types = {
    "Images": [".jpg", ".png", ".jpeg"],
    "PDFs": [".pdf"],
    "Excel": [".xlsx", ".xls"],
    "Text": [".txt"],
    "Others": []
}

seen_files = set()

class FileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        
        file_path = event.src_path
        file = os.path.basename(file_path)

        print(f"\nNew file detected: {file}")

        # Get extension
        _, ext = os.path.splitext(file)

        # Base name for duplicate check
        base_name = file.split("(")[0].strip()

        # Duplicate check
        if base_name in seen_files:
            os.remove(file_path)
            print(f"Deleted duplicate: {file}")
            return
        else:
            seen_files.add(base_name)

        moved = False

        # Move file
        for folder, extensions in file_types.items():
            if ext.lower() in extensions:
                dest_folder = os.path.join(folder_path, folder)

                if not os.path.exists(dest_folder):
                    os.makedirs(dest_folder)

                shutil.move(file_path, os.path.join(dest_folder, file))
                print(f"Moved {file} → {folder}")
                moved = True
                break

        # Others
        if not moved:
            dest_folder = os.path.join(folder_path, "Others")

            if not os.path.exists(dest_folder):
                os.makedirs(dest_folder)

            shutil.move(file_path, os.path.join(dest_folder, file))
            print(f"Moved {file} → Others")

# Observer setup
event_handler = FileHandler()
observer = Observer()
observer.schedule(event_handler, folder_path, recursive=False)

print("🚀 Watching folder... (Press CTRL+C to stop)")
observer.start()

try:
    while True:
        time.sleep(2)
except KeyboardInterrupt:
    observer.stop()

observer.join()