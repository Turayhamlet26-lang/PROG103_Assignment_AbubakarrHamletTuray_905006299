# Student Record Management System
# PROG103 Assignment

students = []  # List to store students


def add_student():
    """Add a new student"""
    name = input("Enter name: ")
    marks = float(input("Enter marks: "))

    if marks >= 50:
        grade = "Pass"
    else:
        grade = "Fail"

    students.append([name, marks, grade])
    print("Student added!")


def show_students():
    """Show all students"""
    print("Name\t\tMarks\tGrade")
    print("-" * 30)

    for student in students:
        print(f"{student[0]}\t\t{student[1]}\t{student[2]}")


# Main program
while True:
    print("\n1. Add Student")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_students()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Wrong choice!")