students = []


def add_student():
    name = input("Enter your name: ")
    roll_no = input("Enter your roll number: ")
    branch = input("Enter your branch: ")
    gpa = float(input("Enter your GPA: "))

    student = {
        "name": name,
        "roll_no": roll_no,
        "branch": branch,
        "gpa": gpa
    }

    students.append(student)

    def view_students():
     if len(students) == 0:
        print("\nNo students found.\n")
     else:
        print("\n========== STUDENT LIST ==========\n")

        for student in students:
            print(f"Name     : {student['name']}")
            print(f"Roll No  : {student['roll_no']}")
            print(f"Branch   : {student['branch']}")
            print(f"GPA      : {student['gpa']}")
            print("-" * 30)


def search_student():
     if len(students) == 0:
        print("\nNo students found.\n")
        return

roll = input("Enter Roll Number to search: ")

found = False

    for student in students:
        if student["roll_no"] == roll:
            print("\n===== STUDENT FOUND =====\n")
            print(f"Name     : {student['name']}")
            print(f"Roll No  : {student['roll_no']}")
            print(f"Branch   : {student['branch']}")
            print(f"GPA      : {student['gpa']}")
            print("-" * 30)

            found = True
            break

    if found == False:
        print("\n Student not found.\n")

    def update_student():
     if len(students) == 0:
        print("\nNo students found.\n")
        return

    roll = input("Enter Roll Number to Update: ")

    found = False

    for student in students:
         if student["roll_no"] == roll:

            student["name"] = input("Enter New Name: ")
            student["branch"] = input("Enter New Branch: ")
            student["gpa"] = float(input("Enter New GPA: "))

            print("\n Student Updated Successfully!\n")

            found = True
            break

    if found == False:
        print("\n Student Not Found.\n")

    def delete_student():
     if len(students) == 0:
        print("\nNo students found.\n")
        return

    roll = input("Enter Roll Number to Delete: ")

    found = False

    for student in students:
         if student["roll_no"] == roll:
            students.remove(student)

            print("\n Student Deleted Successfully!\n")

            found = True
            break

    if found == False:
        print("\n Student Not Found.\n")