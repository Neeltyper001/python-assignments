class Student:

   def  __init__(self, name , age, marks):
        self.name = name
        self.age = age
        self.marks = marks

   def  display(self):
        print(f"Name: {self.name}| Age: {self.age} | Marks: {self.marks}")

   def isPassed(self):
        if self.marks >= 40:
            return True
        else: 
            return False

if __name__ == "__main__":

 student_1 = Student("Raman", 25, 56)
 student_2 = Student("Ravish", 26, 39)
 student_3 = Student("Raj", 27, 40)

 student_1.display()
 print(student_1.isPassed())

 student_2.display()
 print(student_2.isPassed())

 student_3.display()
 print(student_3.isPassed())