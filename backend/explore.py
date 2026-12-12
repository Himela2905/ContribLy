import requests

username = "Himela2905"
url = f"https://api.github.com/users/{username}/repos"

response = requests.get(url)
repos = response.json()

for repo in repos:
    print(repo["name"], "-", repo["language"])

search_url = "https://api.github.com/search/issues"
params = {
    "q": 'label:"good first issue" state:open is:issue no:assignee language:python',
    "sort": "updated",
    "per_page": 5,
}

response = requests.get(search_url, params=params)
data = response.json()

for issue in data["items"]:
    print(issue["title"])
    print(issue["html_url"])
    print("---")