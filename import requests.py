import requests
responce=requests.get("https://api.github.com?")
data = responce.json()
print(data)