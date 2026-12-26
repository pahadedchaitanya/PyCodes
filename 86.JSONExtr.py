import urllib.request
import json

url = "http://py4e-data.dr-chuck.net/comments_2150109.json"

data = urllib.request.urlopen(url).read().decode()

info = json.loads(data)

s = 0

for item in info["comments"]:
    s += item["count"]

print("Count:", len(info["comments"]))
print("Sum:", s)