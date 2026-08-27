#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модель кандидата для торговли."""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class StockCandidate:
    """Кандидат для торговли."""

    ticker: str
    name: str
    figi: str
    price: float
    score: float = 0.0
    side: str = "LONG"
    timestamp: Optional[datetime] = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
