import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"

# GET REQUEST

print("=" * 50)
print("GET REQUEST")

response = requests.get(f"{BASE_URL}/1")

print("Status Code:", response.status_code)
print("Response:")
print(response.json())

# POST REQUEST

print("\n" + "=" * 50)
print("POST REQUEST")

new_post = {
    "title": "REST API Assignment",
    "body": "Learning HTTP Methods",
    "userId": 1
}

response = requests.post(BASE_URL, json=new_post)

print("Status Code:", response.status_code)
print("Response:")
print(response.json())

# PUT REQUEST

print("\n" + "=" * 50)
print("PUT REQUEST")

updated_post = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated Body",
    "userId": 1
}

response = requests.put(f"{BASE_URL}/1", json=updated_post)

print("Status Code:", response.status_code)
print("Response:")
print(response.json())


# PATCH REQUEST

print("\n" + "=" * 50)
print("PATCH REQUEST")

partial_update = {
    "title": "Only Title Updated"
}

response = requests.patch(f"{BASE_URL}/1", json=partial_update)

print("Status Code:", response.status_code)
print("Response:")
print(response.json())


# DELETE REQUEST

print("\n" + "=" * 50)
print("DELETE REQUEST")

response = requests.delete(f"{BASE_URL}/1")

print("Status Code:", response.status_code)

if response.status_code == 200:
    print("Record Deleted Successfully")
else:
    print("Delete Failed")