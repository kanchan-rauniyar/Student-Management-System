import json
from student import Student

class StudentManagementSystem:
    def __init__(self):
        self.students = []
        self.load_from_file()  # Load data automatically

    def add_student(self):
        while True:
            try:
                student_id = int(input("Enter Student ID No: "))
                break
            except ValueError:
                print("Please enter a valid number.")    
        for student in self.students:
            if student.id == student_id:
                print("ID already exists")
                return
        while True:       # Name validation 
            name = (input("Enter your Name: "))
            if name:
                break
            print("Name cannot be empty.")
        while True:    
            try:
                age = int(input("Enter your Age: "))   # Age validation
                if age > 0:
                    break
                print("Age must be greater than 0.")    
            except ValueError:
                print("Age must be a number.")      
        while True:        # Course validation
            course = (input("Enter your Course: "))
            if course:
                break
            print("Course cannot be empty.")    
        student = Student(student_id, name, age, course)  # object creation
        self.students.append(student)
        self.save_to_file()   # Save data automatically
        print("Student Added Successfully!") 

    def view_students(self):
        if not self.students:
            print("There are no students in list.")
        else:
            for student in self.students:
                print(f"ID: {student.id}")    # Use f-string
                print(f"Name: {student.name}")
                print(f"Age: {student.age}")
                print(f"Course: {student.course}")
                print("-" * 30)

    def search_student(self):
        try:
            search_id = int(input("Please Enter Student Id: "))
        except ValueError:
            print("Please enter a valid number.") 
            return
        found = False
        for student in self.students:
            if student.id == search_id:
                print(f"ID: {student.id}")
                print(f"Name: {student.name}")
                print(f"Age: {student.age}")
                print(f"Course: {student.course}")
                found = True
                break
        if not found:
            print("No Student found with this Id.")    

    def update_student(self):
        try:
            update_id = int(input("Please Enter Student Id: "))
        except ValueError:
            print("Please enter a valid number.") 
            return
        found = False
        for student in self.students:
            if student.id == update_id:
                while True:
                    new_name = (input("Enter new Name: "))
                    if new_name:
                        break
                    print("Name cannot be empty.")    
                while True:    
                    try:
                        new_age = int(input("Enter new Age: "))   # Age validation
                        if new_age > 0:
                            break
                        print("Age must be greater than 0.")    
                    except ValueError:
                        print("Age must be a number.")  
                while True:    
                    new_course = (input("Enter new Course: "))
                    if new_course:
                        break
                    print("Course cannot be empty.")    
                found = True
                student.name = new_name
                student.age = new_age
                student.course = new_course
                self.save_to_file()  # Save data automatically
                print("Student updated successfully!")
                break
        if not found:
            print("No Student found with this Id.") 

    def delete_student(self):
        try:
            delete_id = int(input("Please Enter Student Id: "))
        except ValueError:
            print("Please enter a valid number.")  
            return
        found = False
        for student in self.students:
            if student.id == delete_id:
                print("Student Found.")
                found = True
                confirm = input("Do you want to delete this student data? (y/n): ")
                if confirm.lower() == "y":
                    self.students.remove(student)
                    self.save_to_file()  # Save data automatically
                    print("Student Deleted Successfully!")
                else:
                    print("Deletion cancelled.")
                break
        if not found:
            print("No Student found with this Id.")

    def save_to_file(self):
        # convert every object into a dictionary because Json does not know how to convert a Python object into a JSON file.
        data = []
        for student in self.students:
            data.append({
                "id": student.id,
                "name": student.name,
                "age": student.age,
                "course": student.course
            })
        try:
            with open("students1.json", "w") as file:
                json.dump(data, file, indent=4)
        except Exception:
            print("Unable to save file.")
        else:    
            print("Data saved successfully!")

    def load_from_file(self):
        try:
            with open("students1.json", "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            print("File not found.")
            return
        except json.JSONDecodeError:
            print("Invalid JSON file.") 
            return
        self.students = []
        for item in data:
            student = Student(
                item["id"],
                item["name"],
                item["age"],
                item["course"]
            )
            self.students.append(student)
        else:    
            print("Data loaded successfully!")  

    def exit_program(self):
        print("Thank you for using the Student Management System!")        

    def menu(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Save to File")
            print("7. Load from File")
            print("8. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.search_student() 
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.delete_student()
            elif choice == "6":
                self.save_to_file()
            elif choice == "7":
                self.load_from_file() 
            elif choice == "8":
                self.exit_program()
                break 
            else:
                print("Invalid choice. Please try again.")