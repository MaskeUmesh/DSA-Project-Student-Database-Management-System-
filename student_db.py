students = {}

def add_student():
    """Adds a new student to the database."""
    student_id = input("Enter Student ID: ")
    if student_id in students:
        print("Error: Student ID already exists.")
        return
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    grade = input("Enter Student Grade: ")
    students[student_id] = {'name': name, 'age': age, 'grade': grade}
    print(f"Student {name} with ID {student_id} added successfully!")

def view_students():
    """Displays all students in the database."""
    if not students:
        print("No students in the database.")
        return
    print("\n--- All Students ---")
    for student_id, details in students.items():
        print(f"ID: {student_id}, Name: {details['name']}, Age: {details['age']}, Grade: {details['grade']}")

def search_student():
    """Searches for a student by their ID."""
    student_id = input("Enter Student ID to search: ")
    student = students.get(student_id)
    if student:
        print("\n--- Student Found ---")
        print(f"ID: {student_id}, Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}")
    else:
        print("Error: Student not found.")

def update_student():
    """Updates an existing student's information using a sub-menu."""
    student_id = input("Enter Student ID to update: ")

    if student_id not in students:
        print("Error: Student not found.")
        return

    while True:
        print("\nWhat would you like to update?")
        print(f"1. Name:  {students[student_id]['name']}")
        print(f"2. Age:   {students[student_id]['age']}")
        print(f"3. Grade: {students[student_id]['grade']}")
        print("4. Back to Main Menu")
        
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            new_name = input("Enter the new name: ")
            if new_name:
                students[student_id]['name'] = new_name
                print("Name updated successfully!")
        elif choice == '2':
            new_age = int(input("Enter the new age: "))
            if new_age:
                students[student_id]['age'] = new_age
                print("Age updated successfully!")
        elif choice == '3':
            new_grade = input("Enter the new grade: ")
            if new_grade:
                students[student_id]['grade'] = new_grade
                print("Grade updated successfully!")
        elif choice == '4':
            print("Returning to main menu.")
            break 
        else:
            print("Invalid choice. Please try again.")

def delete_student():
    """Deletes a student from the database."""
    student_id = input("Enter Student ID to delete: ")
    if student_id in students:
        del students[student_id]
        print(f"Student with ID {student_id} deleted successfully!")
    else:
        print("Error: Student not found.")

while True:
    print("\n--- Student Database Management System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search for a Student")
    print("4. Update Student Information")
    print("5. Delete a Student")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        update_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print("Thank you for using the Student Database Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")