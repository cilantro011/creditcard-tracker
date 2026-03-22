import requests
from bs4 import BeautifulSoup

response = requests.get("https://www.creditcards.com/best-credit-cards/")

soup = BeautifulSoup(response.text, "html.parser")


product = soup.find_all("article", class_="product-box")

for card in product:
    name = card.find("h2", class_="product-box__title")
    bonus = card.find(attrs={"data-signup-bonus": True})
    print((name.text).strip())
    if(bonus is None):
        print("No bonus")
    else:
        print(bonus.text)
    print("---")
