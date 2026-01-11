import pytest
import pandas as pd
import numpy as np
from app.backtest.engine import BacktestEngine, BacktestConfig, run_backtest


@pytest.fixture
def sample_backtest_data():
    """Create sample data for backtesting."""
    dates = pd.date_range(start='2023-01-01', end='2023-06-30', freq='D')
    np.random.seed(42)
    
    close_prices = 100 + np.cumsum(np.random.randn(len(dates)) * 2)
    
    price_df = pd.DataFrame({
        'date': dates,
        'open': close_prices + np.random.randn(len(dates)) * 0.5,
        'high': close_prices + np.abs(np.random.randn(len(dates)) * 1.5),
        'low': close_prices - np.abs(np.random.randn(len(dates)) * 1.5),
        'close': close_prices,
        'volume': np.random.randint(1000000, 10000000, len(dates))
    })
    
    # Create predictions (random for testing)
    predictions_df = pd.DataFrame({
        'date': dates,
        'probability_up': np.random.uniform(0.3, 0.9, len(dates)),
        'predicted_direction': np.random.choice(['UP', 'DOWN'], len(dates))
    })
    
    return price_df, predictions_df


def test_backtest_initialization():
    """Test backtest engine initialization."""
    config = BacktestConfig(
        initial_capital=10000,
        prediction_threshold=0.6,
        transaction_cost=0.001
    )
    
    engine = BacktestEngine(config)
    
    assert engine.config.initial_capital == 10000
    assert engine.config.prediction_threshold == 0.6
    assert len(engine.trades) == 0


def test_backtest_run(sample_backtest_data):
    """Test running a backtest."""
    price_df, predictions_df = sample_backtest_data
    
    config = BacktestConfig(
        initial_capital=10000,
        prediction_threshold=0.6,
        transaction_cost=0.001,
        slippage=0.0005
    )
    
    results = run_backtest(price_df, predictions_df, config)
    
    # Check that results contain expected keys
    assert 'initial_capital' in results
    assert 'final_capital' in results
    assert 'total_return' in results
    assert 'sharpe_ratio' in results
    assert 'max_drawdown' in results
    assert 'win_rate' in results
    assert 'total_trades' in results
    assert 'equity_curve' in results
    
    # Check types
    assert isinstance(results['total_return'], float)
    assert isinstance(results['sharpe_ratio'], float)
    assert isinstance(results['total_trades'], int)


def test_backtest_metrics_calculation(sample_backtest_data):
    """Test that backtest metrics are calculated correctly."""
    price_df, predictions_df = sample_backtest_data
    
    config = BacktestConfig(initial_capital=10000)
    results = run_backtest(price_df, predictions_df, config)
    
    # Max drawdown should be negative or zero
    assert results['max_drawdown'] <= 0
    
    # Win rate should be between 0 and 1
    assert 0 <= results['win_rate'] <= 1
    
    # Equity curve should have entries for each day
    assert len(results['equity_curve']) > 0


def test_backtest_with_stop_loss(sample_backtest_data):
    """Test backtesting with stop loss."""
    price_df, predictions_df = sample_backtest_data
    
    config = BacktestConfig(
        initial_capital=10000,
        stop_loss=0.05  # 5% stop loss
    )
    
    results = run_backtest(price_df, predictions_df, config)
    
    # Should still produce valid results
    assert results['initial_capital'] == 10000
    assert 'total_trades' in results


def test_transaction_costs_reduce_returns(sample_backtest_data):
    """Test that transaction costs reduce returns."""
    price_df, predictions_df = sample_backtest_data
    
    # Make predictions consistently bullish to ensure trades
    predictions_df['probability_up'] = 0.8
    
    # Run with no costs
    config_no_cost = BacktestConfig(
        initial_capital=10000,
        transaction_cost=0.0,
        slippage=0.0
    )
    results_no_cost = run_backtest(price_df, predictions_df, config_no_cost)
    
    # Run with costs
    config_with_cost = BacktestConfig(
        initial_capital=10000,
        transaction_cost=0.01,  # 1% cost
        slippage=0.005
    )
    results_with_cost = run_backtest(price_df, predictions_df, config_with_cost)
    
    # With costs should have lower or equal return
    # (might be equal if no trades were made)
    assert results_with_cost['total_return'] <= results_no_cost['total_return']
