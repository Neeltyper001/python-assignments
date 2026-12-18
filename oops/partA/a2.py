class Employee:

    def __init__(self,name,base_salary):
        self.name = name
        self.base_salary = base_salary

    def salary(self):
        return self.base_salary

    def __str__(self):
        return f"{self.name} {self.base_salary}"

class Manager(Employee):

    def __init__(self, name, base_salary,team_size):
        super().__init__(name,base_salary)
        self.team_size = team_size

    def salary(self):
        return super().salary()

class Developer(Employee):

    def __init__(self, name, base_salary, projects):
        super().__init__(name,base_salary)
        self.projects = projects

    def salary(self):
        return super().salary()

if __name__ == "__main__":
    staff = [Employee("Ravi",30000),Manager("Asha",50000, 4),Developer("Moy",24000,2)]

    for each_member in staff:
        print(each_member)

    print("Total payroll: ",sum(each_member.salary() for each_member in staff))