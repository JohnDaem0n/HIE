import requests
import os

class CoinbaseService:
    BASE_URL = "https://api.coinbase.com/v2"

    def __init__(self):
        self.api_key = os.getenv("COINBASE_API_KEY")
        self.api_secret = os.getenv("COINBASE_API_SECRET")

    async def execute_trade(self, pair, side, quantity):
        """
        Execute a trade on Coinbase Advanced Trade.
        """
        url = f"{self.BASE_URL}/trade"
        payload = {"pair": pair, "side": side, "quantity": quantity}
        headers = {"Authorization": f"Bearer {self.api_key}"}

        response = requests.post(url, json=payload, headers=headers)
        if response.status_code != 200:
            raise Exception(f"Coinbase trade failed: {response.text}")

        return response.json()
