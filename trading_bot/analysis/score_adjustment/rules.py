# trading_bot/analysis/score_adjustment/rules.py
"""Правила корректировки score."""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class AdjustmentContext:
    score: int
    patterns: dict[str, str]
    supports: list[float]
    resistances: list[float]
    current_price: float
    round_support: float
    round_resistance: float

    @property
    def is_bullish_pattern(self) -> bool:
        return any(p in self.patterns for p in ["hammer", "bullish_engulfing", "inverted_hammer"])

    @property
    def is_bearish_pattern(self) -> bool:
        return any(p in self.patterns for p in ["hanging_man", "bearish_engulfing", "shooting_star"])

    @property
    def has_doji(self) -> bool:
        return "doji" in self.patterns


class ScoreAdjustmentRule(ABC):
    """Базовый класс для правил корректировки score."""

    def __init__(self, weight: float = 1.0):
        self.weight = weight

    @abstractmethod
    def apply(self, context: AdjustmentContext) -> tuple[int, str]:
        """Применяет правило к score."""


class BullishPatternRule(ScoreAdjustmentRule):
    def apply(self, context: AdjustmentContext) -> tuple[int, str]:
        if context.is_bullish_pattern and context.score > 0:
            return (2, "бычий паттерн +2")
        return (0, "")


class BearishPatternRule(ScoreAdjustmentRule):
    def apply(self, context: AdjustmentContext) -> tuple[int, str]:
        if context.is_bearish_pattern and context.score < 0:
            return (-2, "медвежий паттерн -2")
        return (0, "")


class DojiRule(ScoreAdjustmentRule):
    def apply(self, context: AdjustmentContext) -> tuple[int, str]:
        if context.has_doji and abs(context.score) > 0:
            new_score = int(context.score * 0.5)
            return (new_score - context.score, f"doji: {context.score} → {new_score}")
        return (0, "")


class SupportRule(ScoreAdjustmentRule):
    THRESHOLD = 1.0

    def apply(self, context: AdjustmentContext) -> tuple[int, str]:
        if context.score <= 0:
            return (0, "")
        if not context.supports:
            return (0, "")
        nearest = max([s for s in context.supports if s < context.current_price], default=None)
        if nearest:
            distance = (context.current_price - nearest) / context.current_price * 100
            if distance < self.THRESHOLD:
                return (1, f"близко к поддержке ({distance:.2f}%) +1")
        return (0, "")


class ResistanceRule(ScoreAdjustmentRule):
    THRESHOLD = 1.0

    def apply(self, context: AdjustmentContext) -> tuple[int, str]:
        if context.score >= 0:
            return (0, "")
        if not context.resistances:
            return (0, "")
        nearest = min([r for r in context.resistances if r > context.current_price], default=None)
        if nearest:
            distance = (nearest - context.current_price) / context.current_price * 100
            if distance < self.THRESHOLD:
                return (-1, f"близко к сопротивлению ({distance:.2f}%) -1")
        return (0, "")