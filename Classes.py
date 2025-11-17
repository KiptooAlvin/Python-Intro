class Person:
    def __init__(self, name):
        self.name = name


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)    # Call Person initializer
        self.subject = subject

    def teach(self):
        print(f'{self.name} is teaching {self.subject}')


class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def study(self):
        print(f'{self.name} is studying and is in grade {self.grade}')


# Creating objects
t1 = Teacher('Mr. Smith', 'Mathematics')
t1.teach()

s1 = Student('Alice', 9)
s1.study()
