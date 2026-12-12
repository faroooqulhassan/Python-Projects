import json
students = []
FILE_NAME = "students.json"
# Load Students from File
def load_students():
    global students
    try:
        with open(FILE_NAME, "r") as f:
            students = json.load(f)

    except FileNotFoundError:
        students = []

    except json.JSONDecodeError:
        students = []
# Save Students to File
def save_students():
    with open(FILE_NAME, "w") as f:
        json.dump(students, f, indent=4)
# Add Student
def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be empty.")
        return
    try:
        roll_number = int(input("Enter student roll number: "))
        if any(student["roll_number"] == roll_number for student in students):
            print("Roll number already exists.")
            return
        marks = float(input("Enter student marks (0-100): "))
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return
    student = {
        "name": name,
        "roll_number": roll_number,
        "marks": marks
    }
    students.append(student)
    save_students()
    print("Student added successfully!")
# View Students
def view_students():
    if not students:
        print("No student records available.")
        return
    print("\n===== STUDENT RECORDS =====")
    for student in students:
        print("----------------------")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Marks:", student["marks"])
# Find Student
def find_student():
    try:
        roll_number = int(input("Enter student roll number: "))
    except ValueError:
        print("Invalid roll number.")
        return None
    for student in students:
        if student["roll_number"] == roll_number:
            return student
    print("Student not found.")
    return None
# Search Student
def search_student():
    student = find_student()
    if student is not None:
        print("\n===== STUDENT FOUND =====")
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Marks:", student["marks"])
# Update Student
def update_student():
    student = find_student()
    if student is None:
        return
    try:
        new_name = input("Enter new student name: ").strip()
        if not new_name:
            print("Name cannot be empty.")
            return
        new_roll_number = int(input("Enter new roll number: "))
        if any(
            s["roll_number"] == new_roll_number and s is not student
            for s in students
        ):
            print("Roll number already exists.")
            return
        new_marks = float(input("Enter new marks (0-100): "))
        if not 0 <= new_marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Invalid input. Student not updated.")
        return
    student["name"] = new_name
    student["roll_number"] = new_roll_number
    student["marks"] = new_marks
    save_students()
    print("Student updated successfully!")
# Delete Student
def delete_student():
    student = find_student()
    if student is None:
        return
    print("Student:", student["name"])
    confirm = input("Are you sure you want to delete? (yes/no): ").lower()
    if confirm == "yes":
        students.remove(student)
        save_students()
        print("Student deleted successfully.")
    else:
        print("Deletion cancelled.")
# Calculate Average Marks
def calculate_average_marks():
    if not students:
        print("No student records available.")
        return
    average = sum(student["marks"] for student in students) / len(students)
    print("Average Marks:", average)
# Main Menu
def main():
    load_students()
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Calculate Average Marks")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")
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
            calculate_average_marks()
        elif choice == "7":
            print("Exiting Student Management System.")
            break
        else:
            print("Invalid choice. Enter 1-7.")
if __name__ == "__main__":
    main()
