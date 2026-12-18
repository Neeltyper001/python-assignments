class Student:
    count = 0
    def __init__(self,name,age,marks):
        Student.count += 1
        self.name = name
        self.age = age
        self.marks = marks

    
    @classmethod
    def from_string(cls, text):
        name, age , marks = text.split("-")
        return cls(name , int(age) , int(marks))

    @classmethod
    def from_dict(cls, data):
        name, age , marks = data.values()
        return cls(name , age , marks)

    @staticmethod
    def is_valid_marks(marks):
        return True if marks >= 0 and marks <=100 else False

    @classmethod
    def total_students(cls):
        return Student.count


if __name__ == "__main__":    
    s1 = Student.from_string("Asha-20-88")
    s2 = Student.from_dict({"name": "Ravi", "age": 22, "marks": 75})

    print(s1)
    print(s2)
    print(Student.is_valid_marks(-1))
    print(Student.is_valid_marks(90))
    print(Student.total_students())