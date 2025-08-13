# lib.cboe

CBOE data helpers and VIX future utilities.

## monthCode(month)
Convert month number <-> futures code. int -> 'F','G',... or str -> int.

## vixExpiration(year, month)
Compute VX futures expiration datetime.

## getPutCallRatio()
Download current CBOE put/call ratios as a DataFrame.

## getHistoricData(symbols=['VIX','VXV','VXMT','VVIX'])
Download historic CBOE indices into a DataFrame.
```python
from lib.cboe import getHistoricData
vix = getHistoricData('VIX')
```

## class VixFuture(year, month)
- expirationDate()
- daysLeft(date)
- __repr__(): human-readable code