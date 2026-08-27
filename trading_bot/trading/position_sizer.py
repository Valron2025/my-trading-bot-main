# trading_bot/trading/position_sizer.py
"""Расчёт размера позиции с УЛУЧШЕННЫМ использованием маржи (использует новые параметры из config)"""

from datetime import time as dt_time
from typing import Optional, Tuple

from ..config import config
from ..models import StockCandidate, OrderSide
from ..utils.time_utils import get_moscow_time
from ..risk.capital_manager import CapitalManager
from ..logger import info, success, warning, error, debug


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


class PositionSizer:
    """
    Расчёт размера позиции с УЛУЧШЕННЫМ использованием маржи

    Использует новые параметры из config.py:
    - margin_by_score: адаптивный коэффициент от силы сигнала
    - position_size_by_margin: корректировка от текущей маржи
    - margin_call_warning/critical: защита от маржин-колла
    - use_margin_for_long: разрешение на маржу для LONG
    """

    def __init__(self, bot):
        self.bot = bot
        self.capital_manager: Optional[CapitalManager] = None

    def init_capital_manager(self, total_capital: float):
        if self.capital_manager is None:
            self.capital_manager = CapitalManager(total_capital)
            info("✅ CapitalManager инициализирован")
        else:
            self.capital_manager.update_capital(total_capital)

    # ================================================================
    # 1. АДАПТИВНЫЙ КОЭФФИЦИЕНТ МАРЖИ (из config)
    # ================================================================

    def _get_margin_multiplier_by_score(self, score: int) -> float:
        """Адаптивный коэффициент маржи в зависимости от силы сигнала (из config)"""
        for level, cfg in config.margin_by_score.items():
            if score >= cfg['min_score']:
                return cfg['multiplier']
        return 0.1

    # ================================================================
    # 2. КОРРЕКТИРОВКА ОТ ТЕКУЩЕЙ МАРЖИ (из config)
    # ================================================================

    def _get_margin_adjustment(self, margin_rate: float) -> float:
        """Корректировка размера в зависимости от текущей маржи (из config)"""
        for level, cfg in config.position_size_by_margin.items():
            if margin_rate <= cfg['max_margin']:
                return cfg['multiplier']
        return 0.3

    # ================================================================
    # 3. ПРОВЕРКА БЕЗОПАСНОСТИ МАРЖИ (из config)
    # ================================================================

    def _check_margin_safety(self, margin_rate: float, required_margin: float) -> Tuple[bool, str]:
        """Проверка безопасности маржи перед открытием позиции"""
        if margin_rate > config.margin_call_critical:
            return False, f"🚨 КРИТИЧЕСКАЯ МАРЖА: {margin_rate:.1f}% > {config.margin_call_critical}%"

        if margin_rate > config.margin_call_warning:
            warning(f"⚠️ ВЫСОКАЯ МАРЖА: {margin_rate:.1f}% > {config.margin_call_warning}%")
            new_margin = margin_rate + (required_margin / 100)
            if new_margin > config.margin_call_critical:
                return False, f"Сделка поднимет маржу до {new_margin:.1f}% > {config.margin_call_critical}%"

        available, total, _ = _get_tbank().get_available_funds()
        if available < required_margin * 1.1:
            return False, f"Недостаточно средств: нужно {required_margin:.0f}₽, есть {available:.0f}₽"

        return True, "OK"

    # ================================================================
    # 4. ОСНОВНОЙ МЕТОД
    # ================================================================

    def calculate(self, stock: StockCandidate, available_funds: float, score: int = 0) -> int:
        """Расчёт размера позиции с УЛУЧШЕННЫМ использованием маржи"""
        
        try:
            from trading_bot.risk.position_manager import position_manager
            existing = position_manager.get_position(stock.figi)
            if existing:
                existing_side = existing.side.value if hasattr(existing.side, 'value') else str(existing.side)
                new_side = stock.side.value if hasattr(stock.side, 'value') else str(stock.side)
                if existing_side == new_side:
                    warning(f"⚠️ {stock.ticker}: уже есть позиция {existing_side}, не открываем новую")
                    return 0
        except Exception as e:
            debug(f"Ошибка проверки дублирования: {e}")

        try:
            _, total_capital, _ = _get_tbank().get_available_funds()
            self.init_capital_manager(total_capital)
        except Exception:
            pass

        # ✅ ПЕРЕДАЁМ АНАЛИЗ В position_opener
        if stock.side == OrderSide.SHORT:
            return self._calculate_short(stock, available_funds, score)
        else:
            return self._calculate_long(stock, available_funds, score)

    # ================================================================
    # 5. РАСЧЁТ LONG С УЛУЧШЕННОЙ МАРЖОЙ
    # ================================================================

    def _calculate_long(self, stock: StockCandidate, available_funds: float, score: int = 0) -> int:
        """Расчёт LONG позиции с УЛУЧШЕННЫМ использованием маржи"""
        
        price = stock.price
        lot = stock.lot
        ticker = stock.ticker
        
        available, total, _ = _get_tbank().get_available_funds()
        margin_info = _get_tbank().get_margin_info()
        margin_rate = margin_info.get('margin_rate', 0)
        available_margin = margin_info.get('available_margin', 0)
        
        # ========== 1. АДАПТИВНЫЙ КОЭФФИЦИЕНТ МАРЖИ ==========
        margin_multiplier = self._get_margin_multiplier_by_score(score)
        
        # ========== 2. КОРРЕКТИРОВКА ОТ ТЕКУЩЕЙ МАРЖИ ==========
        margin_adjustment = self._get_margin_adjustment(margin_rate)
        effective_multiplier = min(0.7, margin_multiplier * margin_adjustment)
        
        # ========== 3. ДОСТУПНО С УЧЁТОМ МАРЖИ ==========
        if config.use_margin_for_long:
            max_margin_to_use = available_margin * config.margin_usage_ratio * effective_multiplier
            total_available = total + max_margin_to_use
        else:
            total_available = total
        
        # ========== 4. БАЗОВЫЙ РАЗМЕР ==========
        if self.capital_manager:
            volatility = self._get_volatility(ticker)
            position_config = self.capital_manager.calculate_position_size(
                score=score,
                volatility=volatility,
                is_short=False
            )
            base_pct = position_config['size_pct'] / 100
        else:
            base_pct = 0.08 if total > 10000 else 0.10
        
        max_position_value = total_available * base_pct
        
        # ========== 5. ПРОВЕРКА БЕЗОПАСНОСТИ ==========
        required_margin = max_position_value * 0.2
        safe, reason = self._check_margin_safety(margin_rate, required_margin)
        if not safe:
            warning(f"⛔ {ticker}: {reason}")
            if margin_rate > config.margin_call_warning:
                max_position_value = max_position_value * 0.5
            else:
                return 0
        
        # ========== 6. РАСЧЁТ КОЛИЧЕСТВА (В ШТУКАХ) ==========
        quantity = int(max_position_value / price)
        original_quantity = quantity
        
        # ✅ КОРРЕКТИРОВКА ПО ЛОТУ (quantity в штуках, кратно lot)
        if lot > 1:
            quantity = (quantity // lot) * lot
            if quantity == 0:
                quantity = lot
            debug(f"   ➜ Корректировка по лоту {lot}: {original_quantity} → {quantity} шт")
        
        # Проверка: достаточно ли средств для минимального лота
        if quantity < lot:
            lot_cost = lot * price
            if lot_cost <= total * config.adaptive_position_size_pct:
                quantity = lot
            else:
                warning(f"⚠️ Недостаточно средств даже для 1 лота {ticker}: {lot_cost:.0f}₽ > {total * config.adaptive_position_size_pct:.0f}₽")
                return 0
        
        total_cost = quantity * price
        stop_loss_price = price * (1 - config.stop_loss_pct / 100)
        take_profit_price = price * (1 + config.take_profit_pct / 100)
        
        # Проверка остатка после сделки
        remaining_after = available - total_cost
        if remaining_after < config.min_reserve_after_trade and quantity > lot:
            warning(f"   ⚠️ После сделки останется {remaining_after:.0f}₽ < {config.min_reserve_after_trade}₽")
            quantity -= lot
            total_cost = quantity * price
        
        # ========== 7. ЛОГИРОВАНИЕ ==========
        info(f"\n{'─' * 55}")
        info(f"📊 LONG ПОЗИЦИЯ: {ticker}")
        info(f"   💰 Цена:           {price:.2f}₽")
        info(f"   📦 Лот:            {lot} шт")
        info(f"   💵 Капитал:        {total:.0f}₽")
        info(f"   📈 Маржа:          {margin_rate:.1f}% (доступно {available_margin:.0f}₽)")
        info(f"   🎯 Сигнал:         {score} (коэф. маржи {margin_multiplier:.1f}x)")
        info(f"   📊 Коррекция:      {margin_adjustment:.1f}x → итого {effective_multiplier:.1f}x")
        info(f"   💰 Доступно:       {total_available:.0f}₽")
        info(f"   📊 Размер:         {base_pct * 100:.1f}% = {max_position_value:.0f}₽")
        info(f"   🔢 Количество:     {original_quantity} → {quantity} шт ({quantity//lot} лотов)")
        info(f"   💰 Сумма сделки:   {total_cost:.0f}₽ ({total_cost / total * 100:.1f}%)")
        info(f"   🛑 Стоп-лосс:      {stop_loss_price:.2f}₽ (-{config.stop_loss_pct}%)")
        info(f"   🎯 Тейк-профит:    {take_profit_price:.2f}₽ (+{config.take_profit_pct}%)")
        info(f"   💰 Остаток:        {remaining_after:.0f}₽")
        info(f"{'─' * 55}")
        
        return quantity

    # ================================================================
    # 6. РАСЧЁТ SHORT С УЛУЧШЕННОЙ МАРЖОЙ
    # ================================================================

    def _calculate_short(self, stock: StockCandidate, available_funds: float, score: int = 0) -> int:
        """Расчёт SHORT позиции с УЛУЧШЕННЫМ использованием маржи"""
        
        price = stock.price
        lot = stock.lot
        ticker = stock.ticker
        
        available, total, _ = _get_tbank().get_available_funds()
        margin_info = _get_tbank().get_margin_info()
        margin_rate = margin_info.get('margin_rate', 0)
        available_margin = margin_info.get('available_margin', 0)
        used_margin = margin_info.get('used_margin', 0)
        
        # ========== 1. ПРОВЕРКА ДОСТУПНОСТИ SHORT ==========
        if total < config.min_capital_for_short:
            info(f"   🔻 SHORT недоступен: капитал {total:.0f}₽ < {config.min_capital_for_short}₽")
            return 0
        
        if margin_rate > config.margin_call_warning:
            warning(f"   🔻 SHORT недоступен: маржа {margin_rate:.1f}% > {config.margin_call_warning}%")
            return 0
        
        # ========== 2. АДАПТИВНЫЙ КОЭФФИЦИЕНТ ==========
        margin_multiplier = self._get_margin_multiplier_by_score(score)
        margin_adjustment = self._get_margin_adjustment(margin_rate)
        effective_multiplier = min(0.5, margin_multiplier * margin_adjustment)
        
        # ========== 3. ДОСТУПНАЯ МАРЖА ДЛЯ SHORT ==========
        max_margin_to_use = (available_margin - used_margin) * config.margin_usage_ratio * effective_multiplier
        max_margin_to_use = min(max_margin_to_use, total * 0.3)
        
        if max_margin_to_use <= 0:
            warning(f"   🔻 Нет доступной маржи для SHORT")
            return 0
        
        # ========== 4. БАЗОВЫЙ РАЗМЕР ==========
        if self.capital_manager:
            volatility = self._get_volatility(ticker)
            position_config = self.capital_manager.calculate_position_size(
                score=score,
                volatility=volatility,
                is_short=True
            )
            short_pct = position_config['size_pct'] / 100
        else:
            short_pct = 0.08 if total > 10000 else 0.05
        
        max_position_value = min(max_margin_to_use, total * short_pct)
        
        # ========== 5. ПРОВЕРКА БЕЗОПАСНОСТИ ==========
        required_margin = max_position_value * 0.3
        safe, reason = self._check_margin_safety(margin_rate, required_margin)
        if not safe:
            warning(f"⛔ {ticker} SHORT: {reason}")
            return 0
        
        # ========== 6. РАСЧЁТ КОЛИЧЕСТВА (В ШТУКАХ) ==========
        quantity = int(max_position_value / price)
        original_quantity = quantity
        
        # ✅ КОРРЕКТИРОВКА ПО ЛОТУ (quantity в штуках, кратно lot)
        if lot > 1:
            quantity = (quantity // lot) * lot
            if quantity == 0:
                quantity = lot
            debug(f"   ➜ Корректировка по лоту {lot}: {original_quantity} → {quantity} шт")
        
        if quantity < lot:
            lot_cost = lot * price
            if lot_cost <= total * config.adaptive_position_size_pct * 1.2:
                quantity = lot
            else:
                return 0
        
        # ========== 7. ПРОВЕРКА СРЕДСТВ ДЛЯ ЗАКРЫТИЯ ==========
        worst_case_price = price * 1.10
        buy_back_cost = quantity * worst_case_price * 1.05
        
        if buy_back_cost > available * 0.85:
            warning(f"   ⚠️ Недостаточно средств для закрытия SHORT при +10%")
            max_safe_qty = int(available * 0.8 / worst_case_price)
            if max_safe_qty >= lot:
                quantity = (max_safe_qty // lot) * lot
                buy_back_cost = quantity * worst_case_price * 1.05
            else:
                return 0
        
        total_cost = quantity * price
        stop_loss_price = price * (1 + config.stop_loss_pct / 100)
        take_profit_price = price * (1 - config.take_profit_pct / 100)
        
        # ========== 8. ЛОГИРОВАНИЕ ==========
        info(f"\n{'─' * 55}")
        info(f"📊 SHORT ПОЗИЦИЯ: {ticker}")
        info(f"   💰 Цена:           {price:.2f}₽")
        info(f"   📦 Лот:            {lot} шт")
        info(f"   💵 Капитал:        {total:.0f}₽")
        info(f"   📈 Маржа:          {margin_rate:.1f}% (доступно {available_margin:.0f}₽)")
        info(f"   🎯 Сигнал:         {score} (коэф. маржи {margin_multiplier:.1f}x)")
        info(f"   📊 Коррекция:      {margin_adjustment:.1f}x → итого {effective_multiplier:.1f}x")
        info(f"   💰 Доступно:       {max_position_value:.0f}₽")
        info(f"   🔢 Количество:     {original_quantity} → {quantity} шт ({quantity//lot} лотов)")
        info(f"   💰 Сумма сделки:   {total_cost:.0f}₽")
        info(f"   🛑 Стоп-лосс:      {stop_loss_price:.2f}₽ (+{config.stop_loss_pct}%)")
        info(f"   🎯 Тейк-профит:    {take_profit_price:.2f}₽ (-{config.take_profit_pct}%)")
        info(f"   💪 Запас:          {available - buy_back_cost:.0f}₽")
        info(f"{'─' * 55}")
        
        return quantity

    # ================================================================
    # 7. ВСПОМОГАТЕЛЬНЫЕ МЕТОДЫ
    # ================================================================

    def _get_volatility(self, ticker: str) -> float:
        try:
            from trading_bot.analysis.technical_analyzer import analyzer
            candles = analyzer.fetch_candles(ticker, days=5)
            if len(candles) >= 20:
                prices = [c[0] for c in candles[-20:]]
                returns = []
                for i in range(1, len(prices)):
                    if prices[i - 1] > 0:
                        returns.append((prices[i] - prices[i - 1]) / prices[i - 1])
                if returns:
                    return sum(abs(r) for r in returns) / len(returns)
        except Exception as e:
            debug(f"Ошибка расчёта волатильности для {ticker}: {e}")
        return 0.01

    def _get_minutes_to_end(self):
        now = get_moscow_time()
        current_time = now.time()
        MAIN_END = dt_time(18, 59)
        EVENING_END = dt_time(23, 49, 59)

        if current_time <= MAIN_END:
            end_time = now.replace(hour=18, minute=59, second=0, microsecond=0)
            minutes_left = (end_time - now).total_seconds() / 60
            return minutes_left, "main"
        else:
            end_time = now.replace(hour=23, minute=49, second=59, microsecond=0)
            minutes_left = (end_time - now).total_seconds() / 60
            return minutes_left, "evening"