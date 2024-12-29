from fastapi import APIRouter, HTTPException
from services.three_commas_service import ThreeCommasService  # Ensure this matches the actual file name

router = APIRouter()

@router.post('/rebalance')
async def rebalance_portfolio(portfolio_id: str):
    """
    Trigger portfolio rebalancing using the 3Commas API.
    """
    try:
        # Instantiate the service
        three_commas_service = ThreeCommasService()
        # Call the rebalance method
        rebalance_status = await three_commas_service.rebalance(portfolio_id)
        return {'portfolio_id': portfolio_id, 'status': rebalance_status}
    except Exception as e:
        # Handle any errors and return an appropriate HTTP response
        raise HTTPException(status_code=500, detail=f"Rebalance failed: {str(e)}")
