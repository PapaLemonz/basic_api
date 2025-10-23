
import requests
new_post = {
    "title": "Syahid’s First API Post",
    "body": "Hello World from my code!",
    "userId": 1
}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)
print(response.json())
