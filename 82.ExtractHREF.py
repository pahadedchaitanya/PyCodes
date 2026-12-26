import urllib.request
from bs4 import BeautifulSoup

url = "http://py4e-data.dr-chuck.net/known_by_Bradlie.html"

count = 7
position = 18

for i in range(count):
    print("Retrieving:", url)

    html = urllib.request.urlopen(url).read()

    soup = BeautifulSoup(html, "html.parser")

    tags = soup('a')

    tag = tags[position - 1]

    url = tag.get('href', None)

    name = tag.text

print("Answer:", name)