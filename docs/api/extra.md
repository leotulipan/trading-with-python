# lib.extra

Misc utilities.

## class ProgressBar(iterations)
Console progress bar with animate(i) updates.

## getSpyHoldings(dataDir)
Download and parse SPY holdings Excel into a DataFrame. Caches file to `dataDir/spy_holdings.xls`.
```python
from lib.extra import getSpyHoldings
holdings = getSpyHoldings('/tmp')
```