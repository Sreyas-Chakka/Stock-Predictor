from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.schemas import MarketDataRequest
from app.data.fetcher import fetch_stock_data, get_cached_data
from datetime import datetime, timedelta

router = APIRouter()


@router.post("/fetch")
async def fetch_market_data(
    request: MarketDataRequest,
    db: Session = Depends(get_db)
):
    """Fetch and cache market data for a ticker."""
    ticker = request.ticker.upper()
    
    try:
        start_date = request.start_date or (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d")
        end_date = request.end_date or datetime.now().strftime("%Y-%m-%d")
        
        # Fetch data (will automatically cache to database)
        df = fetch_stock_data(ticker, start_date, end_date, db)
        
        return {
            "ticker": ticker,
            "start_date": start_date,
            "end_date": end_date,
            "rows": len(df),
            "message": "Data fetched and cached successfully"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching data: {str(e)}")


@router.get("/cached/{ticker}")
async def get_cached_market_data(
    ticker: str,
    start_date: str = None,
    end_date: str = None,
    db: Session = Depends(get_db)
):
    """Retrieve cached market data for a ticker."""
    ticker = ticker.upper()
    
    try:
        start = start_date or (datetime.now() - timedelta(days=365)).strftime("%Y-%m-%d")
        end = end_date or datetime.now().strftime("%Y-%m-%d")
        
        df = get_cached_data(ticker, start, end, db)
        
        if df is None or len(df) == 0:
            raise HTTPException(status_code=404, detail="No cached data found")
        
        return {
            "ticker": ticker,
            "data": df.to_dict(orient='records'),
            "rows": len(df)
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving data: {str(e)}")
