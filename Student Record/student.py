"""Student records management system that allows users to add, view, and search for student records."""

Student_records = []

while True:
    print("===Student Records Management System===")
    print("1 : Add Student Record")
    print("2 : View Student Records")
    print("3 : Search Student Record")
    print("4 : Exit")

    choice = int(input("Enter your choice:"))
    if choice == 1:
        name = input("Enter student name:")
        age = int(input("Enter student age:"))
        student = {
            "name": name,
            "age": age
    }
        Student_records.append(student)
        print("Student record added successfully!")

    elif choice  == 2:
        if len(Student_records) == 0:
            print("No student records found.")
        else:
            for student in Student_records:
                print("Name:",student["name"])
                print("Age:",student["age"])
                print("VIEW DATA")
    
    elif choice == 3:
        search_name = input("Enter student name to search:")
        found = False
        for student in Student_records:
            if student["name"] == search_name:
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("SEARCH DATA")
                found = True
        if not found:
            print("Student record not found.")
    elif choice == 4:
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")  

