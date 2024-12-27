import praw
import os

class RedditService:
    def __init__(self):
        self.reddit = praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent=os.getenv("REDDIT_USER_AGENT"),
    )
        
    def fetch_subreddit_posts(self, subreddit, limit=10):
        """
        Fetch recent posts from a subreddit.
        """
        posts = []
        for submission in self.reddit.subreddit(subreddit).hot(limit=limit):
            posts.append({
                "title": submission.title,
                "score": submission.score,
                "comments": submission.num_comments,
            })
        return posts