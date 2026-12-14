
# Student Management System
# Using CSV File Handling

import csv
from pathlib import Path

FILE_PATH = Path(__file__).parent / "students.csv"

FIELDNAMES = ["Roll Number", "Name", "Marks"]


# Create CSV file if it does not exist
def initialize_file():

    if not FILE_PATH.exists():
        with open(FILE_PATH, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


# Read all student records
def get_students():

    try:
        with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except (FileNotFoundError, PermissionError, OSError) as error:
        print("Unable to read student records:", error)
        return None


# Save all student records
def save_students(students):

    try:
        with open(FILE_PATH, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(students)

        return True

    except OSError as error:
        print("Unable to save records:", error)
        return False


# Add student
def add_student():

    print("\n====== ADD STUDENT ======")

    roll = input("Enter Roll Number: ").strip()
    name = input("Enter Student Name: ").strip()

    if not roll or not name:
        print("Roll number and name cannot be empty!")
        return

    try:
        marks = float(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Please enter valid numeric marks!")
        return

    students = get_students()

    if students is None:
        return

    # Check duplicate roll number
    for student in students:
        if student["Roll Number"] == roll:
            print("Roll number already exists!")
            return

    new_student = {
        "Roll Number": roll,
        "Name": name,
        "Marks": marks
    }

    students.append(new_student)

    if save_students(students):
        print("Student added successfully!")


# Search student
def search_student():

    print("\n====== SEARCH STUDENT ======")

    roll = input("Enter Roll Number: ").strip()

    students = get_students()

    if students is None:
        return

    for student in students:

        if student["Roll Number"] == roll:
            print("\nStudent Found!")
            print("Roll Number:", student["Roll Number"])
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
            return

    print("Student not found!")


# Delete student
def delete_student():

    print("\n====== DELETE STUDENT ======")

    roll = input("Enter Roll Number: ").strip()

    students = get_students()

    if students is None:
        return

    updated_students = [
        student for student in students
        if student["Roll Number"] != roll
    ]

    if len(students) == len(updated_students):
        print("Student not found!")
        return

    if save_students(updated_students):
        print("Student deleted successfully!")


# Display all students
def display_students():

    print("\n====== ALL STUDENT RECORDS ======")

    students = get_students()

    if students is None:
        return

    if not students:
        print("No student records found!")
        return

    print("-" * 55)
    print(f"{'Roll No.':<15}{'Name':<20}{'Marks':<10}")
    print("-" * 55)

    for student in students:
        print(
            f"{student['Roll Number']:<15}"
            f"{student['Name']:<20}"
            f"{student['Marks']:<10}"
        )

    print("-" * 55)


# Main menu
def main():

    initialize_file()

    while True:

        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            search_student()

        elif choice == "3":
            delete_student()

        elif choice == "4":
            display_students()

        elif choice == "5":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please enter 1 to 5.")


if __name__ == "__main__":
    main()
