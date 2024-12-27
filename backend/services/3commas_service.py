import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('3COMMAS_API_KEY')

def rebalance_portfolio():
    # Example implementation for rebalancing
    url = 'https://api.3commas.io/public/api/v1/bots'
    headers = {'Autorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response.json()
    