import requests
from bs4 import BeautifulSoup
import json

response = requests.get("https://www.creditcards.com/best-credit-cards/")

soup = BeautifulSoup(response.text, "html.parser")


product = soup.find_all("article", class_="product-box")

cards_data = []

for card in product:
    name = card.find("h2", class_="product-box__title")
    bonus = card.find(attrs={"data-signup-bonus": True})
    
    if bonus is None:
        sub = "No Bonus"
    else:
        sub = bonus.text.strip()
    card = {
        "name": name.text.strip(),
        
        "bonus": sub
    }
    cards_data.append(card)

with open("cards.json", "w") as f:
    json.dump(cards_data, f, ensure_ascii=False, indent=2)

print(cards_data)
