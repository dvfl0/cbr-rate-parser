import requests

response = requests.get("https://api.github.com/users/octocat")
data = response.json()

print("Логин:", data["login"])
print("Имя:", data["name"])
print("Количество репозиториев:", data["public_repos"])