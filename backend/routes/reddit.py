from backend.services import reddit_service
from fastapi import APIRouter
from services.reddit_service import RedditService

router = APIRouter()

@router.get("/reddit")
async def fetch_reddit_sentiment(subreddit: str, limit: int = 10):
    """
    Fetch sentiment analysis for a subreddit.
    """
    RedditService = RedditService()
    posts = reddit_service.fetch_subreddit_posts(subreddit, limit)
    return {"subreddit": subreddit, "posts": posts}