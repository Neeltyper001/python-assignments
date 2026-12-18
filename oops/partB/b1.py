import json

if __name__ == "__main__":
    raw = '{"school": "Lunetron", "students": [{"name": "Asha", "age": 20, "marks": 88}, {"name": "Ravi", "age": 22, "marks": 92}, {"name": "Meena", "age": 19, "marks": 75}]}'

    json_obj = json.loads(raw)
    # print(json_obj)

    for each_student in json_obj["students"]:
        print(f"{each_student["name"]}",end=",")

    topper = max(json_obj["students"],key= lambda each_student : each_student["marks"])

    total_marks = sum(map(lambda each_student: each_student["marks"], json_obj["students"]))
    average = total_marks/len(json_obj["students"])
    print()
    print(f"Topper name: {topper["name"]}")
    print(f"Average: {average}")

    for each_key, each_value in json_obj.items():
        print(f"{each_key} : {type(each_value)}")

    inner_list = json_obj["students"]

    for each_inner_key , each_inner_value in inner_list[0].items():
        print(f"{each_inner_key} : {type(each_inner_value)}")

    json_str = json.dumps(json_obj,indent=2, sort_keys=True)
    # print(json_str)
