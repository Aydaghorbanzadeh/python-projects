students = {}

while True:
    print("\n----- Student Management -----")
    print("1. Add student")
    print("2. Show students")
    print("3. Calculate average")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = float(input("Enter student grade: "))

        students[name] = grade

        print("Student added successfully")

    elif choice == "2":
        for name, grade in students.items():
            print(name, ":", grade)

    elif choice == "3":
        if len(students) == 0:
            print("No students available")
        else:
            average = sum(students.values()) / len(students)
            print("Average grade:", average)

    elif choice == "4":
        break

    else:
        print("Invalid choice")