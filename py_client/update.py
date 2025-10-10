import requests

endpoint = "http://localhost:8000/api/products/7/update/"


data = {
    "title": "Hello world my old friends, number 7",
    "price": 129.00
}

get_response = requests.put(endpoint, json=data)


# print(get_response.text)
print(get_response.json())
print(get_response.status_code)