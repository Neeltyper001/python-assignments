import requests, time
def get_with_retry(url,retries=3,timeout=3):
        for attempt in range(1,retries + 1):
            try:     
                response = requests.get(url, timeout=3)
                raise_status = response.raise_for_status()
                print(raise_status)
                print(response.status_code)
                return response.json()  
            except requests.exceptions.Timeout as timeout_error:
                retry_in = 2 ** (attempt - 1)
                print(timeout_error)
                print(f"Retrying in {retry_in} seconds...")
                time.sleep(retry_in)                
                except requests.exceptions.ConnectionError as connection_error:
                    print(connection_error)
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

if __name__ == "__main__":  
                # URL = "https://httpbin.org/get"
                URL = "     "
                # URL = "https://httpbin.org/status/404"
                # URL = "https://httpbin.org/status/500"
    print(get_with_retry(URL))