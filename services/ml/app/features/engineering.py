import pandas as pd
import numpy as np
from typing import Tuple


def calculate_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate various return metrics."""
    df = df.copy()
    df['returns'] = df['close'].pct_change()
    df['log_returns'] = np.log(df['close'] / df['close'].shift(1))
    return df


def calculate_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate moving averages."""
    df = df.copy()
    df['ma_5'] = df['close'].rolling(window=5).mean()
    df['ma_10'] = df['close'].rolling(window=10).mean()
    df['ma_20'] = df['close'].rolling(window=20).mean()
    df['ma_50'] = df['close'].rolling(window=50).mean()
    
    # Moving average crossovers
    df['ma_5_10_cross'] = (df['ma_5'] - df['ma_10']) / df['close']
    df['ma_10_20_cross'] = (df['ma_10'] - df['ma_20']) / df['close']
    
    return df


def calculate_volatility(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate volatility metrics."""
    df = df.copy()
    df['volatility_5'] = df['returns'].rolling(window=5).std()
    df['volatility_10'] = df['returns'].rolling(window=10).std()
    df['volatility_20'] = df['returns'].rolling(window=20).std()
    
    # Intraday volatility
    df['high_low_ratio'] = (df['high'] - df['low']) / df['close']
    
    return df


def calculate_rsi(df: pd.DataFrame, period: int = 14) -> pd.DataFrame:
    """Calculate Relative Strength Index."""
    df = df.copy()
    delta = df['close'].diff()
    
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    
    rs = gain / loss
    df['rsi'] = 100 - (100 / (1 + rs))
    
    return df


def calculate_macd(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate MACD indicator."""
    df = df.copy()
    
    # MACD line
    exp1 = df['close'].ewm(span=12, adjust=False).mean()
    exp2 = df['close'].ewm(span=26, adjust=False).mean()
    df['macd'] = exp1 - exp2
    
    # Signal line
    df['macd_signal'] = df['macd'].ewm(span=9, adjust=False).mean()
    
    # MACD histogram
    df['macd_hist'] = df['macd'] - df['macd_signal']
    
    return df


def calculate_bollinger_bands(df: pd.DataFrame, period: int = 20) -> pd.DataFrame:
    """Calculate Bollinger Bands."""
    df = df.copy()
    
    df['bb_middle'] = df['close'].rolling(window=period).mean()
    std = df['close'].rolling(window=period).std()
    df['bb_upper'] = df['bb_middle'] + (2 * std)
    df['bb_lower'] = df['bb_middle'] - (2 * std)
    
    # Bollinger Band width and position
    df['bb_width'] = (df['bb_upper'] - df['bb_lower']) / df['bb_middle']
    df['bb_position'] = (df['close'] - df['bb_lower']) / (df['bb_upper'] - df['bb_lower'])
    
    return df


def calculate_momentum(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate momentum indicators."""
    df = df.copy()
    
    # Price momentum
    df['momentum_1'] = df['close'].pct_change(1)
    df['momentum_5'] = df['close'].pct_change(5)
    df['momentum_10'] = df['close'].pct_change(10)
    df['momentum_20'] = df['close'].pct_change(20)
    
    return df


def calculate_volume_features(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate volume-based features."""
    df = df.copy()
    
    df['volume_ma_5'] = df['volume'].rolling(window=5).mean()
    df['volume_ma_10'] = df['volume'].rolling(window=10).mean()
    df['volume_ratio'] = df['volume'] / df['volume_ma_10']
    
    # On-Balance Volume (OBV)
    df['obv'] = (np.sign(df['close'].diff()) * df['volume']).fillna(0).cumsum()
    df['obv_ma'] = df['obv'].rolling(window=10).mean()
    
    return df


def create_target(df: pd.DataFrame) -> pd.DataFrame:
    """Create target variable: next-day direction."""
    df = df.copy()
    df['target'] = (df['close'].shift(-1) > df['close']).astype(int)
    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply all feature engineering transformations.
    No lookahead bias - all features use only past data.
    """
    df = df.copy()
    
    # Apply all feature calculations
    df = calculate_returns(df)
    df = calculate_moving_averages(df)
    df = calculate_volatility(df)
    df = calculate_rsi(df)
    df = calculate_macd(df)
    df = calculate_bollinger_bands(df)
    df = calculate_momentum(df)
    df = calculate_volume_features(df)
    df = create_target(df)
    
    return df


def get_feature_columns() -> list:
    """Return list of feature columns to use for modeling."""
    return [
        'returns', 'log_returns',
        'ma_5', 'ma_10', 'ma_20', 'ma_50',
        'ma_5_10_cross', 'ma_10_20_cross',
        'volatility_5', 'volatility_10', 'volatility_20',
        'high_low_ratio',
        'rsi',
        'macd', 'macd_signal', 'macd_hist',
        'bb_width', 'bb_position',
        'momentum_1', 'momentum_5', 'momentum_10', 'momentum_20',
        'volume_ratio', 'obv_ma'
    ]


def prepare_ml_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Prepare data for machine learning.
    Returns features and target, dropping NaN values.
    """
    feature_cols = get_feature_columns()
    
    # Drop rows with NaN (from rolling windows and target shift)
    df_clean = df.dropna()
    
    if len(df_clean) == 0:
        raise ValueError("No valid data after feature engineering")
    
    X = df_clean[feature_cols]
    y = df_clean['target']
    
    return X, y
