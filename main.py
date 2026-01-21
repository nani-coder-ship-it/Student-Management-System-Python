from database import create_table,add_student,view_students,update_student,delete_student

def menu():
    print("\nWelcome to Student Management System")
    print("\n******Student Management System *****")
    print("1. Add Student")
    print("2. View Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("3. Exit")
def main():
    create_table()
    while True:
        menu()
        choice=input("Enter your choice:")
        if choice == "1":
            name=input("Enter the student name")
            age=int(input("Enter the student age"))
            department=input("Enter the department")
            add_student(name,age,department)
            print("Student added Successfully")
        elif choice == "2":
            students = view_students()
            if not students:
                print("Students not found")
            else:
                print("\nID | Name | Age | Department")
                print("_" * 30)
                for student in students:
                    print(f"{student[0]} | {student[1]} | {student[2]} | {student[3]}")
        elif choice == "3":
            try:
                student_id = int(input("Enter student ID to update: "))
                name = input("Enter new name: ")
                age = int(input("Enter new age: "))
                department = input("Enter new department: ")

                update_student(student_id, name, age, department)
                print(" Student updated successfully!")

            except ValueError:
                    print(" Invalid input. Age and ID must be numbers.")

        elif choice == "4":
            try:
                student_id = int(input("Enter student ID to delete: "))
                delete_student(student_id)
                print("🗑 Student deleted successfully!")

            except ValueError:
                print(" Invalid ID. Enter a number.")

        else:
            print("Invalid Choice")
if __name__ == "__main__":
    main()