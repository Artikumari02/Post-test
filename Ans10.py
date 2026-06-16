import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

if response.status_code == 200:
    users = response.json()
    print("API call successfully")

else:
    print("API call failed")

print("Status code:",response.status_code)

for user in users:
    print("Name:",user["name"])
    print("Phone:",user["phone"])
    print("Email:",user["email"])