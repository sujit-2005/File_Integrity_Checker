# File_Integrity_Checker
A tool which can monitor any user-specified directory for integrity, making it flexible for real-world use cases.

# 🔐 File Integrity Checker

A simple cybersecurity tool that monitors file integrity by generating and comparing SHA-256 hashes.

---

## 🎯 Objective

To detect unauthorized changes in files using cryptographic hashing techniques.

---

## 📌 Features

* Detects file modifications
* Detects file deletions
* Detects newly added files
* Uses secure SHA-256 hashing
* Simple command-line interface

---

## 🛠️ Tech Stack

* Python
* hashlib
* JSON

---

## 📂 Project Structure

```id="nziu75"
file-integrity-checker/
│
├── main.py
├── baseline.json
├── files/
└── README.md
```

---

## ▶️ How to Run

1. Clone the repository:

```id="rn1zlh"
git clone https://github.com/sujit-2005/File_Integrity_Checker.git
cd File_integrity_Checker
```

2. Run the program:

```id="hxw812"
python main.py
```

---

## 📖 Step-by-Step Usage Guide

> ⚠️ **Note:** The following steps are intended for testing and demonstrating how the File Integrity Checker works in detecting unauthorized changes to files.

Follow these steps to test and use the File Integrity Checker:

### 🔹 Step 1: Prepare Files

* Navigate to the `files/` folder inside the project
* Create one or more files (e.g., `test.txt`, `sample.pdf`)
* Add some content to these files and save them

---

### 🔹 Step 2: Run the Program

Open Command Prompt (or terminal) in the project folder and run:

```id="6hxigt"
python main.py
```

---

### 🔹 Step 3: Create Baseline

* Select option `1` (Create Baseline)
* This stores the current state (hash values) of all files

✅ At this point, your files are considered **original/unchanged**

---

### 🔹 Step 4: Modify Files

Now make changes such as:

* Edit file content (e.g., modify text in `.txt`)
* Add a new file inside `files/`
* Delete an existing file

---

### 🔹 Step 5: Check Integrity

* Run the program again:

```id="3wijok"
python main.py
```

* Select option `2` (Check Files)

---

### 🔹 Step 6: Observe Results

The tool will display:

* `[OK]` → No change detected
* `[MODIFIED]` → File content changed
* `[DELETED]` → File removed
* `[NEW]` → New file added

---

### 🧠 Example Output

```id="xkrv1n"
--- Scan at 2026-03-23 10:30:00 ---

[OK] files/test.txt
[MODIFIED] files/sample.txt
[DELETED] files/old.txt
[NEW] files/newfile.txt
```

---

### ⚠️ Important Notes

* Always create a baseline **before checking integrity**
* If you recreate the baseline after modifying files, changes will not be detected
* The tool works for all file types (text, PDF, images, etc.)

---

## 🧠 How It Works

* Generates SHA-256 hash for each file
* Stores hashes in a baseline file (`baseline.json`)
* Recalculates hashes during checking
* Compares old and new hashes
* Reports any detected changes

---

## 📁 Using a Custom Folder Path

Instead of monitoring only the default `files/` directory, this tool can be configured to monitor any folder on your system.

### 🔧 How to Enable Custom Folder Monitoring

Modify the code by replacing the default folder path:

```python id="hkuf8f"
FOLDER = "files"
```

with:

```python id="ijgd7e"
FOLDER = input("Enter folder path to monitor: ")
```

This allows you to enter any directory path at runtime.

---

### 📌 Example Paths

* Windows:

```text id="16muwj"
C:\Users\YourName\Documents
```

* Alternative format:

```text id="89qo79"
C:/Users/YourName/Documents
```

---

### ⚠️ Important Precautions

* Always use the **same folder** for both:

  * Creating the baseline
  * Checking file integrity

* If you change the folder after creating a baseline, the results may be incorrect

* The baseline (`baseline.json`) is tied to a specific folder's file structure and contents

---

### 🧠 Recommendation

For accurate results:

* Create a baseline for a folder
* Perform changes in the same folder
* Run integrity check on that same folder only

---

### 🚀 Benefit

This feature makes the tool more flexible and suitable for real-world use, allowing users to monitor important directories such as Documents, Projects, or System files.

---

## 🚀 Future Improvements

* Real-time monitoring
* Logging system
* GUI interface

---

## 👨‍💻 Author

Sujit
