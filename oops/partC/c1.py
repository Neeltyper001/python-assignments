import requests

if __name__ == "__main__":
    response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5)

    data = response.json()
    status_code = response.status_code
    print(f"Status code: {status_code}, No of users: {len(data)}")
    first_user = data[0]
    print(f"{first_user["name"]} {first_user["email"]}") 
    print()
    for each_user in data:
        each_user_address = each_user["address"]
        print(f"{each_user['name']} : {each_user_address["city"]}")

    print(response.headers['Content-Type'])
