import sys
import requests
USERNAME = sys.argv[1]
response = requests.get(f"https://api.github.com/users/{USERNAME}/repos")
repo = response.json()
for i in repo:
    print('Name',i['name'])
    print('Description',i['description'])





