# nautilus.nautilus

Example GUI application that connects to IB, subscribes to multiple symbols, and displays streaming prices in a PyQt4 table backed by a pandas DataFrame.

- Broker: simplified connector emitting 'price' events via lib.eventSystem
- PriceListener: DataFrameModel to receive and show prices
- Form: assembles the UI

Run:
```bash
python nautilus/nautilus.py
```
Requires:
- ibpy
- PyQt4
- IB TWS/Gateway