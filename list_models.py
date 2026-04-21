import requests

API_KEY = "AIzaSyA99-Vt9UyzEUUsrZmCJqfnI1aMZUhpjP8"

url = f"https://generativelanguage.googleapis.com/v1/models?key={API_KEY}"

response = requests.get(url)

print("Status Code:", response.status_code)
print("Raw Response:")
print(response.text)
