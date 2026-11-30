import json
import os

FILE_NAME = "students.json"

# Load student records
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not read student data.")
            return []
    return []


# Save student records
def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


# Add Student
def add_student():
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ").strip()

    # Check duplicate ID
    for student in students:
        if student["id"] == student_id:
            print("Error: Student ID already exists!")
            return

    # Check empty name
    name = input("Enter Student Name: ").strip()

    if not name:
        print("Error: Name cannot be empty!")
        return

    # Check empty department
    department = input("Enter Department: ").strip()

    if not department:
        print("Error: Department cannot be empty!")
        return

    students.append({
        "id": student_id,
        "name": name,
        "department": department
    })

    save_students()

    print("Student added successfully!")



# View Students
def view_students():
    if not students:
        print("No student records found.")
        return

    print("\n--- STUDENT DETAILS ---")

    for student in students:
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Department:", student["department"])
        print("----------------------")


# Search Student
def search_student():
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("Student Found!")
            print("Name:", student["name"])
            print("Department:", student["department"])
            return

    print("Student not found!")


# Update Student
def update_student():
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            student["name"] = input("Enter New Name: ")
            student["department"] = input("Enter New Department: ")

            save_students()
            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete Student
def delete_student():
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice!")