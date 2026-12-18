students = [
    {"name": "Asha",  "marks": 88},
    {"name": "Ravi",  "marks": 92},
    {"name": "Meera", "marks": 79},
    {"name": "Kiran", "marks": 95},
]

highest_marks = 0
topper = None
for student in students:
    if student["marks"] > highest_marks:
        highest_marks = student["marks"]
        topper = student["name"]
                
print(f"The topper is {topper} with marks {highest_marks}")