from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class MappedSymbol:
    symbol_raw: str
    ibkr_symbol: Optional[str]
    instrument_type: Optional[str]
    status: str  # 'matched' | 'cfd_mapped' | 'non_tradable'


def match_symbol(symbol_raw: str) -> MappedSymbol:
    # Placeholder matching logic
    return MappedSymbol(
        symbol_raw=symbol_raw,
        ibkr_symbol=None,
        instrument_type=None,
        status="non_tradable",
    )