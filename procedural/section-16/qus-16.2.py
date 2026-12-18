# student result system

students_record = []

def total_marks(student):
    return student["maths"] + student["eng"] + student["sci"]

def avg_marks(student):
    total = total_marks(student)
    return total/3

def get_grade(student):
    avg= avg_marks(student)

    if avg > 90.0:
       return "A"
    elif avg > 80.0:
       return "B"
    elif avg > 70.0:
       return "C"
    elif avg > 60.0:
       return "D"
    else: 
        return "F"

def print_report(students_record):
    for student_record in students_record:
        print(f"{student_record["name"]}        {student_record["maths"]}       {student_record["eng"]}              {student_record["sci"]}             {total_marks(student_record)}       {avg_marks(student_record)}        {get_grade(student_record)}")        


for count in range (1,6):
    print(f"We have student {count} ")
    name = input("Enter the name of the student first ==> ")
    maths = int(input(f"Enter the marks of maths for student {name}==> "))
    eng = int(input(f"Enter the marks of english for student {name}==> "))
    sci = int(input(f"Enter the marks of science for student {name}==> "))

    student_record = dict({"name": name, "maths": maths, "eng": eng, "sci": sci })
    students_record.append(student_record)

print(f"Name     Maths     English     Science     Total     Average     Grade")
print_report(students_record)


