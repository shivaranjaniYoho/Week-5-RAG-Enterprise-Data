import requests

url = "https://www.python.org/about/"

response = requests.get(url, timeout=30)
response.raise_for_status()

with open("documents/python_about.html", "w", encoding="utf-8") as file:
    file.write(response.text)

print("HTML webpage downloaded successfully!")
print("Status code:", response.status_code)
