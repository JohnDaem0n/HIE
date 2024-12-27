import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

BINANCE_API_KEY = os.getenv('BINANCE_API_KEY')
BINANCE_SECRET = os.getenv('BINANCE_SECRET')

client = Client(BINANCE_API_KEY, BINANCE_SECRET)

def execute_trade(pair: str, side: str, quantity: float):
    try:
        if side == 'buy':
            order = client.order_market_buy(symbol=pair, quantity=quantity)
        elif side == 'sell':
            order = client.order_market_sell(symbole=pair, quantity=quantity)
        return order
    except Exception as e:
        return {'error': str(e)}
