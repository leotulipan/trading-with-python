# lib.classes

Worker classes for symbols, portfolios, and spreads.

## class Symbol(name)
Represents a tradable symbol. Interfaces with Yahoo data.
- name: symbol string

Attributes:
- ohlc: historic OHLC DataFrame after download

Methods:
- downloadHistData(startDate=(2010,1,1), endDate=today, source='yahoo')
- histData(column='adj_close') -> DataFrame with single column named after symbol
- dayReturns property: close-close returns Series

Example:
```python
from lib.classes import Symbol
s = Symbol('SPY')
s.downloadHistData()
print(s.histData('adj_close').tail())
```

## class Portfolio(histPrice, name='')
Portfolio built from historic prices for multiple symbols.
- histPrice: DataFrame with symbols as columns

Key properties:
- symbols: list of symbols
- returns: capital-weighted daily returns Series
- value: portfolio market value Series

Key methods:
- setHistPrice(histPrice)
- setShares(shares)
- setCapital(capital)
- calculateStatistics(other=None) -> Series with micro/macro ranks, last, and optional correlation

Example:
```python
from lib.classes import Portfolio
p = Portfolio(histPrice_df, name='MyPort')
p.setCapital([100, 200, 300])
print(p.value.tail())
```

## class Spread(stock, hedge, beta=None)
Two-leg pairs spread between stock and hedge (both as symbols or Series).
- estimateBeta(plotOn=False)
- calculateShares(bet)
- spread property: weighted daily returns Series
- getQuote(): fetch last prices via Yahoo
- name property: 'STOCK_HEDGE'

Example:
```python
from lib.classes import Spread
sp = Spread('SPY', 'IWM')
print('Beta:', sp.beta)
print(sp.spread.tail())
```