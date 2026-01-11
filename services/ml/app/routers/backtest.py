from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.schemas import BacktestRequest, BacktestResponse
from app.data.fetcher import get_stock_data
from app.features.engineering import engineer_features, prepare_ml_data
from app.ml.models import StockPredictor
from app.backtest.engine import BacktestEngine, BacktestConfig
import pandas as pd
from datetime import datetime

router = APIRouter()


@router.post("/run", response_model=BacktestResponse)
async def run_backtest(
    request: BacktestRequest,
    db: Session = Depends(get_db)
):
    """Run backtest for a ticker with user settings."""
    ticker = request.ticker.upper()
    
    try:
        # Fetch historical data
        df = get_stock_data(ticker, request.start_date, request.end_date, db)
        
        if len(df) < 100:
            raise HTTPException(
                status_code=400,
                detail="Insufficient data for backtesting. Need at least 100 days."
            )
        
        # Engineer features
        df_features = engineer_features(df)
        X, y = prepare_ml_data(df_features)
        
        # Split into train and test
        train_size = int(len(X) * 0.7)
        X_train, X_test = X[:train_size], X[train_size:]
        y_train, y_test = y[:train_size], y[train_size:]
        
        # Train model
        predictor = StockPredictor(model_type="gradient_boosting")
        predictor.train(X_train, y_train)
        
        # Generate predictions for test period
        test_probs = predictor.predict_proba(X_test)
        
        # Create predictions dataframe
        test_df = df_features.iloc[train_size:].copy()
        test_df = test_df.dropna()
        test_df = test_df.tail(len(test_probs))
        
        predictions = pd.DataFrame({
            'date': test_df['date'].values,
            'probability_up': test_probs[:, 1],
            'predicted_direction': ['UP' if p > 0.5 else 'DOWN' for p in test_probs[:, 1]]
        })
        
        # Configure backtest
        config = BacktestConfig(
            initial_capital=request.initial_capital,
            prediction_threshold=request.prediction_threshold,
            transaction_cost=request.transaction_cost,
            slippage=request.slippage,
            stop_loss=request.stop_loss
        )
        
        # Run backtest
        engine = BacktestEngine(config)
        results = engine.run(test_df[['date', 'close', 'open', 'high', 'low']], predictions)
        
        # Format response
        response = BacktestResponse(
            ticker=ticker,
            start_date=request.start_date,
            end_date=request.end_date,
            initial_capital=results['initial_capital'],
            final_capital=results['final_capital'],
            total_return=results['total_return'],
            cagr=results['cagr'],
            sharpe_ratio=results['sharpe_ratio'],
            max_drawdown=results['max_drawdown'],
            win_rate=results['win_rate'],
            total_trades=results['total_trades'],
            equity_curve=results['equity_curve'],
            model_type=predictor.model_type,
            model_version=predictor.model_version
        )
        
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error running backtest: {str(e)}")


@router.get("/results/{ticker}")
async def get_backtest_results(
    ticker: str,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get historical backtest results for a ticker."""
    # This would query saved backtest results from the database
    # For now, return empty list
    return {"results": []}
