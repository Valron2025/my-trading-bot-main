# trading_bot/analysis/score_adjustment/calculator.py
"""Калькулятор корректировки score."""

from dataclasses import dataclass

from .rules import (
    AdjustmentContext,
    BullishPatternRule,
    BearishPatternRule,
    DojiRule,
    SupportRule,
    ResistanceRule,
    ScoreAdjustmentRule,
)

# ✅ ИСПРАВЛЕНО: поднимаемся на 3 уровня (до trading_bot)
from ...logger import info, success, warning, error, debug, get_logger

# log = get_logger(__name__)


@dataclass
class AdjustmentResult:
    original_score: int
    adjusted_score: int
    adjustments: list[tuple[int, str]]

    @property
    def total_change(self) -> int:
        return self.adjusted_score - self.original_score

    @property
    def reasons(self) -> list[str]:
        return [reason for _, reason in self.adjustments]


class ScoreAdjustmentCalculator:
    """Калькулятор корректировки score с цепочкой правил."""

    def __init__(self):
        self._rules = [
            BullishPatternRule(),
            BearishPatternRule(),
            DojiRule(),
            SupportRule(),
            ResistanceRule(),
        ]

    def adjust(
        self,
        score: int,
        patterns: dict[str, str],
        supports: list[float],
        resistances: list[float],
        current_price: float,
        round_support: float = 0,
        round_resistance: float = 0,
    ) -> AdjustmentResult:
        context = AdjustmentContext(
            score=score,
            patterns=patterns,
            supports=supports,
            resistances=resistances,
            current_price=current_price,
            round_support=round_support,
            round_resistance=round_resistance,
        )

        adjusted = score
        adjustments = []

        for rule in self._rules:
            change, reason = rule.apply(context)
            if change != 0:
                adjusted += change
                adjustments.append((change, reason))

        if adjustments:
            debug(f"📊 Корректировка score: {score} → {adjusted} (изменений: {len(adjustments)})")
            for change, reason in adjustments:
                debug(f"   {change:+d}: {reason}")

        return AdjustmentResult(
            original_score=score,
            adjusted_score=adjusted,
            adjustments=adjustments,
        )


score_adjustment_calculator = ScoreAdjustmentCalculator()