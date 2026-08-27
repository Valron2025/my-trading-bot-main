from ..logger import info, success, warning, error, debug, get_logger

# trading_bot/analysis/entry_precision.py
"""Максимально точное определение точки входа."""

from dataclasses import dataclass, field
from typing import Any

# ✅ ИСПРАВЛЕНО
from ..api.tbank_client import tbank


# log = get_logger(__name__)


@dataclass
class EntryDecision:
    allowed: bool
    score: float
    side: str
    optimal_price: float | None = None
    stop_loss: float | None = None
    take_profit: float | None = None
    risk_reward: float | None = None
    reasons: list[str] = field(default_factory=list)

    def summary(self) -> str:
        status = "✅ ВХОД" if self.allowed else "⛔ ОТКАЗ"
        return f"{status} score={self.score:.0f} price={self.optimal_price} SL={self.stop_loss} TP={self.take_profit} RR={self.risk_reward} | " + "; ".join(self.reasons)


class EntryPrecision:
    """Оценщик точки входа."""

    MIN_RR = 1.5
    MAX_SPREAD_PCT = 0.35

    def __init__(self):
        self.min_score = 65.0

    def set_min_score(self, value: float) -> None:
        self.min_score = max(40.0, min(90.0, value))
        info(f"🎯 EntryPrecision: порог входа = {self.min_score:.0f}")

    def analyze(self, figi: str, side: str = "BUY", current_price: float = None) -> EntryDecision:
        """Полный анализ точки входа."""
        side = side.upper()

        try:
            # Получение данных
            if current_price is None:
                current_price = tbank.get_current_price(figi)

            if not current_price or current_price <= 0:
                return EntryDecision(False, 0.0, side, reasons=["Не удалось получить цену"])

            candles = tbank.get_candles(figi, days=3, interval_minutes=5)
            if not candles or len(candles) < 30:
                return EntryDecision(False, 0.0, side, reasons=["Недостаточно данных"])

            # Извлечение данных
            closes = []
            volumes = []
            for c in candles:
                if isinstance(c, (list, tuple)) and len(c) >= 2:
                    closes.append(float(c[0]) if c[0] else 0)
                    volumes.append(float(c[1]) if len(c) > 1 and c[1] else 0)
                elif hasattr(c, "close"):
                    closes.append(float(c.close))
                    volumes.append(float(getattr(c, "volume", 0)))

            closes = [c for c in closes if c > 0]
            if len(closes) < 20:
                return EntryDecision(False, 0.0, side, reasons=["Мало цен"])

            # Анализ
            factors = self._analyze_factors(closes, volumes, current_price, side)

            # Оптимальная цена
            optimal_price = self._find_optimal_price(figi, current_price, side)

            # SL/TP
            sl, tp, rr = self._calculate_sltp(closes, current_price, optimal_price, side)

            # Финальное решение
            allowed = factors["score"] >= self.min_score and rr >= self.MIN_RR

            return EntryDecision(
                allowed=allowed,
                score=factors["score"],
                side=side,
                optimal_price=optimal_price,
                stop_loss=sl,
                take_profit=tp,
                risk_reward=rr,
                reasons=factors["reasons"],
            )

        except Exception as e:
            error(f"❌ Ошибка анализа входа: {e}")
            return EntryDecision(False, 0.0, side, reasons=[f"Ошибка: {str(e)[:50]}"])

    def _analyze_factors(self, closes: list[float], volumes: list[float], price: float, side: str) -> dict:
        score = 0.0
        reasons = []

        # RSI
        rsi = self._calculate_rsi(closes)
        if side == "BUY":
            if rsi < 30:
                score += 10
                reasons.append(f"RSI={rsi:.0f} (перепродано) +10")
            elif rsi < 40:
                score += 5
                reasons.append(f"RSI={rsi:.0f} (почти перепродано) +5")
            elif rsi > 70:
                score -= 5
                reasons.append(f"RSI={rsi:.0f} (перекуплено) -5")
        else:
            if rsi > 70:
                score += 10
                reasons.append(f"RSI={rsi:.0f} (перекуплено) +10")
            elif rsi > 60:
                score += 5
                reasons.append(f"RSI={rsi:.0f} (почти перекуплено) +5")
            elif rsi < 30:
                score -= 5
                reasons.append(f"RSI={rsi:.0f} (перепродано) -5")

        # Тренд
        if len(closes) >= 20:
            ma5 = sum(closes[-5:]) / 5
            ma20 = sum(closes[-20:]) / 20
            if side == "BUY" and ma5 > ma20:
                score += 10
                reasons.append("MA5 > MA20 (восходящий тренд) +10")
            elif side == "SELL" and ma5 < ma20:
                score += 10
                reasons.append("MA5 < MA20 (нисходящий тренд) +10")
            elif side == "BUY" and ma5 < ma20:
                score -= 5
                reasons.append("MA5 < MA20 (против тренда) -5")
            elif side == "SELL" and ma5 > ma20:
                score -= 5
                reasons.append("MA5 > MA20 (против тренда) -5")

        # Объём
        if len(volumes) >= 5:
            avg_vol = sum(volumes[-5:]) / 5 if volumes else 1
            if avg_vol > 0 and volumes and volumes[-1] > avg_vol * 1.5:
                score += 5
                reasons.append(f"Объём x{volumes[-1]/avg_vol:.1f} (подтверждение) +5")

        # VWAP
        vwap = self._calculate_vwap(closes, volumes)
        if vwap and price:
            if side == "BUY" and price < vwap:
                score += 5
                reasons.append(f"Цена ниже VWAP ({vwap:.2f}) +5")
            elif side == "SELL" and price > vwap:
                score += 5
                reasons.append(f"Цена выше VWAP ({vwap:.2f}) +5")

        return {"score": max(0, min(100, score)), "reasons": reasons}

    def _calculate_rsi(self, closes: list[float], period: int = 14) -> float:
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

    def _calculate_vwap(self, closes: list[float], volumes: list[float]) -> float | None:
        if not closes or not volumes or len(closes) != len(volumes):
            return None
        total_vol = sum(volumes)
        if total_vol <= 0:
            return None
        return sum(c * v for c, v in zip(closes, volumes)) / total_vol

    def _find_optimal_price(self, figi: str, current_price: float, side: str) -> float:
        try:
            # ✅ ИСПРАВЛЕНО: правильный вызов get_order_book
            orderbook = tbank.get_order_book(figi, depth=5)
            if orderbook:
                bids = getattr(orderbook, 'bids', [])
                asks = getattr(orderbook, 'asks', [])
                if side == "BUY" and asks and len(asks) > 0:
                    return asks[0].price if hasattr(asks[0], 'price') else current_price
                elif side == "SELL" and bids and len(bids) > 0:
                    return bids[0].price if hasattr(bids[0], 'price') else current_price
        except Exception:
            pass
        return current_price

    def _calculate_sltp(self, closes: list[float], current_price: float, entry_price: float, side: str) -> tuple:
        atr = self._calculate_atr(closes)
        if atr <= 0:
            atr = current_price * 0.005

        if side == "BUY":
            sl = entry_price - atr * 1.5
            tp = entry_price + atr * 2.5
        else:
            sl = entry_price + atr * 1.5
            tp = entry_price - atr * 2.5

        risk = abs(entry_price - sl)
        reward = abs(tp - entry_price)
        rr = reward / risk if risk > 0 else 0

        return sl, tp, rr

    def _calculate_atr(self, closes: list[float], period: int = 14) -> float:
        if len(closes) < period + 1:
            return 0.0
        tr_list = []
        for i in range(1, len(closes)):
            tr = abs(closes[i] - closes[i - 1])
            tr_list.append(tr)
        if not tr_list:
            return 0.0
        return sum(tr_list[-period:]) / min(period, len(tr_list))


# Глобальный экземпляр
entry_precision = EntryPrecision()
