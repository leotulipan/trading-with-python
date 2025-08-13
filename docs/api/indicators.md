# lib.indicators

Technical indicators.

## rsi(price, n=14)
Relative Strength Index over n periods using simple average gains/losses.
Returns a Series.
```python
from lib.indicators import rsi
r = rsi(price_series, n=14)
```