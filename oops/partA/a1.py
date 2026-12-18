class Person :
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def intro(self):
        print(f"Hello, my name is {self.name} and my age is {self.age}")

class Teacher(Person):

    def __init__(self, name, age, subject):            
        super().__init__(name,age)
        self.subject = subject

    
    def teach(self):
        print(f"{self.name} is teaching {self.subject}")

class Student(Person):
    def __init__(self, name, age, course, marks):
        super().__init__(name,age)
        self.course = course
        self.marks = marks

    def study(self):
        print(f"{self.name} is studying {self.course}")

if __name__ == "__main__":    
    s = Student("Ravish",23,"CS",45)
    s.intro()
    s.study()

    t = Teacher("Monica",35,"Python")
    t.intro()
    t.teach()

