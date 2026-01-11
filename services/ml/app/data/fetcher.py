import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session
from app.models.db_models import MarketData
import uuid


def fetch_stock_data(
    ticker: str,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Optional[Session] = None
) -> pd.DataFrame:
    """
    Fetch stock data from Yahoo Finance and optionally cache to database.
    """
    if not start_date:
        start_date = (datetime.now() - timedelta(days=365 * 2)).strftime("%Y-%m-%d")
    if not end_date:
        end_date = datetime.now().strftime("%Y-%m-%d")
    
    # Fetch from Yahoo Finance
    stock = yf.Ticker(ticker)
    df = stock.history(start=start_date, end=end_date)
    
    if df.empty:
        raise ValueError(f"No data found for ticker {ticker}")
    
    # Clean column names
    df.columns = [col.lower() for col in df.columns]
    df = df.reset_index()
    df['date'] = pd.to_datetime(df['date'])
    
    # Cache to database if session provided
    if db:
        for _, row in df.iterrows():
            market_data = MarketData(
                id=str(uuid.uuid4()),
                ticker=ticker.upper(),
                date=row['date'],
                open=row['open'],
                high=row['high'],
                low=row['low'],
                close=row['close'],
                volume=int(row['volume'])
            )
            # Use upsert logic
            existing = db.query(MarketData).filter(
                MarketData.ticker == ticker.upper(),
                MarketData.date == row['date']
            ).first()
            
            if not existing:
                db.add(market_data)
        
        db.commit()
    
    return df


def get_cached_data(ticker: str, start_date: str, end_date: str, db: Session) -> Optional[pd.DataFrame]:
    """
    Retrieve cached market data from database.
    """
    data = db.query(MarketData).filter(
        MarketData.ticker == ticker.upper(),
        MarketData.date >= start_date,
        MarketData.date <= end_date
    ).order_by(MarketData.date).all()
    
    if not data:
        return None
    
    df = pd.DataFrame([{
        'date': d.date,
        'open': d.open,
        'high': d.high,
        'low': d.low,
        'close': d.close,
        'volume': d.volume
    } for d in data])
    
    return df


def get_stock_data(
    ticker: str,
    start_date: str,
    end_date: str,
    db: Session,
    use_cache: bool = True
) -> pd.DataFrame:
    """
    Get stock data with caching strategy.
    """
    if use_cache:
        cached_df = get_cached_data(ticker, start_date, end_date, db)
        if cached_df is not None and len(cached_df) > 0:
            return cached_df
    
    # Fetch fresh data
    return fetch_stock_data(ticker, start_date, end_date, db)
