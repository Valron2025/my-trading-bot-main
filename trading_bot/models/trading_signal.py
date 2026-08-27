#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модель торгового сигнала."""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from enum import Enum

class SignalType(Enum):
    BUY = "BUY"
    SELL = "SELL"
    HOLD = "HOLD"

@dataclass
class TradingSignal:
    """Торговый сигнал."""

    ticker: str
    signal_type: SignalType
    price: float
    confidence: float = 0.5
    reason: str = ""
    timestamp: Optional[datetime] = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()
