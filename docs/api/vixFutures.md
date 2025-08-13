# lib.vixFutures

Tools for working with VIX futures (CFE data).

## getCboeData(year, month)
Download daily CFE CSV and return a DataFrame of columns starting at index 2.

## class Future(year, month)
- expiration: computed expiration date
- getCboeData(dataDir=None, forceUpdate=False): download/load and cache CSV
- to_csv(dataDir)
- dates property: list of trading dates

Example:
```python
from lib.vixFutures import Future
f = Future(2012, 12)
df = f.getCboeData()
print(f)
```