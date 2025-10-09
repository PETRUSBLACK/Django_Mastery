import requests

endpoint = "http://localhost:8000/api/products/"

data = {
    "title": "This field is done",
    "price": 32.00,
    # "content": "This is the content"
}

# get_response = requests.get(endpoint, params={"abc": 123}, json={"query": "Hello world"})
# get_response = requests.post(endpoint, json={"title": 123, "content": "123" })
get_response = requests.post(endpoint, json=data)
# print(get_response.text)
print(get_response.json())
print(get_response.status_code)