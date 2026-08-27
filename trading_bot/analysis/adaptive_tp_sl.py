from ..logger import info, success, warning, error, debug, get_logger

# trading_bot/analysis/adaptive_tp_sl.py
"""Адаптивные TP/SL на основе анализа."""

from typing import Any

# ✅ ИСПРАВЛЕНО
from ..api.tbank_client import tbank


# log = get_logger(__name__)


class AdaptiveTPSLCalculator:
    """Расчёт адаптивных TP/SL на основе множественных факторов."""

    @staticmethod
    def calculate(
        figi: str, current_price: float, side: str = "LONG", days: int = 30
    ) -> dict[str, Any]:
        """Расчёт адаптивных TP/SL."""
        if current_price <= 0:
            return AdaptiveTPSLCalculator._default_levels(side)

        try:
            candles = AdaptiveTPSLCalculator._get_candles(figi, days)
            if not candles or len(candles) < 10:
                return AdaptiveTPSLCalculator._default_levels(side)

            closes, highs, lows, _ = AdaptiveTPSLCalculator._extract_ohlc(candles)

            if not closes or len(closes) < 5:
                return AdaptiveTPSLCalculator._default_levels(side)

            # ATR
            atr = AdaptiveTPSLCalculator._calculate_atr(highs, lows, closes)
            atr_pct = (atr / current_price * 100) if current_price > 0 else 1.0
            atr_pct = max(0.1, min(10.0, atr_pct))

            # RSI
            rsi = AdaptiveTPSLCalculator._calculate_rsi(closes)
            rsi = max(0, min(100, rsi))

            # Тренд
            trend, trend_strength = AdaptiveTPSLCalculator._detect_trend(closes)

            # Уровни
            support, resistance = AdaptiveTPSLCalculator._find_support_resistance(closes, current_price)

            # Расчёт уровней
            levels = AdaptiveTPSLCalculator._calculate_levels(
                current_price, side, atr_pct, rsi, trend, trend_strength, support, resistance
            )

            return levels

        except Exception as e:
            error(f"❌ Ошибка расчёта адаптивных TP/SL: {e}")
            return AdaptiveTPSLCalculator._default_levels(side)

    @staticmethod
    def _get_candles(figi: str, days: int) -> list:
        try:
            return tbank.get_candles(figi, days=days, interval_minutes=15)
        except Exception:
            return []

    @staticmethod
    def _extract_ohlc(candles: list) -> tuple[list[float], list[float], list[float], list[float]]:
        closes, highs, lows, volumes = [], [], [], []
        for c in candles:
            if isinstance(c, (list, tuple)) and len(c) >= 2:
                price = float(c[0]) if c[0] else 0
                if price > 0:
                    closes.append(price)
                    highs.append(price * 1.005)
                    lows.append(price * 0.995)
                    volumes.append(float(c[1]) if len(c) > 1 and c[1] else 0)
            elif hasattr(c, "close"):
                close = float(getattr(c, "close", 0))
                if close > 0:
                    closes.append(close)
                    highs.append(float(getattr(c, "high", close)))
                    lows.append(float(getattr(c, "low", close)))
                    volumes.append(float(getattr(c, "volume", 0)))
        return closes, highs, lows, volumes

    @staticmethod
    def _calculate_atr(highs: list[float], lows: list[float], closes: list[float], period: int = 14) -> float:
        if len(closes) < period + 1:
            return 0.0
        tr_list = []
        for i in range(1, min(len(closes), len(highs), len(lows))):
            high = highs[i] if i < len(highs) else 0
            low = lows[i] if i < len(lows) else 0
            prev_close = closes[i - 1] if i - 1 < len(closes) else 0
            if high > 0 and low > 0 and prev_close > 0:
                tr = max(high - low, abs(high - prev_close), abs(low - prev_close))
                tr_list.append(tr)
        if not tr_list:
            return 0.0
        return sum(tr_list[-period:]) / min(period, len(tr_list))

    @staticmethod
    def _calculate_rsi(closes: list[float], period: int = 14) -> float:
        if len(closes) < period + 1:
            return 50.0
        gains, losses = [], []
        for i in range(1, len(closes)):
            change = closes[i] - closes[i - 1]
            if change > 0:
                gains.append(change)
                losses.append(0.0)
            else:
                gains.append(0.0)
                losses.append(abs(change))
        if len(gains) < period:
            return 50.0
        avg_gain = sum(gains[-period:]) / period if gains else 0
        avg_loss = sum(losses[-period:]) / period if losses else 0
        if avg_loss == 0:
            return 100.0
        rs = avg_gain / avg_loss
        return 100 - (100 / (1 + rs))

    @staticmethod
    def _detect_trend(closes: list[float]) -> tuple[str, float]:
        if len(closes) < 20:
            return "neutral", 0.0
        ma5 = sum(closes[-5:]) / 5
        ma10 = sum(closes[-10:]) / 10
        ma20 = sum(closes[-20:]) / 20
        current = closes[-1]
        if current > ma20 and ma20 > ma10 and ma10 > ma5:
            return "bullish", min(1.0, (current - ma20) / ma20 * 10)
        elif current < ma20 and ma20 < ma10 and ma10 < ma5:
            return "bearish", min(1.0, (ma20 - current) / ma20 * 10)
        return "neutral", 0.0

    @staticmethod
    def _find_support_resistance(closes: list[float], current_price: float) -> tuple[float | None, float | None]:
        if len(closes) < 20:
            return None, None
        recent = closes[-20:]
        support = min(recent) if min(recent) < current_price else None
        resistance = max(recent) if max(recent) > current_price else None
        return support, resistance

    @staticmethod
    def _calculate_levels(
        current_price: float, side: str, atr_pct: float, rsi: float,
        trend: str, trend_strength: float, support: float | None, resistance: float | None
    ) -> dict[str, Any]:
        base_sl = max(0.3, min(3.0, atr_pct * 1.2 if atr_pct > 0 else 0.6))
        base_tp = max(0.5, min(5.0, base_sl * 2.5))

        sl_adjust, tp_adjust = 1.0, 1.0

        # RSI
        if side == "LONG":
            if rsi < 30:
                sl_adjust, tp_adjust = 0.8, 1.3
            elif rsi > 70:
                sl_adjust, tp_adjust = 1.3, 0.8
        else:
            if rsi > 70:
                sl_adjust, tp_adjust = 0.8, 1.3
            elif rsi < 30:
                sl_adjust, tp_adjust = 1.3, 0.8

        # Тренд
        if side == "LONG" and trend == "bullish":
            sl_adjust *= 0.9
            tp_adjust *= 1.1
        elif side == "SHORT" and trend == "bearish":
            sl_adjust *= 0.9
            tp_adjust *= 1.1

        # Уровни
        if side == "LONG" and support:
            distance = (current_price - support) / current_price * 100
            if 0 < distance < base_sl * sl_adjust:
                sl_adjust = max(0.5, (distance * 0.8) / base_sl)

        sl_pct = max(0.3, min(3.0, base_sl * sl_adjust))
        tp_pct = max(0.5, min(5.0, base_tp * tp_adjust))

        if tp_pct / sl_pct < 1.5:
            tp_pct = sl_pct * 1.5

        trailing_pct = max(0.2, min(1.0, atr_pct * 0.5 if atr_pct > 0 else 0.4))

        confidence = 50
        if (side == "LONG" and trend == "bullish") or (side == "SHORT" and trend == "bearish"):
            confidence += int(15 * min(1, trend_strength * 2))
        if (side == "LONG" and rsi < 30) or (side == "SHORT" and rsi > 70):
            confidence += 10

        return {
            "take_profit_pct": round(tp_pct, 2),
            "stop_loss_pct": round(sl_pct, 2),
            "trailing_stop_pct": round(trailing_pct, 2),
            "risk_reward_ratio": round(tp_pct / sl_pct, 2),
            "confidence": confidence,
            "method": "adaptive_multi_factor",
            "atr_pct": round(atr_pct, 2),
            "rsi": round(rsi, 1),
            "trend": trend,
        }

    @staticmethod
    def _default_levels(side: str = "LONG") -> dict[str, Any]:
        return {
            "take_profit_pct": 1.2,
            "stop_loss_pct": 0.6,
            "trailing_stop_pct": 0.4,
            "risk_reward_ratio": 2.0,
            "confidence": 50,
            "method": "default",
            "atr_pct": 1.0,
            "rsi": 50,
            "trend": "neutral",
        }


# Глобальный экземпляр
adaptive_tpsl = AdaptiveTPSLCalculator()
