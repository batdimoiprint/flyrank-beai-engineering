import requests

print("Root response:", requests.get("http://localhost:8000/").json())
print("Time response:", requests.get("http://localhost:8000/time").json())
