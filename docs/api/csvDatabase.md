# lib.csvDatabase

CSV-based intraday data handlers.

## fileName2date(fName)
'VXX_YYYYMMDD.csv' -> date object.

## parseDateTime(dateTimeStr)
Parse '%Y%m%d %H:%M:%S' into datetime.

## loadCsv(fName)
Load CSV with first column as timestamp and remaining columns numeric.

## class HistDataCsv(symbol, dbDir, autoCreateDir=False)
- saveData(date, df, lowerCaseColumns=True)
- loadDate(date) -> DataFrame
- loadDates(dates) -> concatenated DataFrame with a progress bar
- createOHLC() -> daily OHLC from intraday data

Example:
```python
import datetime as dt
from lib.csvDatabase import HistDataCsv
h = HistDataCsv('SPY', '/data/intraday')
# Save
h.saveData(dt.date(2014,1,2), df)
# Load
one_day = h.loadDate(dt.date(2014,1,2))
```

## class HistDatabase(dataDir)
Manage multiple symbols.
- loadDates(dates=None) -> WidePanel (legacy pandas)
- toHDF(dataFile, dates=None)
- commonDates property -> list of dates common to all symbols