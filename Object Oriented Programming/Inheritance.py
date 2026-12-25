class Person:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Name:", self.name)


class Student(Person):
    def study(self):
        print(self.name, "is studying")


student = Student("Marwa")
student.display()
student.study()