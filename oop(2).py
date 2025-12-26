class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade

    def display(self):
        print(f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Grade: {self.grade}")


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        student_id = input("Enter Student ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        grade = input("Enter Grade: ")
        student = Student(student_id, name, age, grade)
        self.students.append(student)
        print("Student added successfully!\n")

    def display_all(self):
        if not self.students:
            print("No students found.\n")
            return
        print("\n--- Student List ---")
        for student in self.students:
            student.display()
        print()

    def search_student(self):
        search_id = input("Enter Student ID to search: ")
        for student in self.students:
            if student.student_id == search_id:
                print("Student Found:")
                student.display()
                return
        print("Student not found.\n")

    def delete_student(self):
        delete_id = input("Enter Student ID to delete: ")
        for i, student in enumerate(self.students):
            if student.student_id == delete_id:
                del self.students[i]
                print("Student deleted successfully!\n")
                return
        print("Student not found.\n")


sms = StudentManagementSystem()

while True:
    print("---- Student Management System ----")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        sms.add_student()
    elif choice == "2":
        sms.display_all()
    elif choice == "3":
        sms.search_student()
    elif choice == "4":
        sms.delete_student()
    elif choice == "5":
        print("Exiting Student Management System")
        break
    else:
        print("Invalid \n")
