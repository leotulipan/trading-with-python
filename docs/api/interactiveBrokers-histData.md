# lib.interactiveBrokers.histData

Historic data downloader using ibpy.

## class Downloader(debug=False)
- requestData(contract, endDateTime, durationStr='1 D', barSizeSetting='30 secs', whatToShow='TRADES', useRTH=1, formatDate=1) -> DataFrame
- disconnect()

Example:
```python
from lib.interactiveBrokers.histData import Downloader
from lib.interactiveBrokers.extra import createContract

c = createContract('SPY')
dl = Downloader(debug=False)
df = dl.requestData(c, '20141208 16:00:00 EST')
```

## class TimeKeeper
File-based rate limiter. Methods: addRequest(), nrRequests(timeSpan=600).