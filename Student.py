# Empty list to store student records
students = []

while True:
    # Display menu
    print("\n<--- Student Management System --->")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    # Take user choice
    choice = input("Enter your choice: ")

    # Add student
    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        students.append({"Name": name, "Roll": roll})
        print("Student Added Successfully!")

    # View all students
    elif choice == "2":
        if len(students) == 0:
            print("No Students Found!")
        else:
            print("\nStudent Records:")
            for student in students:
                print(f"Name: {student['Name']}, Roll: {student['Roll']}")

    # Search student by roll number
    elif choice == "3":
        roll = input("Enter Roll Number to Search: ")
        found = False

        for student in students:
            if student["Roll"] == roll:
                print(f"Name: {student['Name']}, Roll: {student['Roll']}")
                found = True
                break

        if not found:
            print("Student Not Found!")

    # Delete student by roll number
    elif choice == "4":
        roll = input("Enter Roll Number to Delete: ")

        for student in students:
            if student["Roll"] == roll:
                students.remove(student)
                print("Student Deleted Successfully!")
                break
        else:
            print("Student Not Found!")

    # Exit program
    elif choice == "5":
        print("Thank You!")
        break

    # Invalid choice
    else:
        print("Invalid Choice!")
        
        