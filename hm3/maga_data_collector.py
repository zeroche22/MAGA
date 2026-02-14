import time
import threading
import logging
import os
import subprocess
import requests
from flask import Flask

COIN_ID = 'maga'
PORT = 2222

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger()

app = Flask(__name__)

def get_crypto_price():
    try:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids={COIN_ID}&vs_currencies=usd"
        response = requests.get(url, timeout=10)
        data = response.json()
        price = data[COIN_ID]['usd']
        return float(price)
    except Exception as e:
        logger.error(f"API Error ({COIN_ID}): {e}")
        return None

def background_worker():
    while True:
        price = get_crypto_price()
        if price:
            logger.info(f"HEARTBEAT: Service is alive. {COIN_ID} Price: ${price}")
        else:
            logger.info(f"HEARTBEAT: Service is alive (No data for {COIN_ID})")
        time.sleep(60)

@app.route('/')
def logs():
    try:
        cmd = ['journalctl', '-u', 'maga', '-n', '100', '--no-pager', '--reverse']
        result = subprocess.check_output(cmd, text=True)
        html_content = f"""
        <html>
        <head><title>Crypto Monitor - {COIN_ID}</title></head>
        <body style="font-family: sans-serif; padding: 20px;">
            <h1>Monitor: {COIN_ID.upper()}</h1>
            <h3>Last 100 Logs:</h3>
            <pre style="background-color: #f4f4f4; padding: 15px; border-radius: 5px; overflow-x: auto;">{result}</pre>
        </body>
        </html>
        """
        return html_content
    except Exception as e:
        return f"<h3>Error reading logs: {e}</h3>"

@app.route('/kill')
def kill_process():
    logger.critical("!!! KILL command received. Service is restarting... !!!")
    os._exit(1)

if __name__ == '__main__':
    threading.Thread(target=background_worker, daemon=True).start()
    app.run(host='0.0.0.0', port=PORT)