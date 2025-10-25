import requests

headers = {'Authorization': 'Bearer bd716716b18d324d0bc6a63bed01d95846e0cf08' }
endpoint = "http://localhost:8000/api/products/"

data = {
    "title": "This field is done",
    "price": 32.00,
    # "content": "This is the content"
}

# get_response = requests.get(endpoint, params={"abc": 123}, json={"query": "Hello world"})
# get_response = requests.post(endpoint, json={"title": 123, "content": "123" })
get_response = requests.post(endpoint, json=data, headers=headers )
# print(get_response.text)
print(get_response.json())
print(get_response.status_code)