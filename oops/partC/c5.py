import requests, time , os
# def req_with_retry(url,retries,method,**data):
#         for attempt in range(1,retries + 1):
#             try:                    
#                 response = requests.request(method,url,timeout=3, **data)
#                 raise_status = response.raise_for_status()
#                 return response.json()
#             except requests.exceptions.Timeout as timeout_error:
#                 retry_in = 2 ** (attempt - 1)
#                 print(timeout_error)
#                 print(f"Retrying in {retry_in} seconds...")
#                 time.sleep(retry_in)                
#             except requests.exceptions.ConnectionError as connection_error:
#                 retry_in = 2 ** (attempt - 1)
#                 print(connection_error)                
#                 print(f"Retrying in {retry_in} seconds...")
#                 time.sleep(retry_in)  
#             except requests.exceptions.HTTPError as http_error:
#                 if(http_error.response.status_code == 404):
#                     print(http_error)
#                     return
#                 else:  
#                     retry_in = 2 ** (attempt - 1)                  
#                     print(http_error)
#                     print(f"Retrying in {retry_in} seconds...")
#                     time.sleep(retry_in)                
#             except requests.exceptions.JSONDecodeError as json_error:   
#                 print("Not valid json")     
#                 print(json_error)
#                 return None
        
#         return None

class ApiClient:
    def __init__(self,base_url,timeout=5,headers=None):
        self.base_url = base_url
        self.timeout = timeout
        self.headers = {}
        self.session = requests.Session()  
        self._request_count = 0
        self.last_status = None
        self.retries = 3
        print(os.environ.get("API_KEY"))

    @property 
    def request_count(self):
        return self._request_count

    def req_with_retry(self,url,retries,method,**data):
          for attempt in range(1,retries + 1):
            try:                    
                self._request_count += 1
                response = self.session.request(method,url,timeout = self.timeout, **data)
                self.last_status = response.status_code
                raise_status = response.raise_for_status()
                return response.json()
            except requests.exceptions.Timeout as timeout_error:
                retry_in = 2 ** (attempt - 1)
                print(timeout_error)
                print(f"Retrying in {retry_in} seconds...")
                time.sleep(retry_in)                
            except requests.exceptions.ConnectionError as connection_error:
                retry_in = 2 ** (attempt - 1)
                print(connection_error)                
                print(f"Retrying in {retry_in} seconds...")
                time.sleep(retry_in)  
            except requests.exceptions.HTTPError as http_error:
                if(http_error.response.status_code == 404):
                    print(http_error)
                    return
                else:  
                    retry_in = 2 ** (attempt - 1)                  
                    print(http_error)
                    print(f"Retrying in {retry_in} seconds...")
                    time.sleep(retry_in)                
            except requests.exceptions.JSONDecodeError as json_error:   
                print("Not valid json")     
                print(json_error)
                return None
        
            return None

    def get(self,path, **params):
        pairs = params.items()
        query_list = list(map(lambda each_tuple: f"{each_tuple[0]}={each_tuple[1]}",pairs))
        final_url = BASE_URL + path + "?"+"&".join(query_list)        
        return self.req_with_retry(final_url,self.retries,"GET",params = params)
    
    def post(self,path, data):
        final_url = self.base_url + path        
        return self.req_with_retry(final_url,self.retries,"POST",params = data)

    def put(self,path,data):
        final_url = self.base_url + path        
        return self.req_with_retry(final_url,self.retries,"PUT",params = data)        

    def delete(self,path):
        final_url = self.base_url + path        
        return self.req_with_retry(final_url,self.retries,"DELETE")
        
    def __enter__(self):
        return self

    def __exit__(self, exc_type,exec_value,traceback):
        self.session.close()

if __name__ == "__main__":
    BASE_URL = "https://jsonplaceholder.typicode.com"
    api_client = ApiClient(BASE_URL)
    # get response
    response = api_client.get("/posts", userId = 1)
    print(response)
    print()
    # post response
    response = api_client.post("/posts",{"title": "python", "userId": 1})
    print(response)
    print()
    # put response
    response = api_client.put("posts/1",{"title": "Python 101", "userId": 1})
    print(response)
    print()
    # delete response
    reponse = api_client.delete("/posts/1")
    print(response)
    print()