from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class PlannedOrder:
    symbol: str
    side: str  # 'buy' | 'sell'
    order_type: str  # 'limit' | 'trailing_stop'
    quantity: float
    price: float


def plan_buys_for_symbol(symbol: str) -> List[PlannedOrder]:
    # Placeholder logic for tranche buys
    del symbol
    return []


def plan_sells_for_symbol(symbol: str) -> List[PlannedOrder]:
    # Placeholder logic for tranche sells
    del symbol
    return []