# trading_bot/analysis/pivot_analyzer.py
"""АНАЛИЗ PIVOT POINTS И УРОВНЕЙ."""

from dataclasses import dataclass
from typing import Any


@dataclass
class PivotPoint:
    """Точка разворота."""
    price: float
    bar_index: int
    is_high: bool
    strength: int


@dataclass
class PivotLevels:
    """Уровни пивотов."""
    pivot: float
    r1: float
    r2: float
    r3: float
    s1: float
    s2: float
    s3: float


class PivotAnalyzer:
    """Анализатор Pivot Points и уровней поддержки/сопротивления."""

    def __init__(self, left_bars: int = 5, right_bars: int = 5):
        self.left_bars = left_bars
        self.right_bars = right_bars
        self._pivots_high = []
        self._pivots_low = []

    def find_pivot_highs(
        self, high: list[float], left_bars: int = None, right_bars: int = None
    ) -> list[PivotPoint]:
        left = left_bars if left_bars is not None else self.left_bars
        right = right_bars if right_bars is not None else self.right_bars

        pivots = []
        for i in range(left, len(high) - right):
            is_pivot = True
            for j in range(1, left + 1):
                if high[i] <= high[i - j]:
                    is_pivot = False
                    break
            if is_pivot:
                for j in range(1, right + 1):
                    if high[i] <= high[i + j]:
                        is_pivot = False
                        break
            if is_pivot:
                pivots.append(PivotPoint(price=high[i], bar_index=i, is_high=True, strength=left + right))
        return pivots

    def find_pivot_lows(
        self, low: list[float], left_bars: int = None, right_bars: int = None
    ) -> list[PivotPoint]:
        left = left_bars if left_bars is not None else self.left_bars
        right = right_bars if right_bars is not None else self.right_bars

        pivots = []
        for i in range(left, len(low) - right):
            is_pivot = True
            for j in range(1, left + 1):
                if low[i] >= low[i - j]:
                    is_pivot = False
                    break
            if is_pivot:
                for j in range(1, right + 1):
                    if low[i] >= low[i + j]:
                        is_pivot = False
                        break
            if is_pivot:
                pivots.append(PivotPoint(price=low[i], bar_index=i, is_high=False, strength=left + right))
        return pivots

    @staticmethod
    def calculate_pivot_levels(
        high: float, low: float, close: float, open_price: float = None, method: str = "traditional"
    ) -> PivotLevels:
        if method == "traditional":
            pivot = (high + low + close) / 3
            r1 = 2 * pivot - low
            r2 = pivot + (high - low)
            r3 = high + 2 * (pivot - low)
            s1 = 2 * pivot - high
            s2 = pivot - (high - low)
            s3 = low - 2 * (high - pivot)
        elif method == "fibonacci":
            pivot = (high + low + close) / 3
            r1 = pivot + 0.382 * (high - low)
            r2 = pivot + 0.618 * (high - low)
            r3 = pivot + 1.000 * (high - low)
            s1 = pivot - 0.382 * (high - low)
            s2 = pivot - 0.618 * (high - low)
            s3 = pivot - 1.000 * (high - low)
        else:
            pivot = (high + low + close) / 3
            r1 = 2 * pivot - low
            r2 = pivot + (high - low)
            r3 = high + 2 * (pivot - low)
            s1 = 2 * pivot - high
            s2 = pivot - (high - low)
            s3 = low - 2 * (high - pivot)

        return PivotLevels(
            pivot=round(pivot, 4),
            r1=round(r1, 4),
            r2=round(r2, 4),
            r3=round(r3, 4),
            s1=round(s1, 4),
            s2=round(s2, 4),
            s3=round(s3, 4),
        )

    @staticmethod
    def find_nearest_levels(current_price: float, levels: PivotLevels) -> dict[str, float]:
        all_levels = [
            ("r3", levels.r3), ("r2", levels.r2), ("r1", levels.r1),
            ("pivot", levels.pivot),
            ("s1", levels.s1), ("s2", levels.s2), ("s3", levels.s3),
        ]

        support = None
        resistance = None

        for name, level in all_levels:
            if level < current_price:
                if support is None or level > support:
                    support = level
            elif level > current_price:
                if resistance is None or level < resistance:
                    resistance = level

        return {
            "support": support if support else current_price * 0.98,
            "resistance": resistance if resistance else current_price * 1.02,
            "distance_to_support": ((current_price - support) / current_price * 100) if support else 0,
            "distance_to_resistance": ((resistance - current_price) / current_price * 100) if resistance else 0,
        }


# Глобальный экземпляр
pivot_analyzer = PivotAnalyzer()
