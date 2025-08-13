# lib.functions

Utility functions for analytics, plotting, statistics, and IO.

## nans(shape, dtype=float)
Create a NumPy array filled with NaNs.
```python
from lib.functions import nans
arr = nans((3, 2))
```

## plotCorrelationMatrix(price, thresh=None)
Plot a correlation matrix heatmap for a price DataFrame.
- price: DataFrame of prices (columns = symbols)
- thresh: optional threshold; if provided, plots boolean matrix of correlations > thresh
```python
from lib.functions import plotCorrelationMatrix
corr = plotCorrelationMatrix(price_df, thresh=0.7)
```

## pca(A)
Principal Components Analysis on a DataFrame A (rows=observations, cols=variables).
Returns (coeff, transform, latent).
```python
from lib.functions import pca
coeff, transform, latent = pca(df)
```

## pos2pnl(price, position, ibTransactionCost=False)
Compute portfolio PnL given price and position history.
- price: Series or DataFrame
- position: Series/DataFrame of shares
- ibTransactionCost: if True, applies $0.005/share cost with $1 minimum
Returns a DataFrame with columns: cash, stock, tc, total.
```python
from lib.functions import pos2pnl
port = pos2pnl(price_series, position_series, ibTransactionCost=True)
```

## tradeBracket(price, entryBar, maxTradeLength, bracket)
Simulate trading a symmetric bracket on a price Series.
Returns (priceDelta, exitBar).
```python
from lib.functions import tradeBracket
pdelta, exit_bar = tradeBracket(price_series, entryBar=100, maxTradeLength=50, bracket=0.5)
```

## estimateBeta(priceY, priceX, algo='standard')
Estimate beta of Y vs X with algorithms: 'standard', 'log', 'returns'.
```python
from lib.functions import estimateBeta
beta = estimateBeta(priceY, priceX, algo='standard')
```

## estimateVolatility(ohlc, N=10, algo='YangZhang')
Estimate annualized volatility using 'YangZhang' or 'CC'. Returns percentage values.
```python
from lib.functions import estimateVolatility
vol = estimateVolatility(ohlc_df, N=20, algo='YangZhang')
```

## rank(current, past)
Relative rank of a value against a Series.
```python
from lib.functions import rank
r = rank(current_value, past_series)
```

## returns(df) and logReturns(df)
Simple and log returns.
```python
from lib.functions import returns, logReturns
ret = returns(price_series)
logret = logReturns(price_series)
```

## dateTimeToDate(idx)
Convert a DatetimeIndex to list of dates.

## readBiggerScreener(fName)
Import data from a Bigger Capital screener CSV into a DataFrame.

## sharpe(pnl)
Annualized Sharpe ratio: sqrt(250) * mean/std of pnl Series.

## drawdown(s)
Compute drawdown and drawdown duration for a price or cumulative PnL vector.
Returns (drawdown, duration) as Series if input is Series.
```python
from lib.functions import drawdown
dd, dur = drawdown(pnl_series)
```

## profitRatio(pnl)
Sum(pnl)/max drawdown. Accepts Series or DataFrame.

## candlestick(df, width=0.5, colorup='b', colordown='r')
Plot a basic candlestick chart for OHLC DataFrame columns: open, high, low, close.

## datetime2matlab(t)
Convert Python datetime to MATLAB numeric timestamp.

## getDataSources(fName=None)
Read data source directories per host from an INI file (default 'datasources.ini').
Returns a dict of name->path.

---

Tips:
- pandas rolling_* functions used here are from older pandas versions. For modern versions, use .rolling().sum(), etc.
- Many plotting functions use matplotlib stateful APIs; call plt.show() in scripts to display windows when running outside notebooks.