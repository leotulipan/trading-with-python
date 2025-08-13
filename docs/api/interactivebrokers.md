# lib.interactivebrokers

Wrapper utilities and simple GUI components for Interactive Brokers via ibpy.

Dependencies: ibpy, PyQt4, TWS or IB Gateway running.

## createContract(symbol, secType='STK', exchange='SMART', currency='USD')
Factory for ib.ext.Contract.

## readActivityFlex(fName)
Parse IB Activity Flex CSV into a standardized DataFrame.

## class Subscriptions(tws=None)
A DataFrameModel data holder for streaming prices and account updates.
- add(symbol, subId=None) -> subscription id
- priceHandler(msg), accountHandler(msg): internal
- df property inherited from DataFrameModel: columns ['id','position','bid','ask','last']

## class Broker(name='broker')
Simplified wrapper around ibConnection.
- subscribeStk(symbol, secType='STK', exchange='SMART', currency='USD') -> subId
- placeOrder(symbol, shares, limit=None, exchange='SMART', transmit=0)
- data property: current DataFrame of subscriptions
- disconnect()

Example:
```python
from lib.interactivebrokers import Broker
b = Broker()
sub_id = b.subscribeStk('SPY')
# ... stream for a while, then place an order (requires market data and trading permissions)
b.placeOrder('SPY', shares=10, limit=None, transmit=0)
```

## class Downloader(debug=False)
Historical data downloader (rate-limited).
- requestData(contract, endDateTime, durationStr='1 D', barSizeSetting='30 secs', whatToShow='TRADES', useRTH=1, formatDate=1) -> DataFrame
- getIntradayData(contract, dateTuple) -> concatenated DataFrame
- disconnect()

## class TimeKeeper
Local file-based request throttling helper for IB rate limits.

Notes:
- Many functions print to stdout (legacy style) and use blocking loops for data collection.
- Ensure ibpy version compatibility with your IB API and TWS/Gateway.