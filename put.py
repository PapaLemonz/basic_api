import requests

update_data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated content",
    "userId": 1
}

response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=update_data)
print(response.json())
