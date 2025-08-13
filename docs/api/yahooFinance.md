# lib.yahooFinance

Yahoo Finance helpers (legacy endpoints).

## parseStr(s)
Best-effort parser converting quoted strings, N/A, M/B suffixes, or floats.

## class HistData(autoAdjust=True)
Manages multi-symbol historic data in a legacy pandas WidePanel.
- load(dataFile)
- save(dataFile)
- downloadData(symbols='all')
- getDataFrame(field='close') -> DataFrame slice
- symbols property

## getQuote(symbols)
Return current quotes for one or more symbols as a DataFrame with columns:
['last','change_pct','PE','time','short_ratio','prev_close','eps','market_cap']
```python
from lib.yahooFinance import getQuote
print(getQuote(['SPY','AAPL']))
```

## getHistoricData(symbols, sDate=(1990,1,1), eDate=today, adjust=False)
- For a string symbol: returns OHLCV(+adj_close) DataFrame
- For a list: returns WidePanel of DataFrames
```python
from lib.yahooFinance import getHistoricData
spy = getHistoricData('SPY', sDate=(2014,1,1), adjust=True)
```

## getSymbolData(symbol, sDate, eDate, adjust=False, verbose=True)
Download single-symbol DataFrame.

## getScreenerSymbols(fileName)
Parse a CSV saved from Yahoo stock screener into a list of symbols.

Note:
- Yahoo ichart endpoints used here are deprecated; modern environments may require alternate data sources.