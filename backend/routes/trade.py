from http.client import HTTPException
from fastapi import APIRouter
from services.coinbaseadv_service import CoinbaseService

router = APIRouter()

@router.post("/trade")
async def execute_trade(pair: str, side: str, quantity: float):
    """
    Execute trade using Coinbase Advanced Trade API.
    """
    try:
        result = await CoinbaseService().execute_trade(pair, side, quantity)
        return {'success': True, 'details': result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
