# Trading With Python - Documentation

This repository contains utilities, data access helpers, backtesting tools, indicators, and GUI helpers oriented around Python-based trading workflows.

- Python version: legacy Python 2 style code in places. Some APIs may require Python 2.x or compatibility shims.
- Core dependencies: numpy, pandas, matplotlib, scipy, ibpy (for Interactive Brokers), PyQt4 (for GUI widgets), xlrd (for Excel parsing).

## Contents

- API reference (by module):
  - lib
    - [functions](api/functions.md)
    - [backtest](api/backtest.md)
    - [classes](api/classes.md)
    - [csvDatabase](api/csvDatabase.md)
    - [yahooFinance](api/yahooFinance.md)
    - [indicators](api/indicators.md)
    - [eventSystem](api/eventSystem.md)
    - [extra](api/extra.md)
    - [logger](api/logger.md)
    - [cboe](api/cboe.md)
    - [vixFutures](api/vixFutures.md)
    - [bats](api/bats.md)
    - [interactivebrokers](api/interactivebrokers.md)
    - interactiveBrokers package
      - [extra](api/interactiveBrokers-extra.md)
      - [histData](api/interactiveBrokers-histData.md)
      - [tickLogger](api/interactiveBrokers-tickLogger.md)
    - GUI
      - [widgets](api/widgets.md)
      - [qtpandas](api/qtpandas.md)
  - Tools
    - [historicDataDownloader](api/historicDataDownloader.md)
  - Example app
    - [nautilus](api/nautilus.md)

## Quick start

- Install dependencies in your environment (Python 2-era APIs used in code):
```bash
pip install numpy pandas==0.16.2 matplotlib scipy xlrd
# For IB integration
pip install ib
# For GUI widgets (requires system packages): PyQt4
```

- Use Yahoo helper to fetch historic data:
```python
from lib.yahooFinance import getHistoricData
spy = getHistoricData('SPY', sDate=(2014,1,1))
print(spy.head())
```

- Compute a simple RSI indicator:
```python
from lib.indicators import rsi
r = rsi(spy['close'], n=14)
```

- Run a vectorized backtest with capital signals:
```python
import pandas as pd
from lib.backtest import Backtest

price = spy['close']
signal = pd.Series(index=price.index, data=0)
signal.iloc[::20] = 1000
signal.iloc[10::20] = 0
bt = Backtest(price, signal, signalType='capital', initialCash=0)
print(bt.sharpe)
```

- Interactive Brokers streaming example:
```python
# Requires TWS/Gateway running and ibpy installed
from lib.interactivebrokers import Broker
b = Broker()
# b.subscribeStk('SPY')  # starts streaming
```

Notes:
- Many modules use deprecated pandas APIs (e.g., WidePanel, rolling_*). For modern pandas, adapt accordingly.
- Interactive Brokers-related modules require IB TWS/Gateway availability.