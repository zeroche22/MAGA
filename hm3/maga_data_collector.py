import os
import requests
import logging
from flask import Flask, render_template_string

COIN_ID = 'maga'
PORT = int(os.environ.get("PORT", 2222))

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger()

app = Flask(__name__)

def get_crypto_price():
    """Запитує ціну з API тільки в момент виклику"""
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={COIN_ID}&vs_currencies=usd"
        response = requests.get(url, timeout=10)
        data = response.json()
        if COIN_ID in data:
            price = data[COIN_ID]['usd']
            logger.info(f"Ціна {COIN_ID} успішно отримана: ${price}")
            return f"${price}"
        return "Ціна не знайдена"
    except Exception as e:
        logger.error(f"Помилка API: {e}")
        return "Помилка підключення"

@app.route('/')
def index():
    current_price = get_crypto_price()
    
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>MAGA Price Tracker</title>
        <meta charset="utf-8">
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; text-align: center; padding-top: 100px; background: #121212; color: white; }
            .container { background: #1e1e1e; padding: 40px; border-radius: 20px; display: inline-block; box-shadow: 0 10px 30px rgba(0,0,0,0.5); border: 1px solid #333; }
            h1 { color: #ff4500; margin-bottom: 10px; }
            .price { font-size: 48px; font-weight: bold; color: #00ff00; margin: 20px 0; }
            button { padding: 15px 30px; font-size: 18px; cursor: pointer; background: #ff4500; color: white; border: none; border-radius: 10px; transition: 0.3s; }
            button:hover { background: #ff5722; transform: scale(1.05); }
            .info { color: #888; font-size: 14px; margin-top: 20px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>{{ coin_id|upper }} Tracker</h1>
            <div class="price">{{ price }}</div>
            <form action="/">
                <button type="submit">ОНОВИТИ ЦІНУ</button>
            </form>
            <p class="info">Дані оновлюються лише за вашим запитом (CoinGecko API)</p>
        </div>
    </body>
    </html>
    """
    return render_template_string(html_template, coin_id=COIN_ID, price=current_price)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT)
