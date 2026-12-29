
import json

from student import Student
from decorators import log_operations, admin_required


# Custom Exceptions

class StudentAlreadyExistsError(Exception):
    pass


class StudentNotFoundError(Exception):
    pass


class InvalidMarksError(Exception):
    pass


# Student Manager Class

class StudentManager:

    def __init__(self):
        self.students = []
        self.is_admin = False
        self.filename = "students.json"

        self.load_students()

    # Load students from JSON file

    def load_students(self):

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Invalid JSON structure")

            loaded_students = []

            for item in data:

                student = Student(
                    int(item["student_id"]),
                    str(item["name"]),
                    int(item["age"]),
                    str(item["course"]),
                    float(item["marks"])
                )

                if student.age <= 0:
                    raise ValueError("Invalid age in JSON")

                if not 0 <= student.marks <= 100:
                    raise InvalidMarksError("Invalid marks in JSON")

                loaded_students.append(student)

            self.students = loaded_students

            print("Students loaded:", len(self.students))

        except FileNotFoundError:
            print("Student file not found. Creating a new file.")
            self.save_students()

        except (json.JSONDecodeError, ValueError, KeyError,
                TypeError, OSError) as e:

            print("Error loading student file:", e)
            print("Check the JSON file before continuing.")

    # Save students to JSON file

    def save_students(self):

        data = []

        for s in self.students:

            data.append({
                "student_id": s.student_id,
                "name": s.name,
                "age": s.age,
                "course": s.course,
                "marks": s.marks
            })

        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

            return True

        except OSError as e:

            print("File saving error:", e)
            return False

    # Admin Login

    def admin_login(self):

        username = input("Enter the username: ")
        password = input("Enter the password: ")

        if username == "admin" and password == "1234":

            self.is_admin = True
            print("Admin Login successful!")

        else:
            print("Invalid username or password")

    # Add Student

    @log_operations
    @admin_required
    def add_student(self):

        try:
            student_id = int(input("Enter Student ID: "))

            if any(s.student_id == student_id for s in self.students):
                raise StudentAlreadyExistsError(
                    "Student ID already exists"
                )

            name = input("Enter the Name: ")

            age = int(input("Enter your age: "))

            if age <= 0:
                raise ValueError("Age must be positive")

            course = input("Enter the Course: ")

            marks = float(input("Enter Marks: "))

            if not 0 <= marks <= 100:
                raise InvalidMarksError(
                    "Marks must be between 0 and 100"
                )

            student = Student(
                student_id, name, age, course, marks
            )

            self.students.append(student)

            if self.save_students():
                print("Student added successfully!")

            else:
                self.students.pop()
                print("Student could not be saved.")

        except ValueError as e:
            print("Invalid input:", e)

        except StudentAlreadyExistsError as e:
            print(e)

        except InvalidMarksError as e:
            print(e)

    # View All Students

    @log_operations
    def view_students(self):

        if not self.students:
            print("No student record found")
            return

        for student in self.students:
            student.display_details()

    # Search Student

    @log_operations
    def search_student(self):

        try:
            student_id = int(input("Enter Student ID: "))

            for student in self.students:

                if student.student_id == student_id:
                    student.display_details()
                    return

            raise StudentNotFoundError(
                "Student ID does not exist"
            )

        except ValueError:
            print("Please enter a valid integer ID")

        except StudentNotFoundError as e:
            print(e)

    # Update Student

    @log_operations
    @admin_required
    def update_student(self):

        try:
            student_id = int(input("Enter the Student ID: "))

            for student in self.students:

                if student.student_id == student_id:

                    name = input("Enter the Name: ")

                    age = int(input("Enter the age: "))

                    if age <= 0:
                        raise ValueError("Age must be positive")

                    course = input("Enter the Course: ")

                    marks = float(input("Enter Marks: "))

                    if not 0 <= marks <= 100:
                        raise InvalidMarksError(
                            "Marks must be between 0 and 100"
                        )

                    student.update_details(
                        name, age, course, marks
                    )

                    if self.save_students():
                        print("Student updated successfully!")

                    else:
                        print("Student update could not be saved.")

                    return

            raise StudentNotFoundError(
                "Student ID does not exist!"
            )

        except ValueError as e:
            print("Invalid input:", e)

        except StudentNotFoundError as e:
            print(e)

        except InvalidMarksError as e:
            print(e)

    # Delete Student

    @log_operations
    @admin_required
    def delete_student(self):

        try:
            student_id = int(input("Enter Student ID: "))

            for student in self.students:

                if student.student_id == student_id:

                    self.students.remove(student)

                    if self.save_students():
                        print("Student deleted successfully!")

                    else:
                        self.students.append(student)
                        print("Student deletion could not be saved.")

                    return

            raise StudentNotFoundError(
                "Student ID does not exist!"
            )

        except ValueError:
            print("Please enter a valid integer ID.")

        except StudentNotFoundError as e:
            print(e)

    # Calculate Average Marks

    @log_operations
    def calculate_average(self):

        if not self.students:
            print("No student records available.")
            return

        total = sum(s.marks for s in self.students)

        average = total / len(self.students)

        print("Average Marks:", round(average, 2))
