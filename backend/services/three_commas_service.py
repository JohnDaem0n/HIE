import os
import httpx
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ThreeCommasService:
    def __init__(self):
        self.api_key = os.getenv('3COMMAS_API_KEY') 
        self.base_url = 'https://api.3commas.io/public/api/v1'

        if not self.api_key:
            raise ValueError('3COMMAS_API_KEY is not set in the environment variables')
        
    async def rebalance(self, portfolio_id: str) -> dict:
        """
        Trigger portfolio rebalancing via the 3Commas API.
        :param portfolio_id: ID of the portfolio to rebalance
        :return: API response as a dictionary
        """
        url = f'{self.base_url}/portfolio/rebalance'
        headers = {'Authorization': f'Bearer {self.api_key}'}
        payload = {'portfolio_id': portfolio_id}

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(url, headers=headers, json=payload)
                response.raise_for_status() # Raise HTTPError for bad responses (4xx, 5xx)
                return response.json()
            except httpx.HTTPError as e: 
                raise Exception(f'Failed to rebalance portfolio: {e}')
        
    async def get_bots(self) -> dict:
            """
            Fetch a list of bots from the 3Commas API.
            :return: API response as a dictionary
            """
            url = f'{self.base_url}/bots'
            headers = {'Authorization:' f'Bearer {self.api_key}'}

            async with httpx.AsyncClienct() as client:
                try: 
                    response = await client.get(url, headers=headers)
                    response.raise_for_status()
                    return response.json()
                except httpx.HTTPError as e:
                    raise Exception(f'Failed to fetch bots: {e}')    