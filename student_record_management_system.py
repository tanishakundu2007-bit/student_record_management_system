#Project Overview:
'''
Develop a menu driven Python program to manage student academic information during a single program session.
Main features of the program include:
1.Add student records.
2.View student records.
3. Search,Update  and delete student records.
4.Display all student records.
5.Find highest and lowest marks in each subject.
6.Department wise student listing
7.Class wise performance analysis.

Concepts used to do this project:
1.Dictionary to store student records.
2.List to store subject marks.
3.Functions to organize the program.
4.if-elif-else statements for grade calculation.
5.While loop to display menu until user wants to exit.
6.max() and min() functions to find highest and lowest marks.
7.sum() function to calculate total marks.
8.for loop to process student records.
'''
 
 



students = {}

# Calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# Add student
def add_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Roll number already exists!")
        return

    name = input("Enter Name: ")
    department = input("Enter Department: ")
    semester = input("Enter Semester: ")

    n = int(input("Enter number of subjects: "))

    if n <= 0:
        print("Number of subjects must be positive!")
        return

    marks = {}

    for i in range(n):
        subject = input("Enter Subject Name: ")

        if subject in marks:
            print("Subject already entered!")
            return

        mark = float(input("Enter Marks out of 100: "))

        if mark < 0 or mark > 100:
            print("Invalid marks!")
            return

        marks[subject] = mark

    total = sum(marks.values())
    average = total / n
    percentage = (total / (n * 100)) * 100
    grade = calculate_grade(percentage)

    students[roll] = {
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade
    }

    print("Student added successfully!")


# Display student
def display_student(roll):
    s = students[roll]

    print("\n----- STUDENT DETAILS -----")
    print("Roll Number:", roll)
    print("Name:", s["name"])
    print("Department:", s["department"])
    print("Semester:", s["semester"])

    print("\nSubject-wise Marks:")

    for subject, mark in s["marks"].items():
        print(subject, ":", mark)

    print("Total Marks:", s["total"])
    print("Average:", round(s["average"], 2))
    print("Percentage:", round(s["percentage"], 2), "%")
    print("Grade:", s["grade"])


# Search student
def search_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        display_student(roll)
    else:
        print("Student not found!")


# Update student
def update_student():
    roll = input("Enter Roll Number to update: ")

    if roll not in students:
        print("Student not found!")
        return

    s = students[roll]

    print("1. Update Name")
    print("2. Update Department")
    print("3. Update Semester")
    print("4. Update Subject Marks")

    choice = input("Enter choice: ")

    if choice == "1":
        s["name"] = input("Enter new name: ")

    elif choice == "2":
        s["department"] = input("Enter new department: ")

    elif choice == "3":
        s["semester"] = input("Enter new semester: ")

    elif choice == "4":
        subject = input("Enter Subject Name: ")

        if subject in s["marks"]:
            mark = float(input("Enter new marks: "))

            if 0 <= mark <= 100:
                s["marks"][subject] = mark

                # Recalculate results
                total = sum(s["marks"].values())
                n = len(s["marks"])

                s["total"] = total
                s["average"] = total / n
                s["percentage"] = total / (n * 100) * 100
                s["grade"] = calculate_grade(s["percentage"])

            else:
                print("Invalid marks!")
                return
        else:
            print("Subject not found!")
            return

    else:
        print("Invalid choice!")
        return

    print("Record updated successfully!")


# Delete student
def delete_student():
    roll = input("Enter Roll Number to delete: ")

    if roll in students:
        del students[roll]
        print("Record deleted successfully!")
    else:
        print("Student not found!")


# Display all students
def display_all():
    if not students:
        print("No records available!")
        return

    for roll in students:
        display_student(roll)


# Highest and lowest percentage
def highest_lowest():
    if not students:
        print("No records available!")
        return

    highest = max(students, key=lambda x: students[x]["percentage"])
    lowest = min(students, key=lambda x: students[x]["percentage"])

    print("\nHighest Percentage:")
    display_student(highest)

    print("\nLowest Percentage:")
    display_student(lowest)


# Department-wise display
def department_wise():
    dept = input("Enter Department: ")

    found = False

    for roll, s in students.items():
        if s["department"].lower() == dept.lower():
            display_student(roll)
            found = True

    if not found:
        print("No students found!")


# Class performance summary
def class_summary():
    if not students:
        print("No records available!")
        return

    percentages = [
        s["percentage"] for s in students.values()
    ]

    passed = sum(1 for p in percentages if p >= 50)
    failed = len(students) - passed

    print("\n----- CLASS PERFORMANCE -----")
    print("Total Students:", len(students))
    print("Class Average:", round(sum(percentages) / len(percentages), 2), "%")
    print("Highest Percentage:", max(percentages), "%")
    print("Lowest Percentage:", min(percentages), "%")
    print("Passed Students:", passed)
    print("Failed Students:", failed)


# Main menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Display All Students")
    print("6. Highest and Lowest Percentage")
    print("7. Department-wise Students")
    print("8. Class Performance Summary")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        display_all()

    elif choice == "6":
        highest_lowest()

    elif choice == "7":
        department_wise()

    elif choice == "8":
        class_summary()

    elif choice == "9":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")




