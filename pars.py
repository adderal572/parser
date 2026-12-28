import requests
from bs4 import BeautifulSoup

hui = "https://api.github.com"
headers = {"User-Agent": "Mozilla/5.0"}

r = requests.get(hui, headers=headers, timeout=10)
r.raise_for_status()

soup = BeautifulSoup(r.text, "html.parser")

for a in soup.find_all("a", href=True):
    print(a["href"], "-", a.get_text(strip=True))
