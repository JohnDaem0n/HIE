from fastapi import APIRouter
from services.3commas_service import ThreeCommasService

router = APIRouter()

@router.post('/rebalance')
async def rebalance_portfolio(portfolio_id: str):
    """
    Trigger portfolio rebalancing using 3Commas API
    """
    rebalance_status = await ThreeCommasService().rebalance(portfolio_id)
    return {'portfolio_id': portfolio_id, 'status': rebalance_status}