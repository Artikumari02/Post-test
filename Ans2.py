class Person:
    def walk(self):
        print("Walking")
class Person:
    def talk(self):
        print("Talking")

class Teacher(Person):
    def teach(self):
        print("Teaching")

class Student(Person):
    def study(self):
        print("Studying")

teacher = Teacher()
teacher.walk()
teacher.talk()
teacher.teach()

student = Student()
student.talk()
student.walk()
student.study()


