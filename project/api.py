# requests code , retry, ApiClient
import requests,json

url= "https://api.github.com/users/neeltyper001"
repos_url = "https://api.github.com/users/neeltyper001/repos"

response = requests.get(url)
print(json.dumps(response.json(),indent=2))
print()
print()
repos_response = requests.get(repos_url)
data = json.dumps(repos_response.json(),indent=2)
print(data[0].keys())
