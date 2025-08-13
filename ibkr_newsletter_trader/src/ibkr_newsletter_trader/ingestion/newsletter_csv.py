from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass(frozen=True)
class NewsletterRow:
    symbol_raw: str
    buy_price: Optional[float]
    sell_price: Optional[float]
    validity: str  # 'day' | 'week'
    source_type: str  # 'daily' | 'weekly'
    ingested_at: datetime


def parse_newsletter_to_rows(text: str, source_type: str, validity: str) -> List[NewsletterRow]:
    del text, source_type, validity
    return []