import requests,json

BASE_URL = "https://jsonplaceholder.typicode.com"

def fetch(endpoint, **params):
    pairs = params.items()
    query_list = list(map(lambda each_tuple: f"{each_tuple[0]}={each_tuple[1]}",pairs))
    final_url = BASE_URL + endpoint + "?"+"&".join(query_list)
    print(final_url)
    response = requests.get(final_url,timeout=5)
    return response.json()

if __name__ == "__main__":
    posts = fetch("/posts",userId = 1)
    comments = fetch("/comments",postId=1)
    print(len(posts))
    print(posts)
    print(len(comments))
    print(comments)

    index = 0
    for each_comment in comments:
        if index == 3:
            break
        else:
            print(f"{each_comment["email"]}")
        index+=1

