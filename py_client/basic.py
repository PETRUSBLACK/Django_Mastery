import requests

# endpoint = "http://127.0.0.1:8000"
endpoint = "http://localhost:8000/api/"

# get_response = requests.get(endpoint, params={"abc": 123}, json={"query": "Hello world"})
get_response = requests.post(endpoint, json={"title": 123, "content": "123" })
# get_response = requests.get(endpoint)
# print(get_response.text)
# print(get_response.json())
print(get_response.status_code)