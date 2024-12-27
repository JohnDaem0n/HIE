from pydantic import BaseModel

class TradeModel(BaseModel):
    pair: str
    side: str
    quantity: str

class SentimentRequest(BaseModel):
    query: str
    