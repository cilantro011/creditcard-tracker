from flask import Flask, render_template
import json

app = Flask(__name__)

@app.route("/")

def home():
    with open("cards.json", "r") as f:
        cards_data = json.load(f)
        return render_template("index.html", cards=cards_data)

if __name__ == "__main__":
    app.run(debug=True, port = 5001)