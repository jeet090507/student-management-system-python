"""Beginner-friendly Student Management System using core Python concepts."""

import json

DATA_FILE = "students.json"


def load_students():
    """Read student records from the JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            students = json.load(file)
            if isinstance(students, list):
                return students
            print("Warning: The data file has an unexpected format. Starting with an empty list.")
            return []
    except FileNotFoundError:
        save_students([])
        return []
    except json.JSONDecodeError:
        print("Warning: The data file is empty or damaged. Starting with an empty list.")
        return []
    except OSError as error:
        print("Could not read the data file:", error)
        return []


def save_students(students):
    """Save all student records to the JSON file."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
        return True
    except OSError as error:
        print("Could not save the data:", error)
        return False


def find_student(students, student_id):
    """Return the student with the matching ID, or None if not found."""
    for student in students:
        if student["id"] == student_id:
            return student
    return None


def add_student(students):
    print("\n--- Add Student ---")
    student_id = input("Enter student ID: ").strip()

    if student_id == "":
        print("Student ID cannot be empty.")
        return
    if find_student(students, student_id) is not None:
        print("This student ID already exists.")
        return

    name = input("Enter student name: ").strip()
    course = input("Enter course name: ").strip()

    if name == "" or course == "":
        print("Name and course cannot be empty.")
        return

    try:
        age = int(input("Enter age: "))
        if age <= 0:
            print("Age must be greater than zero.")
            return
    except ValueError:
        print("Please enter age as a whole number.")
        return

    student = {"id": student_id, "name": name, "age": age, "course": course}
    students.append(student)

    if save_students(students):
        print("Student added successfully!")


def view_students(students):
    print("\n--- Student Records ---")
    if len(students) == 0:
        print("No student records found.")
        return

    print("{:<12} {:<22} {:<8} {:<20}".format("ID", "NAME", "AGE", "COURSE"))
    print("-" * 64)
    for student in students:
        print("{:<12} {:<22} {:<8} {:<20}".format(
            student["id"], student["name"], student["age"], student["course"]
        ))


def search_student(students):
    print("\n--- Search Student ---")
    student_id = input("Enter student ID to search: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
    else:
        print("ID:     ", student["id"])
        print("Name:   ", student["name"])
        print("Age:    ", student["age"])
        print("Course: ", student["course"])


def update_student(students):
    print("\n--- Update Student ---")
    student_id = input("Enter student ID to update: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    new_name = input("Name (" + student["name"] + "): ").strip()
    new_course = input("Course (" + student["course"] + "): ").strip()
    new_age = input("Age (" + str(student["age"]) + "): ").strip()

    if new_name != "":
        student["name"] = new_name
    if new_course != "":
        student["course"] = new_course
    if new_age != "":
        try:
            age_value = int(new_age)
            if age_value <= 0:
                print("Age must be greater than zero. Age was not changed.")
            else:
                student["age"] = age_value
        except ValueError:
            print("Invalid age. Age was not changed.")

    if save_students(students):
        print("Student record updated!")


def delete_student(students):
    print("\n--- Delete Student ---")
    student_id = input("Enter student ID to delete: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    confirmation = input("Delete " + student["name"] + "? (y/n): ").strip().lower()
    if confirmation == "y":
        students.remove(student)
        if save_students(students):
            print("Student deleted successfully!")
    else:
        print("Delete cancelled.")


def show_menu():
    print("\n====================================")
    print("       STUDENT MANAGEMENT SYSTEM")
    print("====================================")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("0. Exit")
    print("====================================")


def main():
    students = load_students()

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "0":
            print("Thank you for using the Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a number from 0 to 5.")


if __name__ == "__main__":
    main()
