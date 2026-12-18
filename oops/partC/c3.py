# whether the fake api has something related to POST request
import requests,json

BASE_URL = "https://jsonplaceholder.typicode.com"

def describe_status(code):
    match code:
        case 200: return f"OK {code}"
        case 201: return f"POST Status {code}"
        case 404: return f"Not Found {code}"
        case _: 
                if code >= 500: 
                    return f"Server Error {code}"
                else: 
                    return f"Something went wrong with {code}"

def create_post(endpoint, object_body, timeout=5): 
    final_url = BASE_URL + endpoint    
    response = requests.post(final_url,json=object_body,timeout=5)
    described_status = describe_status(response.status_code)
    response_text = response.json()

    if described_status == f"POST Status {response.status_code}":
        return f"{described_status} | new id: {response_text["id"]}"
    
    else:
        return f"{described_status} | {response.json()} "


def put_post(endpoint, object_body, timeout=5):
    final_url = BASE_URL + endpoint    
    response = requests.put(final_url,json=object_body,timeout=5)
    described_status = describe_status(response.status_code)
    response_text = response.json()

    if described_status == f"OK 200":
        return f"Put {described_status} | Updated title {response_text["title"]}"
    
    else:
        return f"{described_status} | {response.json()} "    


def patch_post(endpoint, object_body, timeout=5):
    final_url = BASE_URL + endpoint    
    response = requests.patch(final_url,json=object_body,timeout=5)
    described_status = describe_status(response.status_code)
    response_text = response.json()

    if described_status == f"OK 200":
        return f"Patch {described_status} | Updated title {response_text["title"]}"
    
    else:
        return f"{described_status} | {response.json()} "


def delete_post(endpoint, timeout=5):
    final_url = BASE_URL + endpoint   
    response = requests.delete(final_url,timeout=5)
    described_status = describe_status(response.status_code)
    response_text = response.json()

    if described_status == f"OK 200":
        return f"Delete {described_status} | Deleted user"
    
    else:
        return f"{described_status} | {response.json()} "

if __name__ == "__main__":
    print(create_post("/posts",{"title": "python", "userId": 1}))
    print(put_post("/posts/1",{"title": "Python 101", "userId": 1}))
    print(patch_post("/posts/1",{"title": "Python 1011", "userId": 1}))
    print(delete_post("/posts/1"))