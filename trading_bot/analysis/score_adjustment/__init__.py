# trading_bot/analysis/score_adjustment/__init__.py
"""Корректировка score на основе паттернов и уровней."""

from .calculator import ScoreAdjustmentCalculator, AdjustmentResult, score_adjustment_calculator
from .rules import AdjustmentContext, ScoreAdjustmentRule

__all__ = [
    "ScoreAdjustmentCalculator",
    "AdjustmentResult",
    "score_adjustment_calculator",
    "AdjustmentContext",
    "ScoreAdjustmentRule",
]