import hashlib
import os
import json
from datetime import datetime

FOLDER = "files"
BASELINE_FILE = "baseline.json"

# Generate hash
def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):
                sha256.update(chunk)
        return sha256.hexdigest()
    except:
        return None


# Create baseline
def create_baseline():
    data = {}

    for file in os.listdir(FOLDER):
        path = os.path.join(FOLDER, file)
        if os.path.isfile(path):
            data[path] = calculate_hash(path)

    with open(BASELINE_FILE, "w") as f:
        json.dump(data, f, indent=4)

    print("\n✔️ Baseline created successfully!")


# Check integrity
def check_files():
    try:
        with open(BASELINE_FILE, "r") as f:
            old_data = json.load(f)
    except:
        print("⚠️ No baseline found. Create one first.")
        return

    print(f"\n--- Scan at {datetime.now()} ---")

    # Current state
    current_data = {}
    for file in os.listdir(FOLDER):
        path = os.path.join(FOLDER, file)
        if os.path.isfile(path):
            current_data[path] = calculate_hash(path)

    # Check modified & unchanged
    for path, old_hash in old_data.items():
        new_hash = current_data.get(path)

        if new_hash is None:
            print(f"[❌ DELETED] {path}")

        elif old_hash != new_hash:
            print(f"[⚠️ MODIFIED] {path}")

        else:
            print(f"[✅ OK] {path}")

    # Check new files
    for path in current_data:
        if path not in old_data:
            print(f"[🆕 New] {path}")


# Menu
def main():
    while True:
        print("\n1. Create Baseline")
        print("2. Check Files")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            create_baseline()
        elif choice == "2":
            check_files()
        elif choice == "3":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()