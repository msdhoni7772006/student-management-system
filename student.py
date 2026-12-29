class Student:
    def __init__(self,student_id,name,age,course,marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def display_details(self):
        print("\nStudent Details")
        print("ID:",self.student_id)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Course:",self.course)
        print("Marks:",self.marks)

    def update_details(self,name,age,course,marks):
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks


# exmaple dry run
#s1 = Student(101, "Rahul", 20, "CSE", 85.5)
#s1.display_details()
