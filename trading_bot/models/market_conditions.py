#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Модель рыночных условий."""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class MarketConditions:
    """Рыночные условия для адаптивной торговли."""

    volatility: float = 0.01
    spread: float = 0.001
    volume_trend: float = 1.0
    trend: float = 0.0
    market_type: str = "normal"
    trend_direction: str = "sideways"
    risk_factor: float = 1.0
    vol_level: str = "medium"
    trend_level: str = "sideways"

    @property
    def is_high_volatility(self) -> bool:
        return self.volatility > 0.015

    @property
    def is_low_volatility(self) -> bool:
        return self.volatility < 0.005

    @property
    def is_bull_trend(self) -> bool:
        return self.trend > 0.2

    @property
    def is_bear_trend(self) -> bool:
        return self.trend < -0.2

    @property
    def volume_confirmation(self) -> bool:
        return self.volume_trend > 1.2

    def to_dict(self) -> Dict[str, Any]:
        return {
            'volatility': round(self.volatility * 100, 2),
            'spread': round(self.spread * 100, 2),
            'volume_trend': round(self.volume_trend, 2),
            'trend': round(self.trend, 2),
            'market_type': self.market_type,
            'trend_direction': self.trend_direction,
            'risk_factor': round(self.risk_factor, 2),
            'vol_level': self.vol_level,
            'trend_level': self.trend_level
        }