# lib.interactiveBrokers.tickLogger

Log IB tick events (prices and sizes) to CSV.

## logTicks(contracts, verbose=False)
- contracts: ib.ext.Contract or list thereof
- Creates tickLogs/tickLog_HH_MM_SS.csv and writes timestamped events

Example:
```python
from lib.interactiveBrokers.extra import createContract
from lib.interactiveBrokers.tickLogger import logTicks

contracts = [createContract('SPY'), createContract('VXX')]
logTicks(contracts, verbose=False)  # Ctrl-C to stop
```