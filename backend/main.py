from fastapi import FastAPI
from routes import sentiment, trade, rebalance

app = FastAPI()

# Include routers
app.include_router(sentiment.router, prefix='/sentiment', tags=['Sentiment Analysis'])
app.include_router(trade.router, prefix='/trade', tags=['Trading'])
app.include_router(rebalance.router, prefix='/rebalance', tags=['Portfolio Rebalancing'])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Hybrid Investment Ecosystem API!"}
