import requests

url_get = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url_get)
# print(response)
# print(response.status_code)
# print(response.text)
# print(response.json())
# print(response.url)
# print(response.headers)
# user = response.json()
# print(user["name"])
# print(user["email"])


url_post = "https://jsonplaceholder.typicode.com/users"
data = {
    "name": "Ali",
    "email": "ali@gmail.com",
    "username": "ali123"
}
response = requests.post(url_post, json=data)
# print(response.status_code)
# print(response.json())


url_params = "https://jsonplaceholder.typicode.com/posts"
params = {
    "userId": 2
}
response = requests.get(url_params, params=params)
# print(response.json())
# print(response.url)


url = "https://api.example.com/data"

header = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}


try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=10
    )

    response.raise_for_status()

    user = response.json()
    print(user)

except requests.exceptions.Timeout:
    print("Request timed out!")
except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
