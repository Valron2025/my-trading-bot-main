#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модель позиции."""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime

@dataclass
class Position:
    """Торговая позиция."""

    ticker: str
    figi: str
    quantity: int
    avg_price: float
    side: str = "LONG"
    entry_time: Optional[datetime] = None

    def __post_init__(self):
        if self.entry_time is None:
            self.entry_time = datetime.now()
