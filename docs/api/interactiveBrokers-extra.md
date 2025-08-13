# lib.interactiveBrokers.extra

Convenience wrappers for IB contracts and orders.

## createContract(symbol, secType='STK', exchange='SMART', currency='USD')
Return a Contract for subscribing/ordering.

## createOrder(orderId, shares, orderType='MKT', limit=None, transmit=0)
Build an Order with BUY/SELL inferred from sign of shares.
```python
from lib.interactiveBrokers.extra import createContract, createOrder
c = createContract('SPY')
o = createOrder(orderId=1, shares=5, orderType='LMT', limit=500.0, transmit=0)
```