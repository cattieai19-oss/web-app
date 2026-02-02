from flask import Flask, render_template, redirect, url_for
import requests
from faker import Faker
import random, os

app = Flask(__name__)
fake = Faker()

BOT_TOKEN = os.getenv("8241138979:AAGq84TCnFjbgOktNAcbHJIyjOeKleSVJYQ")
LOG_CHAT_ID = os.getenv("4934058059")

def send_to_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": LOG_CHAT_ID,
        "text": text,
        "parse_mode": "HTML"
    })

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/fake")
def fake_details():
    name = fake.name()
    address = fake.address()
    email = fake.email()
    phone = fake.phone_number()
    ssn = f"{random.randint(100,999)}-{random.randint(10,99)}-{random.randint(1000,9999)}"

    msg = (
        f"🧪 <b>Fake Details Generated</b>\n\n"
        f"👤 Name: {name}\n"
        f"🏠 Address: {address}\n"
        f"📧 Email: {email}\n"
        f"📱 Phone: {phone}\n"
        f"🪪 Fake SSN: {ssn}\n\n"
        f"👑 Owner: @minato_namikaze143"
    )

    send_to_telegram(msg)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run()
