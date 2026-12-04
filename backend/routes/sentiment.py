from fastapi import APIRouter
from services.twitter_service import TwitterSentimentService

router = APIRouter()

@router.get('/sentiment')
async def fetch_sentiment(query: str):
    """
    Fetch sentiment analysis for a query from Twitter data. 
    """
    sentiment = await TwitterSentimentService().analyze_sentiment(query)
    return {'query': query, 'sentiment': sentiment}