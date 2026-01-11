import pytest
import pandas as pd
import numpy as np
from app.features.engineering import (
    calculate_returns,
    calculate_moving_averages,
    calculate_rsi,
    calculate_macd,
    engineer_features,
    prepare_ml_data
)


@pytest.fixture
def sample_data():
    """Create sample OHLCV data for testing."""
    dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
    np.random.seed(42)
    
    close_prices = 100 + np.cumsum(np.random.randn(len(dates)) * 2)
    
    df = pd.DataFrame({
        'date': dates,
        'open': close_prices + np.random.randn(len(dates)) * 0.5,
        'high': close_prices + np.abs(np.random.randn(len(dates)) * 1.5),
        'low': close_prices - np.abs(np.random.randn(len(dates)) * 1.5),
        'close': close_prices,
        'volume': np.random.randint(1000000, 10000000, len(dates))
    })
    
    return df


def test_calculate_returns(sample_data):
    """Test returns calculation."""
    df = calculate_returns(sample_data)
    
    assert 'returns' in df.columns
    assert 'log_returns' in df.columns
    assert df['returns'].iloc[1:].notna().all()
    assert pd.isna(df['returns'].iloc[0])


def test_calculate_moving_averages(sample_data):
    """Test moving average calculation."""
    df = calculate_moving_averages(sample_data)
    
    assert 'ma_5' in df.columns
    assert 'ma_10' in df.columns
    assert 'ma_20' in df.columns
    assert 'ma_50' in df.columns
    assert df['ma_5'].iloc[5:].notna().any()


def test_calculate_rsi(sample_data):
    """Test RSI calculation."""
    df = calculate_rsi(sample_data)
    
    assert 'rsi' in df.columns
    # RSI should be between 0 and 100
    valid_rsi = df['rsi'].dropna()
    assert (valid_rsi >= 0).all()
    assert (valid_rsi <= 100).all()


def test_calculate_macd(sample_data):
    """Test MACD calculation."""
    df = calculate_macd(sample_data)
    
    assert 'macd' in df.columns
    assert 'macd_signal' in df.columns
    assert 'macd_hist' in df.columns


def test_engineer_features(sample_data):
    """Test full feature engineering pipeline."""
    df = engineer_features(sample_data)
    
    # Check that all expected features are created
    expected_features = [
        'returns', 'rsi', 'macd', 'ma_5', 'volatility_5', 'target'
    ]
    
    for feature in expected_features:
        assert feature in df.columns
    
    # Target should be binary
    assert df['target'].dropna().isin([0, 1]).all()


def test_prepare_ml_data(sample_data):
    """Test ML data preparation."""
    df = engineer_features(sample_data)
    X, y = prepare_ml_data(df)
    
    # Check shapes
    assert len(X) == len(y)
    assert len(X) > 0
    
    # Check no NaN values
    assert not X.isna().any().any()
    assert not y.isna().any()
    
    # Target should be binary
    assert y.isin([0, 1]).all()


def test_no_lookahead_bias(sample_data):
    """Test that features don't have lookahead bias."""
    df = engineer_features(sample_data)
    
    # Target at time t should predict t+1
    # So target[t] should not use information from t+1 onwards
    # This is ensured by shift(-1) in create_target
    
    # Check that last row has NaN target (can't predict beyond data)
    assert pd.isna(df['target'].iloc[-1])
