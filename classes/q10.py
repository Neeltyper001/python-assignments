import json
import time

class Employee:

    def __init__(self, emp_id, name, salary, department):
        self.id = emp_id
        self.name = name
        self.salary = salary
        self.department = department
    

class EmployeeManager:
    
    def __init__(self):
        with open("employees.json") as file_obj:
            employee_list_dict = json.load(file_obj)
        self.employee_list = list(map(lambda emp: Employee(emp["id"],emp["name"], emp["salary"], emp["department"]), employee_list_dict))

    def find_employee_by_id(self,emp_id):
        index = 0
        for index in range(len(self.employee_list)):
            if self.employee_list[index].id == emp_id:
                return index
            else: index += 1    


    def add(self, emp):    
        is_duplicate_id = False
        for each_emp in self.employee_list:
            if each_emp.id == emp.id:
                print("Duplicate Id exist")
                return
        self.employee_list.append(emp)

    def list_all(self):
        print("*"*20)
        print("Id Name"+" "*10+"Department")        
        for each_emp in self.employee_list:
            print(f"{each_emp.id} {each_emp.name}"+" "*10+f"{each_emp.department}")
        print("*"*20)

    def search(self, name):
           search_result =  list(filter(lambda emp: emp.name == name, self.employee_list))
           search_result = list(map(lambda search_result: (search_result.id,search_result.name,search_result.department), search_result))
           return "No employee with such name" if len(search_result) == 0 else search_result

    def raise_salary(self,emp_id,percent):
            employee_index = self.find_employee_by_id(emp_id)
            if employee_index:
                employee_list[employee_index] += employee_list[employee_index].salary + employee_list[employee_index].salary * (percent / 100 )                             
            else:
                print("Invalid Id")            

    def delete(self,emp_id):
            employee_index = self.find_employee_by_id(emp_id)
            if employee_index:
                employee_list.pop(employee_index)                           
            else:
                print("Invalid Id")   
                        
    def department_totals(self):
        department_record = dict({})
        for each_emp in self.employee_list:
            if each_emp.department in department_record:
                department_record[each_emp.department] += each_emp.salary
            
            else:
                department_record[each_emp.department] = each_emp.salary
        
        return department_record

    def save(self):
        employees_list_dict = list(map(lambda emp: emp.__dict__, self.employee_list))
        with open("employees.json", "w") as file_obj:
            json.dump(employees_list_dict, file_obj)

    
emp_mngr = EmployeeManager()

while True:
    print("*"*20)
    print("1. Add Employee")
    print("2. List Empoyees")
    print("3. Search Employee")
    print("4. Raise Salary")
    print("5. Delete Employee")
    print("6. Department Report")
    print("7. Save and Exit")
    print("*"*20)  
    user_choice = int(input("Enter the number ==> "))

    match(user_choice):
        case 1: 
            emp_id = input("Enter the employee id==> ")
            name = input("Enter the name of the emp==> ")
            salary = input("Enter the salary of the emp ==> ")
            department = input("Enter the department of the emp ==> ")

            if emp_id == "" and name == "" and salary == "" and department == "":
                print("Some attributes are empty")

            else:

                emp = Employee(int(emp_id), name , float(salary), department)
                emp_mngr.add(emp)

        case 2: emp_mngr.list_all()
        case 3: 
            name = input("Enter the name of the employee ==> ")
            print(emp_mngr.search(name))
        case 4: 
            emp_id = int(input("Enter the id of the employee ==> "))
            percent = int(input("Enter the percent of the employee ==> "))
            emp_mngr.raise_salary(emp_id, percent)

        case 5: 
            emp_id = int(input("Enter the id of the employee ==> "))
            emp_mngr.delete(emp_id)

        case 6: print(emp_mngr.department_totals())
        case 7: 
            print("Saving...")
            time.sleep(2)
            emp_mngr.save()
            break
        case _: print("Invalid choice")