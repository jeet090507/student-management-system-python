# Student Management System (Python Basics Project)

A beginner-friendly, menu-driven Python project for maintaining student records. It runs in the terminal and stores data in `students.json`, so records remain available after closing the program.

## Features

1. Add a student
2. View all students
3. Search by student ID
4. Update a student record
5. Delete a student record
6. Save records automatically in a local JSON file

## Requirements

- Python 3.8 or newer
- No external packages are required

## How to run

1. Extract the ZIP file.
2. Open the extracted folder in VS Code or Command Prompt.
3. Open the terminal in that folder.
4. Run:

   ```bash
   python main.py
   ```

   On some Windows systems, use `py main.py` instead.

You can also double-click `run.bat` on Windows.

## How the project works

The program displays a menu and asks the user to choose an operation. Student records are stored as dictionaries inside a list. The list is loaded from `students.json` when the program starts and saved whenever a record is added, updated, or deleted.

## Example student record

```python
{
    "id": "S101",
    "name": "Aarav Patel",
    "age": 20,
    "course": "BCA"
}
```

## Files

- `main.py` — complete Python source code
- `students.json` — local data file (starts empty)
- `concepts.md` — core Python concepts used in this project
- `run.bat` — Windows helper to start the program
