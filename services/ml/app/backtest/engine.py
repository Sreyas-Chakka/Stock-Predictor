import pandas as pd
import numpy as np
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class BacktestConfig:
    """Configuration for backtesting."""
    initial_capital: float = 10000.0
    prediction_threshold: float = 0.55
    transaction_cost: float = 0.001  # 0.1%
    slippage: float = 0.0005  # 0.05%
    stop_loss: Optional[float] = None  # e.g., 0.05 for 5%
    position_size: float = 1.0  # fraction of capital to use per trade


class BacktestEngine:
    """Backtesting engine for trading strategies."""
    
    def __init__(self, config: BacktestConfig):
        self.config = config
        self.trades: List[Dict] = []
        self.equity_curve: List[Dict] = []
        
    def run(
        self,
        df: pd.DataFrame,
        predictions: pd.DataFrame
    ) -> Dict:
        """
        Run backtest with predictions.
        
        Args:
            df: DataFrame with OHLCV data
            predictions: DataFrame with columns [date, probability_up, predicted_direction]
        
        Returns:
            Dictionary with backtest results
        """
        # Merge predictions with price data
        df = df.copy()
        df = df.merge(predictions, on='date', how='inner')
        df = df.sort_values('date').reset_index(drop=True)
        
        capital = self.config.initial_capital
        position = 0  # 0 = no position, 1 = long
        entry_price = 0
        
        self.trades = []
        self.equity_curve = []
        
        for i in range(len(df)):
            row = df.iloc[i]
            date = row['date']
            close_price = row['close']
            prob_up = row['probability_up']
            
            # Track equity
            equity = capital + (position * (close_price - entry_price) * (capital / entry_price) if position else 0)
            self.equity_curve.append({
                'date': date.strftime('%Y-%m-%d') if hasattr(date, 'strftime') else str(date),
                'equity': equity
            })
            
            # Check stop loss
            if position and self.config.stop_loss:
                loss_pct = (close_price - entry_price) / entry_price
                if loss_pct <= -self.config.stop_loss:
                    # Exit position due to stop loss
                    capital = self._execute_trade(
                        capital, position, entry_price, close_price, date, 'STOP_LOSS'
                    )
                    position = 0
                    continue
            
            # Trading logic
            if position == 0:
                # Look for entry signal
                if prob_up >= self.config.prediction_threshold:
                    # Enter long position
                    entry_price = close_price * (1 + self.config.slippage)
                    position = 1
                    self.trades.append({
                        'date': date,
                        'action': 'BUY',
                        'price': entry_price,
                        'probability': prob_up
                    })
            else:
                # Look for exit signal
                if prob_up < 0.5:  # Exit when probability drops below 50%
                    # Exit long position
                    capital = self._execute_trade(
                        capital, position, entry_price, close_price, date, 'SELL'
                    )
                    position = 0
        
        # Close any open position at the end
        if position:
            final_price = df.iloc[-1]['close']
            capital = self._execute_trade(
                capital, position, entry_price, final_price, df.iloc[-1]['date'], 'CLOSE'
            )
        
        # Calculate metrics
        results = self._calculate_metrics(df)
        results['equity_curve'] = self.equity_curve
        results['trades'] = self.trades
        
        return results
    
    def _execute_trade(
        self,
        capital: float,
        position: int,
        entry_price: float,
        exit_price: float,
        date,
        action: str
    ) -> float:
        """Execute a trade and update capital."""
        exit_price_adj = exit_price * (1 - self.config.slippage)
        
        # Calculate profit/loss
        pnl_pct = (exit_price_adj - entry_price) / entry_price
        transaction_cost_total = self.config.transaction_cost * 2  # Entry + exit
        net_pnl_pct = pnl_pct - transaction_cost_total
        
        # Update capital
        new_capital = capital * (1 + net_pnl_pct * self.config.position_size)
        
        self.trades.append({
            'date': date,
            'action': action,
            'price': exit_price_adj,
            'pnl_pct': net_pnl_pct,
            'capital': new_capital
        })
        
        return new_capital
    
    def _calculate_metrics(self, df: pd.DataFrame) -> Dict:
        """Calculate performance metrics."""
        initial = self.config.initial_capital
        final = self.equity_curve[-1]['equity'] if self.equity_curve else initial
        
        # Total return
        total_return = (final - initial) / initial
        
        # CAGR
        start_date = pd.to_datetime(df.iloc[0]['date'])
        end_date = pd.to_datetime(df.iloc[-1]['date'])
        years = (end_date - start_date).days / 365.25
        cagr = (final / initial) ** (1 / years) - 1 if years > 0 else 0
        
        # Sharpe ratio
        equity_series = pd.Series([e['equity'] for e in self.equity_curve])
        returns = equity_series.pct_change().dropna()
        sharpe = (returns.mean() / returns.std()) * np.sqrt(252) if returns.std() > 0 else 0
        
        # Max drawdown
        cumulative = equity_series
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        max_drawdown = drawdown.min()
        
        # Win rate
        winning_trades = [t for t in self.trades if 'pnl_pct' in t and t['pnl_pct'] > 0]
        total_trades = len([t for t in self.trades if 'pnl_pct' in t])
        win_rate = len(winning_trades) / total_trades if total_trades > 0 else 0
        
        return {
            'initial_capital': initial,
            'final_capital': final,
            'total_return': total_return,
            'cagr': cagr,
            'sharpe_ratio': sharpe,
            'max_drawdown': max_drawdown,
            'win_rate': win_rate,
            'total_trades': total_trades
        }


def run_backtest(
    price_data: pd.DataFrame,
    predictions: pd.DataFrame,
    config: BacktestConfig
) -> Dict:
    """
    Convenience function to run a backtest.
    
    Args:
        price_data: DataFrame with OHLCV data
        predictions: DataFrame with predictions
        config: BacktestConfig object
    
    Returns:
        Dictionary with backtest results
    """
    engine = BacktestEngine(config)
    return engine.run(price_data, predictions)
