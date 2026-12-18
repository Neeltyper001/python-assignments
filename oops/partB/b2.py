import json
def load_students():
    try:
        with open("students.json") as file_obj:
            student_data = json.load(file_obj)
            return student_data
    
    except FileNotFoundError as e:
            return []

def add_students():
    student_data = load_students()
    name = input("Enter the name of the student ==> ")
    age = input(f"Enter the age of the {name} ==> ")
    marks = input(f"Enter the marks of the {name} ==> ")

    for each_detail in [name, age , marks]:
        if each_detail == "":
            print(f"Empty details cannot be entered")
            return
    age = int(age)
    marks = int(marks)
    
    student_dict = dict({"id": len(student_data)+1, "name": name, "age": age, "marks": marks})
    student_data.append(student_dict)
    save_students(student_data)
    print(f"Added student {name}")

def update_student(): 
    student_data = load_students()       
    updated_name = input("Enter the name of the student to update ==> ")
    updated_age = input(f"Enter the age of the {updated_name} to update ==> ")
    updated_marks = input(f"Enter the marks of the {updated_name} to update ==> ")
    s_id = input(f"Enter the id of the student to update ==> ")

    for each_detail in [updated_name, updated_age , updated_marks, s_id]:
        if each_detail == "":
            print(f"Empty details cannot be entered")
            return
    
    updated_age = int(updated_age)
    updated_marks = int(updated_marks)
    s_id = int(s_id)
    
    index = 0
    for each_student in student_data:        
        if each_student["id"] == s_id: 
            break           
        index += 1

    if index == len(student_data):
        print("No such student exists")
    student_data[index] = dict({"id": s_id ,"name" : updated_name, "age": updated_age, "marks" : updated_marks})
    save_students(student_data)
    print(f"Updated student {updated_name} with id {s_id}")
    

def delete_student():
    student_data = load_students()
    s_id = input("Enter the id of the student ==> ")
    if s_id == "":
        print("Invalid id")
    
    s_id = int(s_id)

    index = 0
    for each_student in student_data:
        if each_student["id"] == s_id:
            break
        index +=1

    
    if index == len(student_data):
        print("Student doesn't exist with such id")
        return 
    
    student_data.pop(index)
    save_students(student_data)
    print("Deleted student successfully")

def search_student():
    student_data = load_students()
    name = input("Enter the name of the student ==> ")    

    for each_student in student_data:
        if  name.lower() in  each_student["name"].lower():
            print(f"{each_student["name"]} found !!")
            return
    
    print(f"Student Not found")
    


def save_students(student_data):    
    try:
        with open("students.json", "w") as file_obj:
            json.dump(student_data, file_obj)
    
    except FileNotFoundError as e:
        print(FileNotFoundError)
    
if __name__ == "__main__":
    student_data = load_students()

    for each_student in student_data:
        print(type(each_student))

    # add_students()
    # update_student()
    # search_student()
    # delete_student()
