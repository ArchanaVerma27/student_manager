students = {}

def add_student():
    name = input("Enter student name: ")
    marks = input("Enter marks: ")
    students[name] = marks
    print("Student added successfully")

def view_students():
    print("\nStudent Records")
    for name, marks in students.items():
        print(name, "-", marks)

while True:
    print("\n1.Add Student  2.View Students  3.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    else:
        print("Invalid choice")