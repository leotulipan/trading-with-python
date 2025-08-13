from dataclasses import dataclass
from typing import Optional


@dataclass
class SymbolState:
    symbol: str
    tranches_filled: int = 0
    last_buy_price: Optional[float] = None
    last_sell_price: Optional[float] = None
    exposure_pct: float = 0.0