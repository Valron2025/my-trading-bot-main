# trading_bot/utils/overnight_manager.py
"""Управление переносом позиций через ночь и выходные."""

import json
import math
import os
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

from trading_bot.logger import info, success, warning, error, debug
from trading_bot.models import OrderSide
from trading_bot.utils.time_utils import get_moscow_time


@dataclass
class OvernightDecision:
    """Решение по переносу позиции."""

    should_hold: bool
    reason: str
    fee: float
    expected_move: float
    confidence: float
    action: str  # "HOLD", "CLOSE", "PARTIAL"


class OvernightManager:
    """Управление переносом позиций через ночь и выходные."""

    def __init__(self, bot: Any = None) -> None:
        self.bot = bot
        self._cache: Dict[str, Any] = {}
        self._cache_ttl: int = 300  # 5 минут

        # Параметры из конфига (или значения по умолчанию)
        self.min_profit_to_hold: float = 2.0   # Минимальная прибыль для переноса (%)
        self.max_loss_to_hold: float = -5.0   # Максимальный убыток для переноса (%)
        self.max_fee_to_hold: float = 50.0    # Максимальная комиссия за перенос (₽)
        self.key_rate: float = 0.21           # Ключевая ставка (21%)
        self.overnight_check_time: str = "18:45"  # Время проверки
        self.history_file: str = "overnight_history.json"

        # Статистика
        self._stats: Dict[str, Any] = {
            "total_decisions": 0,
            "held_count": 0,
            "closed_count": 0,
            "avg_fee": 0,
            "success_rate": 0,
            "last_decision": None,
        }

        # Загружаем историю
        self._load_history()

        info("🌙 OvernightManager инициализирован")
        info(f"   📊 Мин. прибыль для переноса: {self.min_profit_to_hold}%")
        info(f"   📊 Макс. убыток для переноса: {self.max_loss_to_hold}%")
        info(f"   💰 Макс. комиссия за перенос: {self.max_fee_to_hold}₽")
        info(f"   ⏰ Время проверки: {self.overnight_check_time}")

    # ========================================================================
    # РАБОТА С ИСТОРИЕЙ
    # ========================================================================

    def _load_history(self) -> None:
        """Загрузка истории из файла."""
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, encoding="utf-8") as f:
                    data: Dict[str, Any] = json.load(f)
                    self._cache["history"] = data.get("history", [])
                    if "stats" in data:
                        self._stats.update(data["stats"])
                    info(f"📂 Загружено {len(self._cache.get('history', []))} записей истории")
        except Exception as e:
            debug(f"Не удалось загрузить историю: {e}")
            self._cache["history"] = []

    def _save_history(self) -> None:
        """Сохранение истории в файл."""
        try:
            data: Dict[str, Any] = {
                "history": self._cache.get("history", []),
                "stats": self._stats
            }
            with open(self.history_file, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            debug(f"Не удалось сохранить историю: {e}")

    def _save_decision_history(
        self, decision: OvernightDecision, ticker: str, profit_pct: float
    ) -> None:
        """Сохранение истории решений."""
        history: List[Dict[str, Any]] = self._cache.get("history", [])

        history.append({
            "timestamp": get_moscow_time().isoformat(),
            "ticker": ticker,
            "action": decision.action,
            "reason": decision.reason,
            "fee": decision.fee,
            "expected_move": decision.expected_move,
            "confidence": decision.confidence,
            "profit_pct": profit_pct,
        })

        # Ограничиваем историю 1000 записями
        if len(history) > 1000:
            history = history[-1000:]

        self._cache["history"] = history
        self._save_history()

    # ========================================================================
    # РАБОТА С ПОЗИЦИЯМИ (универсальные методы)
    # ========================================================================

    def _get_position_attr(self, position: Any, attr: str, default: Any = None) -> Any:
        """Универсальный метод получения атрибута позиции."""
        if hasattr(position, attr):
            return getattr(position, attr)
        if isinstance(position, dict):
            return position.get(attr, default)
        return default

    def _get_position_quantity(self, position: Any) -> float:
        """Получение количества в позиции."""
        for attr in ['quantity', 'qty', 'size', 'lots']:
            val = self._get_position_attr(position, attr)
            if val is not None:
                return float(val)
        return 0.0

    def _get_position_price(self, position: Any) -> float:
        """Получение цены входа позиции."""
        for attr in ['entry_price', 'avg_price', 'average_price', 'price', 'open_price']:
            val = self._get_position_attr(position, attr)
            if val is not None:
                return float(val)
        return 0.0

    def _get_position_side(self, position: Any) -> str:
        """Получение стороны позиции."""
        side = self._get_position_attr(position, 'side')
        if side is None:
            qty = self._get_position_quantity(position)
            return "LONG" if qty > 0 else "SHORT"

        if hasattr(side, 'value'):
            return side.value
        return str(side).upper()

    def _get_position_figi(self, position: Any) -> str:
        """Получение FIGI позиции."""
        for attr in ['figi', 'symbol', 'instrument', 'secid']:
            val = self._get_position_attr(position, attr)
            if val:
                return str(val)
        return ""

    def _get_position_ticker(self, position: Any) -> str:
        """Получение тикера позиции."""
        for attr in ['ticker', 'symbol', 'name', 'secid']:
            val = self._get_position_attr(position, attr)
            if val:
                return str(val)
        return ""

    # ========================================================================
    # РАСЧЁТ КОМИССИИ ЗА ПЕРЕНОС
    # ========================================================================

    def calculate_overnight_fee(self, position: Any, days: int = 1) -> Tuple[float, float]:
        """Расчёт комиссии за перенос позиции через ночь."""
        quantity = self._get_position_quantity(position)
        if quantity == 0:
            return 0.0, 0.0

        entry_price = self._get_position_price(position)
        position_value = abs(quantity) * entry_price

        if position_value <= 0:
            return 0.0, 0.0

        # Ежедневная ставка (ключевая ставка / 365)
        daily_rate = self.key_rate / 365

        # Комиссия в рублях и процентах
        fee_rub = position_value * daily_rate * days
        fee_pct = daily_rate * 100 * days

        return round(fee_rub, 2), round(fee_pct, 2)

    def calculate_weekend_fee(self, position: Any) -> Tuple[float, float]:
        """Расчёт комиссии за перенос через выходные."""
        now = get_moscow_time()
        weekday = now.weekday()

        if weekday == 4:  # Пятница → через выходные = 3 дня
            return self.calculate_overnight_fee(position, days=3)
        elif weekday == 5:  # Суббота → 2 дня
            return self.calculate_overnight_fee(position, days=2)
        else:
            return self.calculate_overnight_fee(position, days=1)

    # ========================================================================
    # ПРОГНОЗ ДВИЖЕНИЯ ЦЕНЫ
    # ========================================================================

    def predict_next_day_move(self, ticker: str, figi: str) -> Tuple[float, float]:
        """Прогноз движения цены на следующий день."""
        try:
            from trading_bot.api.tbank_client import tbank

            candles = tbank.get_candles(figi, days=30, interval_minutes=60)

            if not candles or len(candles) < 20:
                return self._predict_from_short_data(ticker, figi)

            closes = [c[0] for c in candles]

            # Дневные изменения
            daily_changes = []
            for i in range(1, len(closes)):
                if closes[i - 1] > 0:
                    change = (closes[i] - closes[i - 1]) / closes[i - 1] * 100
                    daily_changes.append(change)

            if not daily_changes:
                return 0.0, 0.0

            # Среднее изменение и волатильность
            avg_change = sum(daily_changes) / len(daily_changes)
            variance = sum((x - avg_change) ** 2 for x in daily_changes) / len(daily_changes)
            math.sqrt(variance)

            # Уверенность (чем больше данных, тем выше)
            confidence = min(0.8, len(daily_changes) / 100)

            # Учитываем рыночный тренд
            market_trend = self._get_market_trend()

            if abs(market_trend) > 0.5:
                predicted = avg_change * (1.2 if market_trend > 0 else 0.8)
            else:
                predicted = avg_change * (0.7 + 0.3 * confidence)

            return round(predicted, 2), round(confidence * 100, 1)

        except Exception as e:
            debug(f"Ошибка прогноза движения для {ticker}: {e}")
            return 0.0, 0.0

    def _predict_from_short_data(self, ticker: str, figi: str) -> Tuple[float, float]:
        """Прогноз при недостатке данных."""
        try:
            from trading_bot.api.tbank_client import tbank

            candles = tbank.get_candles(figi, days=5, interval_minutes=60)

            if not candles or len(candles) < 5:
                return 0.0, 0.0

            closes = [c[0] for c in candles]
            changes = []
            for i in range(1, len(closes)):
                if closes[i - 1] > 0:
                    change = (closes[i] - closes[i - 1]) / closes[i - 1] * 100
                    changes.append(change)

            if changes:
                avg_change = sum(changes) / len(changes)
                confidence = min(0.3, len(changes) / 20)
                return round(avg_change, 2), round(confidence * 100, 1)

        except Exception as e:
            debug(f"Не удалось получить прогноз для {ticker}: {e}")

        return 0.0, 0.0

    def _get_market_trend(self) -> float:
        """Получение тренда рынка (индекс Мосбиржи)."""
        try:
            from trading_bot.api.tbank_client import tbank

            IMOEX_UID = "IMOEX"  # или актуальный UID из метода indicatives()
            moex_data = tbank.get_candles(IMOEX_UID, days=5, interval_minutes=60)
            if moex_data and len(moex_data) > 5:
                closes = [c[0] for c in moex_data]
                changes = []
                for i in range(-5, 0):
                    if closes[i - 1] > 0:
                        change = (closes[i] - closes[i - 1]) / closes[i - 1] * 100
                        changes.append(change)
                if changes:
                    return sum(changes) / len(changes)
        except Exception as e:
            debug(f"Ошибка получения тренда: {e}")
        return 0.0

    # ========================================================================
    # ПРИНЯТИЕ РЕШЕНИЯ О ПЕРЕНОСЕ
    # ========================================================================

    def should_hold_overnight(
        self, position: Any, current_price: float, is_weekend: bool = False
    ) -> OvernightDecision:
        """Принятие решения о переносе позиции через ночь/выходные."""
        # Получаем данные из позиции
        ticker = self._get_position_ticker(position) or "UNKNOWN"
        figi = self._get_position_figi(position)
        quantity = self._get_position_quantity(position)
        entry_price = self._get_position_price(position)
        side = self._get_position_side(position)

        # 1. Расчёт текущей прибыли
        if side == "LONG":
            profit_amount = (current_price - entry_price) * quantity
        else:
            profit_amount = (entry_price - current_price) * abs(quantity)

        position_value = abs(quantity) * entry_price
        profit_pct = (profit_amount / position_value) * 100 if position_value > 0 else 0.0

        # 2. Расчёт комиссии за перенос
        if is_weekend:
            fee_rub, _ = self.calculate_weekend_fee(position)
        else:
            fee_rub, _ = self.calculate_overnight_fee(position, days=1)

        # 3. Прогноз движения
        expected_move, confidence = self.predict_next_day_move(ticker, figi)

        # 4. Принятие решения
        reasons = []
        should_hold = False
        action = "CLOSE"

        # Проверка комиссии
        if fee_rub > self.max_fee_to_hold:
            reasons.append(f"комиссия {fee_rub:.2f}₽ > {self.max_fee_to_hold}₽")
            return self._create_decision(
                should_hold=False,
                reason="; ".join(reasons),
                fee=fee_rub,
                expected_move=expected_move,
                confidence=confidence,
                action="CLOSE",
                ticker=ticker,
                profit_pct=profit_pct,
            )

        # Прибыльная позиция
        if profit_pct > 0:
            if profit_pct >= self.min_profit_to_hold:
                if expected_move < -0.5 and confidence > 50:
                    reasons.append(f"ожидаемое падение {expected_move:.1f}%")
                    reasons.append(f"фиксируем прибыль {profit_pct:.1f}%")
                    return self._create_decision(
                        should_hold=False,
                        reason="; ".join(reasons),
                        fee=fee_rub,
                        expected_move=expected_move,
                        confidence=confidence,
                        action="CLOSE",
                        ticker=ticker,
                        profit_pct=profit_pct,
                    )
                reasons.append(f"прибыль {profit_pct:.1f}% > {self.min_profit_to_hold}%")
                reasons.append(f"комиссия {fee_rub:.2f}₽")
                should_hold = True
                action = "HOLD"
            else:
                if fee_rub < 5:
                    reasons.append(f"прибыль {profit_pct:.1f}%, комиссия {fee_rub:.2f}₽")
                    should_hold = True
                    action = "HOLD"
                else:
                    reasons.append(f"прибыль {profit_pct:.1f}% < {self.min_profit_to_hold}%")
                    return self._create_decision(
                        should_hold=False,
                        reason="; ".join(reasons),
                        fee=fee_rub,
                        expected_move=expected_move,
                        confidence=confidence,
                        action="CLOSE",
                        ticker=ticker,
                        profit_pct=profit_pct,
                    )

        # Убыточная позиция
        else:
            if profit_pct >= self.max_loss_to_hold:
                if expected_move > 0.5 and confidence > 50:
                    reasons.append(f"ожидаемый рост {expected_move:.1f}%")
                    reasons.append("надежда на разворот")
                    should_hold = True
                    action = "HOLD"
                else:
                    reasons.append(f"убыток {profit_pct:.1f}%, прогноз неопределённый")
                    return self._create_decision(
                        should_hold=False,
                        reason="; ".join(reasons),
                        fee=fee_rub,
                        expected_move=expected_move,
                        confidence=confidence,
                        action="CLOSE",
                        ticker=ticker,
                        profit_pct=profit_pct,
                    )
            else:
                reasons.append(f"убыток {profit_pct:.1f}% < {self.max_loss_to_hold}%")
                return self._create_decision(
                    should_hold=False,
                    reason="; ".join(reasons),
                    fee=fee_rub,
                    expected_move=expected_move,
                    confidence=confidence,
                    action="CLOSE",
                    ticker=ticker,
                    profit_pct=profit_pct,
                )

        # Финальное решение
        decision = self._create_decision(
            should_hold=should_hold,
            reason="; ".join(reasons),
            fee=fee_rub,
            expected_move=expected_move,
            confidence=confidence,
            action=action,
            ticker=ticker,
            profit_pct=profit_pct,
        )

        # Логируем
        if should_hold:
            info(f"🌙 {ticker}: ОСТАВЛЯЕМ на ночь")
            info(f"   📊 Прибыль: {profit_pct:+.1f}%")
            info(f"   💰 Комиссия: {fee_rub:.2f}₽")
            info(f"   📈 Прогноз: {expected_move:+.1f}% (уверенность {confidence:.0f}%)")
            info(f"   📌 Причины: {', '.join(reasons)}")
        else:
            info(f"🌙 {ticker}: ЗАКРЫВАЕМ")
            info(f"   📊 Прибыль: {profit_pct:+.1f}%")
            info(f"   💰 Комиссия: {fee_rub:.2f}₽")
            info(f"   📌 Причины: {', '.join(reasons)}")

        return decision

    def _create_decision(
        self,
        should_hold: bool,
        reason: str,
        fee: float,
        expected_move: float,
        confidence: float,
        action: str,
        ticker: str,
        profit_pct: float,
    ) -> OvernightDecision:
        """Создание решения и сохранение в историю."""
        decision = OvernightDecision(
            should_hold=should_hold,
            reason=reason,
            fee=fee,
            expected_move=expected_move,
            confidence=confidence,
            action=action,
        )

        # Обновляем статистику
        self._stats["total_decisions"] += 1
        if action == "HOLD":
            self._stats["held_count"] += 1
        else:
            self._stats["closed_count"] += 1

        self._stats["last_decision"] = {
            "ticker": ticker,
            "action": action,
            "timestamp": get_moscow_time().isoformat(),
        }

        # Сохраняем историю
        self._save_decision_history(decision, ticker, profit_pct)

        return decision

    # ========================================================================
    # УПРАВЛЕНИЕ ВСЕМИ ПОЗИЦИЯМИ ПЕРЕД НОЧЬЮ
    # ========================================================================

    def manage_overnight_positions(self) -> Dict[str, Any]:
        """Управление всеми позициями перед ночью."""
        try:
            from trading_bot.api.tbank_client import tbank
            from trading_bot.risk.position_manager import position_manager
        except ImportError as e:
            error(f"❌ Ошибка импорта: {e}")
            return {"closed": 0, "held": 0, "total": 0, "error": str(e)}

        info("\n" + "=" * 60)
        info("🌙 УПРАВЛЕНИЕ ПОЗИЦИЯМИ ПЕРЕД НОЧЬЮ")
        info("=" * 60)

        # Получаем позиции
        positions_dict = position_manager.get_all_positions()
        if not positions_dict:
            info("📭 Нет позиций для управления")
            return {"closed": 0, "held": 0, "total": 0}

        # Преобразуем в список
        positions_list = list(positions_dict.values()) if positions_dict else []

        now = get_moscow_time()
        is_weekend = now.weekday() >= 5
        is_friday = now.weekday() == 4

        info(f"📅 Время: {now.strftime('%H:%M:%S')}")
        info(f"📅 День: {'ПЯТНИЦА' if is_friday else 'ВЫХОДНОЙ' if is_weekend else 'БУДНИЙ'}")
        info(f"📊 Позиций: {len(positions_list)}")

        results = {
            "closed": 0,
            "held": 0,
            "total": len(positions_list),
            "details": [],
            "timestamp": now.isoformat(),
        }

        for position in positions_list:
            ticker = self._get_position_ticker(position) or "UNKNOWN"
            figi = self._get_position_figi(position)
            quantity = self._get_position_quantity(position)
            side = self._get_position_side(position)

            # Получаем текущую цену
            current_price = tbank.get_current_price(figi)
            if not current_price:
                warning(f"⚠️ {ticker}: не удалось получить цену")
                continue

            # Принимаем решение
            decision = self.should_hold_overnight(position, current_price, is_weekend)

            if decision.should_hold:
                results["held"] += 1
                results["details"].append({
                    "ticker": ticker,
                    "action": "HOLD",
                    "reason": decision.reason,
                    "fee": decision.fee,
                })
            else:
                # Закрываем позицию
                info(f"\n🔒 Закрытие {ticker} ({side})")
                info(f"   📌 Причина: {decision.reason}")

                qty_int = int(abs(quantity))

                try:
                    if side == "LONG":
                        success = tbank.sell(figi, qty_int, use_market=True)
                    else:
                        success = tbank.buy(figi, qty_int, use_market=True)

                    if success:
                        try:
                            position_manager.remove_position(figi)
                        except Exception as e:
                            debug(f"Не удалось удалить позицию: {e}")

                        results["closed"] += 1
                        results["details"].append({
                            "ticker": ticker,
                            "action": "CLOSE",
                            "reason": decision.reason,
                            "fee": decision.fee,
                        })
                        success(f"✅ {ticker} закрыт")
                    else:
                        error(f"❌ Не удалось закрыть {ticker}")
                except Exception as e:
                    error(f"❌ Ошибка закрытия {ticker}: {e}")

        # Финальный отчёт
        info("\n" + "=" * 60)
        info("📊 ИТОГИ УПРАВЛЕНИЯ:")
        info(f"   ✅ Закрыто: {results['closed']}")
        info(f"   🌙 Оставлено: {results['held']}")
        info(f"   📊 Всего: {results['total']}")
        info("=" * 60)

        return results

    # ========================================================================
    # СТАТИСТИКА
    # ========================================================================

    def get_statistics(self) -> Dict[str, Any]:
        """Получить статистику переносов."""
        history = self._cache.get("history", [])
        held_count = len([h for h in history if h.get("action") == "HOLD"])
        closed_count = len([h for h in history if h.get("action") == "CLOSE"])
        total = len(history)

        success_rate = 0.0
        if held_count > 0:
            held_positions = [h for h in history if h.get("action") == "HOLD" and "profit_pct" in h]
            if held_positions:
                profitable = [h for h in held_positions if h.get("profit_pct", 0) > 0]
                success_rate = len(profitable) / len(held_positions) * 100

        avg_fee = 0.0
        if total > 0:
            fees = [h.get("fee", 0) for h in history]
            avg_fee = sum(fees) / len(fees)

        return {
            "total_decisions": total,
            "held_count": held_count,
            "closed_count": closed_count,
            "success_rate": round(success_rate, 1),
            "avg_fee": round(avg_fee, 2),
            "last_decision": self._stats.get("last_decision"),
            "history": history[-20:],
        }


# ========== ГЛОБАЛЬНЫЙ ЭКЗЕМПЛЯР ==========
_overnight_manager: Optional[OvernightManager] = None


def get_overnight_manager(bot: Any = None) -> OvernightManager:
    """Получение глобального экземпляра OvernightManager."""
    global _overnight_manager
    if _overnight_manager is None:
        _overnight_manager = OvernightManager(bot)
    return _overnight_manager


__all__ = [
    "OvernightManager",
    "OvernightDecision",
    "get_overnight_manager",
]