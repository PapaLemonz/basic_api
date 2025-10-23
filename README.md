# Basic API Examples (Python)

This repository contains small, focused Python scripts that demonstrate basic HTTP operations using the `requests` library against public test APIs. It's intended as a learning reference for GET, POST, PUT, DELETE requests and a quick example fetching a random joke.

## Files

- `get.py` — GET request to retrieve post id 1 from JSONPlaceholder; prints the parsed JSON object.
- `post.py` — POST request to create a new post on JSONPlaceholder; prints the API's JSON response (fake-created resource).
- `put.py` — PUT request example that updates post id 1 on JSONPlaceholder; prints the JSON response returned by the API.
- `del.py` — DELETE request to remove post id 1 on JSONPlaceholder; prints the HTTP status code returned by the API.
- `joke.py` — GET request to the Official Joke API; prints the joke's punchline first, then the setup (matches current script ordering).

### Example code

Below are the exact example scripts contained in this repository. You can copy and run them as-is.

`get.py`

```python
import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
data = response.json()
print(data)
```

`post.py`

```python
import requests
new_post = {
	"title": "Syahid’s First API Post",
	"body": "Hello World from my code!",
	"userId": 1
}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)
print(response.json())
```

`put.py`

```python
import requests

update_data = {
	"id": 1,
	"title": "Updated Title",
	"body": "Updated content",
	"userId": 1
}

response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=update_data)
print(response.json())
```

`del.py`

```python
import requests

response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
print(response.status_code)
```

`joke.py`

```python
import requests
response = requests.get("https://official-joke-api.appspot.com/random_joke")
data = response.json()


print(data["punchline"])
print(data["setup"])
```

## Requirements

- Python 3.7+
- requests

Install the dependency with pip (PowerShell example):

```powershell
python -m pip install --user requests
```

## Usage

Run the scripts from the project root. Example (PowerShell):

```powershell
python get.py
python post.py
python put.py
python del.py
python joke.py
```

## Notes

- JSONPlaceholder (https://jsonplaceholder.typicode.com) is a fake online REST API for testing and prototyping. Although the examples send POST/PUT/DELETE requests, the service doesn't persist changes.
- `put.py` is an active PUT example in this repository (not just a placeholder). It sends an update payload to `/posts/1` and prints the returned JSON.
- `joke.py` intentionally prints the punchline before the setup to match the current script behavior.

## Example outputs

- `get.py` — Prints a Python dict / JSON for post id 1.
- `post.py` — Prints a JSON object representing the created resource (JSONPlaceholder returns a fake id).
- `put.py` — Prints the JSON object returned after the PUT request.
- `del.py` — Prints the HTTP status code (commonly 200 or 204).
- `joke.py` — Prints two lines: first the punchline, then the setup (as implemented).

## Suggested improvements

- Add basic error handling (check `response.status_code` before calling `response.json()`).
- Add command-line flags to select endpoints, IDs, and payloads.
- Add a `requirements.txt` for reproducible installs.
- Add small unit tests or a simple runner script to demonstrate each endpoint automatically.

## License

Provided for learning and experimentation.
