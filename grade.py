# Student Grades Program

# Dictionary to store student names and their grades
students = {}

while True:
    print("\nChoose an option:")
    print("1. Add a new student and grade")
    print("2. Update an existing student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        name = input("Enter student name: ")
        grade = input("Enter student grade: ")
        students[name] = grade
        print(f"{name} has been added with grade {grade}.")

    elif choice == "2":
        name = input("Enter the student name to update: ")
        if name in students:
            grade = input("Enter the new grade: ")
            students[name] = grade
            print(f"Grade of {name} has been updated to {grade}.")
        else:
            print(f"{name} not found in the records.")

    elif choice == "3":
        print("\n--- Student Grades ---")
        if not students:
            print("No students added yet.")
        else:
            for name, grade in students.items():
                print(f"{name}: {grade}")

    elif choice == "4":
        print("Exiting the program...")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 4.")
