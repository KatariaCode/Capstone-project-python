# Student Marks Management System

students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = []

    for i in range(3):
        mark = float(input(f"Enter marks for subject {i + 1}: "))
        marks.append(mark)

    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }
    students.append(student)
    print("Student added successfully.\n")

def show_students():
    if not students:
        print("No student records found.\n")
        return

    for student in students:
        total = sum(student["marks"])
        average = total / len(student["marks"])
        result = "Pass" if all(mark >= 40 for mark in student["marks"]) else "Fail"

        print("Name:", student["name"])
        print("Roll Number:", student["roll"])
        print("Marks:", student["marks"])
        print("Total:", total)
        print("Average:", round(average, 2))
        print("Result:", result)
        print("-" * 25)

def search_student():
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("Record found:")
            print("Name:", student["name"])
            print("Marks:", student["marks"])
            return

    print("Student not found.\n")

while True:
    print("STUDENT MARKS MANAGEMENT SYSTEM")
    print("1. Add student")
    print("2. Show all students")
    print("3. Search student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Program closed.")
        break
    else:
        print("Invalid choice. Please try again.\n")
