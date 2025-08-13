# historicDataDownloader.historicDataDownloader

Historic data downloader (example module separate from lib).

## class Downloader(debug=False)
- requestData(contract, endDateTime, durationStr='1800 S', barSizeSetting='1 secs', whatToShow='TRADES', useRTH=1, formatDate=1)
- getIntradayData(contract, dateTuple)
- disconnect()

Example:
```python
from historicDataDownloader.historicDataDownloader import Downloader
from ib.ext.Contract import Contract

c = Contract(); c.m_symbol='SPY'; c.m_secType='STK'; c.m_exchange='SMART'; c.m_currency='USD'
dl = Downloader(debug=True)
df = dl.getIntradayData(c, (2012,8,6))
```