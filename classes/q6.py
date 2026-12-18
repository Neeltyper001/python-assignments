class Employee:
    count = 0
    company = "Lunetron"

    def __init__(self):
        Employee.count += 1
    
    @classmethod
    def total(self):
        return Employee.count

emp1 = Employee()
emp2 = Employee()
emp3 = Employee()

print(Employee.total())

emp1.company = "X"
print(emp1.company)
print(emp2.company)