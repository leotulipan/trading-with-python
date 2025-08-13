from dataclasses import dataclass
from typing import Iterable, List, Protocol


@dataclass(frozen=True)
class PortfolioItem:
    symbol: str
    quantity: float
    avg_price: float
    unrealized_pl: float
    instrument_type: str


@dataclass(frozen=True)
class WatchlistItem:
    symbol: str
    instrument_type: str
    tradable: bool


class BrokerApi(Protocol):
    def get_portfolio(self) -> List[PortfolioItem]:
        ...

    def get_watchlist(self) -> List[WatchlistItem]:
        ...


class NullBrokerApi:
    def __init__(self, portfolio: Iterable[PortfolioItem] = (), watchlist: Iterable[WatchlistItem] = ()):  # type: ignore[assignment]
        self._portfolio = list(portfolio)
        self._watchlist = list(watchlist)

    def get_portfolio(self) -> List[PortfolioItem]:
        return list(self._portfolio)

    def get_watchlist(self) -> List[WatchlistItem]:
        return list(self._watchlist)