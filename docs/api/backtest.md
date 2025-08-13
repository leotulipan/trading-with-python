# lib.backtest

Vectorized backtesting utilities.

## tradeBracket(price, entryBar, upper=None, lower=None, timeout=None)
Trade a bracket on a NumPy price array starting at entryBar.
Returns (exitPrice, barsHeld).
```python
import numpy as np
from lib.backtest import tradeBracket
p = np.array(price_series.values)
exit_price, bars = tradeBracket(p, entryBar=100, upper=p[100]*1.02, lower=p[100]*0.98, timeout=50)
```

## class Backtest(price, signal, signalType='capital', initialCash=0, roundShares=True)
Vectorized single-asset backtest on pandas Series.
- price: Series of instrument price
- signal: Series of either capital allocation ('capital') or shares ('shares')
- signalType: 'capital' or 'shares'
- initialCash: starting cash
- roundShares: round to integers when using 'capital'

Properties:
- sharpe: annualized Sharpe of daily PnL changes on non-zero position days
- pnl: PnL Series

Methods:
- plotTrades(): plot price with markers for long/short positions

Example:
```python
import pandas as pd
from lib.backtest import Backtest

price = spy['close']
# Long 1000 USD every time price crosses above its 20-day SMA, flat when below
sma = price.rolling(20).mean()
signal_capital = pd.Series(0, index=price.index)
signal_capital[price > sma] = 1000
bt = Backtest(price, signal_capital, signalType='capital', initialCash=0)
print('Sharpe:', bt.sharpe)
bt.plotTrades()
```

## ProgressBar(iterations)
Simple console progress bar. Use animate(i) in loops.

## sharpe(pnl)
Helper function identical to lib.functions.sharpe.