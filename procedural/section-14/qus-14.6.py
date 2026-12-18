#vGiven a list of student dictionaries, sorting by marks


students = [
    {"name": "Asha",  "marks": 88},
    {"name": "Ravi",  "marks": 95},
    {"name": "Meera", "marks": 79},
    {"name": "Kiran", "marks": 92},
    {"name": "Sonia", "marks": 85},
]

sorted_list = sorted(students, key= lambda x: x["marks"], reverse=True)
print(sorted_list[:3])

# Expected top 3 by marks (highest first):
# Ravi (95), Kiran (92), Asha (88)
