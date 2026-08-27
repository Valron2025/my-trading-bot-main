"""Открытие позиций (LONG и SHORT)"""

from ..logger import info, success, warning, error, debug, get_logger

import time
from datetime import datetime
from typing import Optional, Tuple, Dict

from ..config import config
from ..models import StockCandidate, OrderSide, ShortValidationResult

from ..utils.time_utils import get_moscow_time


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


def _get_telegram():
    from trading_bot.telegram.telegram_notifier import get_telegram_notifier
    return get_telegram_notifier()


class PositionOpener:
    """Открытие Long и Short позиций"""

    # Константы
    MIN_RESERVE = 300.0
    CLOSE_BUFFER = 1.05
    WORST_CASE_BUFFER = 1.10
    MAX_POSITION_PCT = 0.95
    MAX_SAFE_PCT = 0.85
    MAX_SHORT_SIZE_PCT = 0.3
    MAX_MARGIN_USAGE_PCT = 0.7
    PENDING_TIMEOUT_SECONDS = 30

    def __init__(self, bot):
        self.bot = bot
        self._long_pending = {}
        self._short_pending = {}
        self._temp_tp = None
        self._temp_sl = None
        self._temp_ts = None

    def _check_existing_position(self, figi: str, ticker: str) -> bool:
        """Проверка: нет ли уже позиции по этому тикеру"""
        try:
            from trading_bot.risk.position_manager import position_manager
            existing = position_manager.get_position(figi)
            if existing:
                warning(f"⚠️ УЖЕ ЕСТЬ ПОЗИЦИЯ по {ticker} ({existing.side.value})")
                warning(f"   Нельзя открыть вторую позицию по тому же инструменту!")
                return False
        except Exception as e:
            debug(f"Ошибка проверки существующей позиции: {e}")
        return True

    def _check_pending(self, pending_dict: dict, key: str, stock_name: str) -> bool:
        """Проверка на дублирование заявки"""
        if key in pending_dict:
            elapsed = (get_moscow_time() - pending_dict[key]).seconds
            if elapsed < self.PENDING_TIMEOUT_SECONDS:
                warning(f"⚠️ Заявка для {stock_name} уже отправлена {elapsed}с назад")
                return False
        pending_dict[key] = get_moscow_time()
        return True

    def _calculate_long_quantity(self, stock: StockCandidate, quantity: int, 
                                available: float, available_margin: float) -> int:
        """Расчёт оптимального количества для LONG позиции"""
        price = stock.price
        lot = stock.lot
        total_cost = quantity * price
        
        # Проверка: достаточно ли средств
        if available > 0 and total_cost > available * self.MAX_POSITION_PCT:
            original_qty = quantity
            max_qty = int((available * 0.9) / price / lot) * lot
            if max_qty >= lot:
                quantity = max_qty
                total_cost = quantity * price
                warning(f"   ⚠️ Уменьшаем позицию: {original_qty} → {quantity} шт из-за недостатка средств")
            else:
                return 0

        # Проверка: хватит ли средств для закрытия при стопе
        stop_loss_price = price * (1 - config.stop_loss_pct / 100)
        required_for_close = quantity * stop_loss_price * self.CLOSE_BUFFER
        total_available = available + available_margin
        
        if total_available > 0 and required_for_close > total_available * 0.9:
            warning(f"   ⚠️ Недостаточно средств для закрытия при стопе, уменьшаем позицию...")
            original_qty = quantity
            max_safe_position = total_available * self.MAX_SAFE_PCT
            max_qty = int(max_safe_position / stop_loss_price / lot) * lot
            if max_qty >= lot:
                quantity = max_qty
                warning(f"   ⚠️ Уменьшаем позицию: {original_qty} → {quantity} шт")
            else:
                return 0

        # Проверка остатка после сделки
        if available > 0:
            remaining_after = available - (quantity * price)
            if remaining_after < self.MIN_RESERVE:
                warning(f"   ⚠️ После сделки останется всего {remaining_after:.0f}₽ (минимум {self.MIN_RESERVE}₽)")
                if quantity > lot:
                    original_qty = quantity
                    quantity -= lot
                    warning(f"   ⚠️ Уменьшаем позицию: {original_qty} → {quantity} шт")

        # ✅ Корректировка кратности лоту
        quantity = self._adjust_to_lot(quantity, lot)
        
        return quantity


    def _calculate_short_quantity(self, stock: StockCandidate, quantity: int,
                                available: float, available_margin: float) -> int:
        """Расчёт оптимального количества для SHORT позиции"""
        price = stock.price
        lot = stock.lot
        
        # Проверка средств для закрытия при росте цены на 10%
        worst_case_price = price * 1.10
        required_for_close = quantity * worst_case_price * self.CLOSE_BUFFER
        
        if required_for_close > available * self.MAX_SAFE_PCT:
            warning(f"\n⚠️ НЕДОСТАТОЧНО СРЕДСТВ ДЛЯ ЗАКРЫТИЯ SHORT ПРИ РОСТЕ ЦЕНЫ!")
            warning(f"   Требуется для закрытия в худшем случае: {required_for_close:.0f}₽")
            warning(f"   Доступно средств: {available:.0f}₽")
            
            max_safe_qty = int(available * self.MAX_SAFE_PCT / worst_case_price)
            if max_safe_qty >= lot:
                new_quantity = (max_safe_qty // lot) * lot
                if new_quantity > 0:
                    warning(f"   Уменьшаем позицию: {quantity} → {new_quantity} шт")
                    quantity = new_quantity
                else:
                    return 0
            else:
                return 0
        
        # Проверка размера позиции (не более 30% капитала)
        entry_value = quantity * price
        total_available = available + available_margin
        if entry_value > total_available * self.MAX_SHORT_SIZE_PCT:
            warning(f"\n⚠️ СЛИШКОМ БОЛЬШАЯ ПОЗИЦИЯ!")
            warning(f"   Сумма сделки: {entry_value:.0f}₽ ({entry_value / total_available * 100:.0f}% капитала)")
            max_qty = int(total_available * self.MAX_SHORT_SIZE_PCT / price / max(lot, 1)) * lot
            if max_qty >= lot:
                quantity = max_qty
                warning(f"   Уменьшаем позицию до {quantity} шт")
            else:
                return 0
        
        # Проверка остатка после открытия
        margin_required = entry_value * 0.5
        remaining_after = available - margin_required
        required_for_worst_case = quantity * price * self.WORST_CASE_BUFFER * self.CLOSE_BUFFER
        
        if remaining_after < required_for_worst_case * 0.5:
            warning(f"\n⚠️ ПОСЛЕ ОТКРЫТИЯ SHORT НЕ ХВАТИТ СРЕДСТВ ДЛЯ ЗАКРЫТИЯ!")
            warning(f"   Потребуется залог: {margin_required:.0f}₽")
            warning(f"   После открытия останется: {remaining_after:.0f}₽")
            max_qty = int((available - required_for_worst_case * 0.5) / (price * 0.5) / lot) * lot
            if max_qty >= lot and max_qty < quantity:
                quantity = max_qty
                warning(f"   Уменьшаем позицию до {quantity} шт")
            else:
                return 0
        
        # ✅ Корректировка кратности лоту
        quantity = self._adjust_to_lot(quantity, lot)
        
        return quantity


    def _adjust_to_lot(self, quantity: int, lot: int) -> int:
        """Корректировка количества для кратности лоту"""
        if quantity <= 0:
            return 0
        if quantity % lot != 0:
            original_qty = quantity
            quantity = (quantity // lot) * lot
            if quantity <= 0:
                quantity = lot
            debug(f"   🔧 Корректировка кратности лоту: {original_qty} → {quantity} шт (лот {lot})")
        return quantity

    def _add_temp_skip(self, figi: str, error_code: str = "", minutes: int = 10):
        """Добавление временной блокировки"""
        try:
            from trading_bot.risk.position_manager import position_manager

            NO_BLOCK_ERRORS = {
                "30079": "рынок закрыт или инструмент временно недоступен",
                "30049": "торги приостановлены (выходной день)",
                "30014": "инструмент не найден"
            }

            for code, msg in NO_BLOCK_ERRORS.items():
                if code in error_code:
                    warning(f"⏸️ {figi}: {msg}, повторная попытка в следующем цикле")
                    return

            position_manager.add_temp_skip(figi, minutes)
            warning(f"🔒 {figi} заблокирован на {minutes} мин (ошибка: {error_code[:50]})")

        except ImportError:
            pass

    def _add_temp_skip_adaptive(self, figi: str, error_code: str = "", minutes: int = 10):
        """Адаптивная временная блокировка"""
        try:
            from trading_bot.risk.position_manager import position_manager
            position_manager.add_temp_skip_adaptive(figi, error_code=error_code, minutes=minutes)
        except ImportError:
            pass

    def _calculate_sltp_from_analysis(self, stock: StockCandidate, side: OrderSide) -> Dict[str, float]:
        """
        Расчёт TP/SL на основе АНАЛИЗА (использует существующие методы)
        
        Приоритет:
        1. AdaptiveTPSLCalculator.calculate() — самый полный
        2. TechnicalAnalyzer.calculate_dynamic_sltp() — если нет свечей
        3. Конфиг — если ничего не работает
        """
        try:
            # ✅ 1. ПЫТАЕМСЯ ИСПОЛЬЗОВАТЬ ADAPTIVE TP/SL (из книги Чеботарева)
            from trading_bot.analysis.adaptive_tp_sl import adaptive_tpsl
            
            adaptive_params = adaptive_tpsl.calculate(
                figi=stock.figi,
                current_price=stock.price,
                side=side.value if hasattr(side, 'value') else str(side),
                days=30
            )
            
            if adaptive_params and adaptive_params.get('confidence', 0) > 50:
                info(f"📊 Adaptive TP/SL: {adaptive_params['method']} (confidence={adaptive_params['confidence']}%)")
                return {
                    'take_profit_pct': adaptive_params['take_profit_pct'],
                    'stop_loss_pct': adaptive_params['stop_loss_pct'],
                    'trailing_stop_pct': adaptive_params['trailing_stop_pct'],
                    'atr_pct': adaptive_params.get('atr_pct', 0),
                    'rsi': adaptive_params.get('rsi', 50),
                    'trend': adaptive_params.get('trend', 'neutral'),
                    'confidence': adaptive_params.get('confidence', 50),
                    'method': 'adaptive_tpsl'
                }
        
        except Exception as e:
            debug(f"Adaptive TP/SL недоступен: {e}")
        
        try:
            # ✅ 2. ПЫТАЕМСЯ ИСПОЛЬЗОВАТЬ DYNAMIC SLTP ИЗ TECHNICAL ANALYZER
            from trading_bot.analysis.technical_analyzer import analyzer
            
            # Получаем свечи
            candles = analyzer.fetch_candles(stock.ticker, interval_minutes=5, days=5)
            if candles and len(candles) >= 20:
                prices = [c[0] for c in candles]
                volumes = [c[1] for c in candles]
                
                dynamic_sltp = analyzer.calculate_dynamic_sltp(
                    prices=prices,
                    volumes=volumes,
                    side=side.value if hasattr(side, 'value') else str(side)
                )
                
                if dynamic_sltp and dynamic_sltp.get('take_profit', 0) > 0:
                    info(f"📊 Dynamic SLTP: atr={dynamic_sltp['atr_pct']:.2f}%, vol={dynamic_sltp['volatility']:.2f}%")
                    return {
                        'take_profit_pct': dynamic_sltp['take_profit'],
                        'stop_loss_pct': dynamic_sltp['stop_loss'],
                        'trailing_stop_pct': dynamic_sltp['trailing'],
                        'atr_pct': dynamic_sltp['atr_pct'],
                        'volatility': dynamic_sltp['volatility'],
                        'volume_impulse': dynamic_sltp.get('volume_impulse', 1.0),
                        'method': 'dynamic_sltp'
                    }
        
        except Exception as e:
            debug(f"Dynamic SLTP недоступен: {e}")
        
        # ✅ 3. ИСПОЛЬЗУЕМ КОНФИГ (если анализ не сработал)
        from trading_bot.config import config
        
        info(f"📊 Используем конфиг: SL={config.stop_loss_pct}%, TP={config.take_profit_pct}%")
        return {
            'take_profit_pct': config.take_profit_pct,
            'stop_loss_pct': config.stop_loss_pct,
            'trailing_stop_pct': config.trailing_stop_pct,
            'method': 'config'
        }

    def _register_position(self, stock: StockCandidate, quantity: int, side: OrderSide, timeframe: int = 5):
        """
        Регистрация позиции с РАСЧЁТОМ SL/TP НА ОСНОВЕ АНАЛИЗА
        """
        try:
            from trading_bot.risk.position_manager import position_manager
            from trading_bot.config import config
            
            # ✅ ИСПОЛЬЗУЕМ АНАЛИЗ ДЛЯ РАСЧЁТА SL/TP
            sltp = self._calculate_sltp_from_analysis(stock, side)
            
            # ✅ ЛОГИРУЕМ РЕЗУЛЬТАТ
            info(f"\n{'─' * 55}")
            info(f"📊 АНАЛИТИЧЕСКИЙ SL/TP ДЛЯ {stock.ticker}:")
            info(f"   📈 Метод: {sltp.get('method', 'unknown')}")
            if 'atr_pct' in sltp:
                info(f"   📊 ATR: {sltp['atr_pct']:.2f}%")
            if 'volatility' in sltp:
                info(f"   📈 Волатильность: {sltp['volatility']:.2f}%")
            if 'confidence' in sltp:
                info(f"   🎯 Уверенность: {sltp['confidence']}%")
            info(f"   🛑 SL: -{sltp['stop_loss_pct']:.2f}%")
            info(f"   🎯 TP: +{sltp['take_profit_pct']:.2f}%")
            info(f"   🔻 TS: {sltp['trailing_stop_pct']:.2f}%")
            info(f"{'─' * 55}")
            
            # ✅ СОЗДАЁМ ПОЗИЦИЮ С РАССЧИТАННЫМИ ПАРАМЕТРАМИ
            position = position_manager.add_position(
                figi=stock.figi,
                ticker=stock.ticker,
                quantity=quantity,
                price=stock.price,
                side=side,
                take_profit_pct=sltp['take_profit_pct'],
                stop_loss_pct=sltp['stop_loss_pct'],
                trailing_stop_pct=sltp['trailing_stop_pct']
            )
            
            if position:
                position.timeframe = timeframe
                info(f"✅ Позиция {stock.ticker} зарегистрирована")
                return position
                
        except Exception as e:
            error(f"❌ Ошибка регистрации позиции {stock.ticker}: {e}")
            return None

    # ========== ✅ ИСПРАВЛЕННАЯ ПРОВЕРКА ТОРГОВОГО СТАТУСА ==========
    
    def _check_trading_status(self, figi: str, ticker: str) -> Tuple[bool, str]:
        """
        ПРОВЕРКА ТОРГОВОГО СТАТУСА ПЕРЕД ЗАЯВКОЙ
        В OTC режиме пропускаем проверку!
        
        Args:
            figi: FIGI инструмента
            ticker: Тикер для логирования
        
        Returns:
            (can_trade, reason)
        """
        try:
            # ✅ В OTC режиме пропускаем проверку статуса
            if config.is_otc_mode:
                debug(f"🌙 OTC режим: пропускаем проверку статуса для {ticker}")
                return True, "OTC режим"
            
            tbank = _get_tbank()
            
            status = tbank.get_trading_status(figi)
            
            if not status:
                return False, "не удалось получить статус торгов"
            
            if not status.get('api_trade_available', False):
                return False, f"API торговля недоступна"
            
            status_code = status.get('status', '')
            if status_code in ('CLOSED', 'CLOSING', 'BREAK'):
                return False, f"рынок закрыт (status={status_code})"
            
            if status_code == 'AUCTION':
                return False, f"аукцион (status={status_code})"
            
            if tbank.is_confirmation_required(figi):
                return False, "требует подтверждения сделок (30240)"
            
            if status.get('blocked', False):
                return False, "инструмент заблокирован"
            
            return True, "OK"
            
        except Exception as e:
            debug(f"Ошибка проверки торгового статуса {ticker}: {e}")
            return False, f"ошибка: {e}"

    # ========== ✅ ИСПРАВЛЕННАЯ ПРОВЕРКА ГОТОВНОСТИ ИНСТРУМЕНТА ==========
    
    def _is_instrument_ready_for_trading(self, figi: str, ticker: str) -> Tuple[bool, str]:
        """
        Единая проверка готовности инструмента к торговле
        В OTC режиме пропускаем проверку!
        
        Args:
            figi: FIGI инструмента
            ticker: Тикер для логирования
        
        Returns:
            Tuple[bool, str]: (готов, причина)
        """
        # ✅ В OTC режиме пропускаем проверку
        if config.is_otc_mode:
            debug(f"🌙 OTC режим: пропускаем проверку готовности для {ticker}")
            return True, "OTC режим"
        
        tbank = _get_tbank()
        
        # 1. Проверка доступности инструмента
        can_trade, reason = tbank.is_instrument_tradable(figi)
        if not can_trade:
            return False, f"инструмент недоступен: {reason}"
        
        # 2. Проверка подтверждения сделок
        if tbank.is_confirmation_required(figi):
            return False, "требует подтверждения сделок (30240)"
        
        # 3. Проверка статуса торгов
        status = tbank.get_trading_status(figi)
        if not status:
            return False, "не удалось получить статус торгов"
        
        if not status.get('api_trade_available', False):
            return False, "API торговля недоступна"
        
        return True, "OK"

    def open_long_market(self, stock: StockCandidate, quantity: int) -> bool:
        """Открытие LONG позиции с проверкой защитных механизмов"""

        from trading_bot.utils.time_utils import get_moscow_time
    
        now = get_moscow_time()
        if now.hour >= 18 and now.minute >= 55:
            warning(f"⏸️ До закрытия рынка менее 5 минут, пропускаем {stock.ticker}")
            return False

        # ========== 0. ПРОВЕРКА: НЕТ ЛИ УЖЕ ПОЗИЦИИ ==========
        if not self._check_existing_position(stock.figi, stock.ticker):
            return False

        # ========== ✅ ПРОВЕРКА ТОРГОВОГО СТАТУСА (с OTC пропуском) ==========
        can_trade, reason = self._check_trading_status(stock.figi, stock.ticker)
        if not can_trade:
            error(f"❌ {stock.ticker}: {reason}")
            if "30240" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="CONFIRMATION_REQUIRED", minutes=1440)
            elif "закрыт" in reason or "аукцион" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="MARKET_CLOSED", minutes=5)
            return False

        # ========== ПРОВЕРКА ЗАЩИТНЫХ МЕХАНИЗМОВ ==========
        can_open, reason = self._check_protection_before_open(stock)
        if not can_open:
            error(f"🛡️ НЕЛЬЗЯ ОТКРЫВАТЬ {stock.ticker}: {reason}")
            if "просадка" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="DRAWDOWN_PROTECTION", minutes=30)
            elif "Маржа" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="MARGIN_TOO_HIGH", minutes=15)
            elif "Резерв" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="LOW_RESERVE", minutes=10)
            return False

        # ========== 1. ПРОВЕРКА ФЛАГА ОСТАНОВКИ ==========
        if self.bot._shutting_down:
            warning(f"🛑 Бот останавливается, пропускаем покупку {stock.name}")
            return False

        # ========== 2. ✅ ПРОВЕРКА РЫНКА (С ПРОПУСКОМ В OTC) ==========
        # Проверка через _is_instrument_ready_for_trading уже есть ниже
        # Дополнительная проверка is_market_open больше не нужна, т.к. _check_trading_status её заменяет

        # ========== 3. ЕДИНАЯ ПРОВЕРКА ГОТОВНОСТИ ИНСТРУМЕНТА ==========
        is_ready, reason = self._is_instrument_ready_for_trading(stock.figi, stock.ticker)
        if not is_ready:
            error(f"❌ {stock.ticker}: {reason}")
            if "30240" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="CONFIRMATION_REQUIRED", minutes=1440)
            elif "недоступен" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="NOT_TRADABLE", minutes=10)
            return False

        # ========== 4. ПОЛУЧАЕМ АКТУАЛЬНЫЕ ДАННЫЕ ==========
        tbank = _get_tbank()
        try:
            available, total, _ = tbank.get_available_funds()
            margin_info = tbank.get_margin_info()
            available_margin = margin_info.get('available_margin', 0)
            margin_rate = margin_info.get('margin_rate', 0)

            info(f"\n📊 ДАННЫЕ ДЛЯ ПОКУПКИ {stock.name}:")
            info(f"   💰 Цена: {stock.price:.2f}₽")
            info(f"   📦 Лот: {stock.lot} шт")
            info(f"   💵 Свободно средств: {available:.2f}₽")
            info(f"   📈 Доступно маржи: {available_margin:.2f}₽")
            info(f"   📊 Текущая маржа: {margin_rate:.1f}%")
            info(f"   🎯 Score сигнала: {stock.analysis.score}")
        except Exception as e:
            debug(f"Не удалось получить данные для проверки: {e}")
            available = 0
            available_margin = 0
            margin_rate = 0

        # ========== 5. ОПРЕДЕЛЯЕМ ТИП ЗАЯВКИ ==========
        order_type, reason = tbank.get_recommended_order_type(stock.figi, stock.analysis.score)
        info(f"   📋 Тип заявки: {order_type} ({reason})")

        # ========== 6. РАСЧЁТ ОПТИМАЛЬНОГО РАЗМЕРА ==========
        quantity = self._calculate_long_quantity(stock, quantity, available, available_margin)
        
        if quantity <= 0:
            error(f"❌ Невозможно открыть позицию: расчётное количество = 0")
            return False

        total_cost = quantity * stock.price
        stop_loss_price = stock.price * (1 - config.stop_loss_pct / 100)

        info(f"\n📊 ИТОГОВЫЙ РАСЧЁТ:")
        info(f"   🔢 Количество: {quantity} шт (лот: {stock.lot} шт)")
        info(f"   💰 Сумма сделки: {total_cost:.2f}₽")
        info(f"   🛑 Стоп-лосс: {stop_loss_price:.2f}₽")

        # ========== 7. ЗАЩИТА ОТ ДУБЛИРОВАНИЯ ==========
        pending_key = f"long_pending_{stock.figi}"
        if not self._check_pending(self._long_pending, pending_key, stock.name):
            return False

        # ========== 8. ИСПОЛНЕНИЕ ЗАЯВКИ ==========
        try:
            info(f"🟢 ОТПРАВКА ЗАЯВКИ: покупка {quantity} шт {stock.name}")
            
            use_market = (order_type == "MARKET")
            
            success_flag = tbank.buy(stock.figi, quantity, use_market=use_market)

            if success_flag:
                success(f"\n✅ КУПИЛИ {stock.name} ({quantity} шт)!")

                self._register_position(stock, quantity, OrderSide.LONG, timeframe=5)
                _get_telegram().send_trade_opened("LONG", stock.name, quantity, stock.price)

                if pending_key in self._long_pending:
                    del self._long_pending[pending_key]
                return True

            error(f"\n❌ НЕ УДАЛОСЬ открыть LONG позицию {stock.name}")
            if pending_key in self._long_pending:
                del self._long_pending[pending_key]
            return False

        except Exception as e:
            error(f"❌ Исключение при открытии LONG {stock.name}: {e}")
            if pending_key in self._long_pending:
                del self._long_pending[pending_key]
            return False

    def open_short_market(self, stock: StockCandidate, quantity: int) -> bool:
        """Открытие SHORT позиции с проверкой защитных механизмов"""

        # ========== 0. ПРОВЕРКА: НЕТ ЛИ УЖЕ ПОЗИЦИИ ==========
        if not self._check_existing_position(stock.figi, stock.ticker):
            return False

        # ========== ✅ ПРОВЕРКА ТОРГОВОГО СТАТУСА (с OTC пропуском) ==========
        can_trade, reason = self._check_trading_status(stock.figi, stock.ticker)
        if not can_trade:
            error(f"❌ {stock.ticker}: {reason}")
            if "30240" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="CONFIRMATION_REQUIRED", minutes=1440)
            elif "закрыт" in reason or "аукцион" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="MARKET_CLOSED", minutes=5)
            return False

        # ========== ПРОВЕРКА ЗАЩИТНЫХ МЕХАНИЗМОВ ==========
        can_open, reason = self._check_protection_before_open(stock)
        if not can_open:
            error(f"🛡️ НЕЛЬЗЯ ОТКРЫВАТЬ {stock.ticker}: {reason}")
            if "просадка" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="DRAWDOWN_PROTECTION", minutes=30)
            elif "Маржа" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="MARGIN_TOO_HIGH", minutes=15)
            elif "Резерв" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="LOW_RESERVE", minutes=10)
            return False

        # ========== 1. ПРОВЕРКА ФЛАГА ОСТАНОВКИ ==========
        if self.bot._shutting_down:
            warning(f"🛑 Бот останавливается, пропускаем продажу {stock.name}")
            return False

        # ========== 2. ПРОВЕРКА ВКЛЮЧЕН ЛИ SHORT ==========
        if not config.use_short:
            error(f"🔻 SHORT отключён автоматически! {stock.name} не будет открыт")
            self._add_temp_skip_adaptive(stock.figi, error_code="SHORT_DISABLED", minutes=1440)
            return False

        # ========== 3. ✅ ПРОВЕРКА РЫНКА (С ПРОПУСКОМ В OTC) ==========
        # Проверка через _is_instrument_ready_for_trading уже есть ниже

        # ========== 4. ЕДИНАЯ ПРОВЕРКА ГОТОВНОСТИ ИНСТРУМЕНТА ==========
        is_ready, reason = self._is_instrument_ready_for_trading(stock.figi, stock.ticker)
        if not is_ready:
            error(f"❌ {stock.ticker}: {reason}")
            if "30240" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="CONFIRMATION_REQUIRED", minutes=1440)
            elif "недоступен" in reason:
                self._add_temp_skip_adaptive(stock.figi, error_code="NOT_TRADABLE", minutes=10)
            return False

        # ========== 5. ПРОВЕРКА МАРЖИНАЛЬНОЙ ТОРГОВЛИ ==========
        tbank = _get_tbank()
        margin_allowed, margin_reason = tbank.check_margin_trading_allowed()
        if not margin_allowed:
            error(f"❌ Маржинальная торговля недоступна: {margin_reason}")
            self._add_temp_skip_adaptive(stock.figi, error_code="MARGIN_NOT_ALLOWED", minutes=60)
            return False

        # ========== 6. ПОЛУЧАЕМ АКТУАЛЬНЫЕ ДАННЫЕ ==========
        try:
            available, total, _ = tbank.get_available_funds()
            margin_info = tbank.get_margin_info()
            available_margin = margin_info.get('available_margin', 0)
            margin_rate = margin_info.get('margin_rate', 0)

            info(f"\n📊 ДАННЫЕ ДЛЯ SHORT {stock.name}:")
            info(f"   💰 Цена: {stock.price:.2f}₽")
            info(f"   📦 Лот: {stock.lot} шт")
            info(f"   💵 Свободно средств: {available:.2f}₽")
            info(f"   📈 Доступно маржи: {available_margin:.2f}₽")
            info(f"   📊 Текущая маржа: {margin_rate:.1f}%")
            info(f"   🎯 Score сигнала: {stock.analysis.score}")
        except Exception as e:
            debug(f"Не удалось получить данные для проверки: {e}")
            available = 0
            available_margin = 0
            margin_rate = 0

        # ========== 7. РАСЧЁТ ОПТИМАЛЬНОГО РАЗМЕРА ==========
        quantity = self._calculate_short_quantity(stock, quantity, available, available_margin)
        
        if quantity <= 0:
            error(f"❌ Невозможно открыть SHORT позицию: расчётное количество = 0")
            return False

        # ========== 8. ПРОВЕРКА МАРЖИ ==========
        if margin_rate >= 70:
            error(f"\n❌ СЛИШКОМ ВЫСОКОЕ ИСПОЛЬЗОВАНИЕ МАРЖИ!")
            error(f"   Текущая маржа: {margin_rate:.1f}% > 70%")
            self._add_temp_skip_adaptive(stock.figi, error_code="MARGIN_TOO_HIGH", minutes=30)
            return False

        # ========== 9. ЗАЩИТА ОТ ДУБЛИРОВАНИЯ ==========
        pending_key = f"short_pending_{stock.figi}"
        if not self._check_pending(self._short_pending, pending_key, stock.name):
            return False

        # ========== 10. ФИНАЛЬНЫЕ РАСЧЁТЫ ДЛЯ ЛОГИРОВАНИЯ ==========
        entry_value = quantity * stock.price
        stop_loss_price = stock.price * (1 + config.stop_loss_pct / 100)
        take_profit_price = stock.price * (1 - config.take_profit_pct / 100)
        
        info(f"\n{'=' * 50}")
        warning(f"⚠️ РЫНОЧНАЯ ПРОДАЖА (SHORT) {quantity} шт {stock.name}")
        info(f"   💰 Сумма: {entry_value:.0f}₽")
        info(f"   🛑 Залог: {entry_value * 0.5:.0f}₽ (~50% от суммы)")
        info(f"   🎯 Тейк-профит: {take_profit_price:.2f}₽")
        info(f"   🛑 Стоп-лосс: {stop_loss_price:.2f}₽")
        info(f"{'=' * 50}")

        # ========== 11. ИСПОЛНЕНИЕ ЗАЯВКИ ==========
        try:
            info(f"🔴 ОТПРАВКА ЗАЯВКИ: продажа SHORT {quantity} шт {stock.name}")

            if tbank.sell(stock.figi, quantity):
                success(f"\n✅ ПРОДАЛИ {stock.name} (SHORT)!")

                self._register_position(stock, quantity, OrderSide.SHORT, timeframe=5)
                _get_telegram().send_trade_opened("SHORT", stock.name, quantity, stock.price)

                if pending_key in self._short_pending:
                    del self._short_pending[pending_key]
                return True

            error(f"\n❌ НЕ УДАЛОСЬ открыть SHORT позицию {stock.name}")
            if pending_key in self._short_pending:
                del self._short_pending[pending_key]
            return False

        except Exception as e:
            error(f"\n❌ Исключение при открытии SHORT {stock.name}: {e}")
            if pending_key in self._short_pending:
                del self._short_pending[pending_key]
            return False

    def _validate_short(self, stock: StockCandidate, quantity: int) -> ShortValidationResult:
        """Комплексная валидация SHORT."""
        ticker = stock.ticker
        
        try:
            from trading_bot.risk.position_manager import position_manager
            if hasattr(position_manager, "get_position"):
                pos = position_manager.get_position(stock.figi)
                if pos is not None:
                    side_value = pos.side.value if hasattr(pos.side, 'value') else pos.side
                    return ShortValidationResult(
                        False, 
                        f"уже есть позиция по {ticker} (side={side_value})"
                    )
        except Exception as e:
            debug(f"Ошибка проверки позиции: {e}")
        
        if not config.use_short:
            return ShortValidationResult(False, "SHORT отключён в конфигурации")
        
        # ✅ В OTC режиме пропускаем часть проверок
        if not config.is_otc_mode:
            tbank = _get_tbank()
            can_trade, reason = tbank.is_instrument_tradable(stock.figi)
            if not can_trade:
                return ShortValidationResult(False, f"инструмент недоступен: {reason}")
            
            if tbank.is_confirmation_required(stock.figi):
                return ShortValidationResult(False, "требует подтверждения сделок (30240)")
            
            margin_allowed, margin_reason = tbank.check_margin_trading_allowed()
            if not margin_allowed:
                return ShortValidationResult(False, f"маржинальная торговля недоступна: {margin_reason}")
        
        # Проверка средств
        tbank = _get_tbank()
        available, total, _ = tbank.get_available_funds()
        worst_case_price = stock.price * 1.10
        required_for_close = quantity * worst_case_price * 1.05
        
        if required_for_close > available * 0.85:
            lot = stock.lot
            max_safe_qty = int(available * 0.7 / worst_case_price)
            if max_safe_qty >= lot:
                new_quantity = (max_safe_qty // lot) * lot
                if new_quantity > 0:
                    warning(f"   Уменьшаем позицию в валидации: {quantity} → {new_quantity} шт")
                    quantity = new_quantity
                    required_for_close = quantity * worst_case_price * 1.05
                    if required_for_close <= available * 0.85:
                        return ShortValidationResult(True, f"размер уменьшен до {quantity} шт", quantity=quantity)
                return ShortValidationResult(False, f"недостаточно средств даже для минимального лота")
            return ShortValidationResult(False, f"недостаточно средств: нужно {required_for_close:.0f}₽, доступно {available:.0f}₽")
        
        return ShortValidationResult(True, "OK", quantity=quantity)

    # ========== ПРОВЕРКА ЗАЩИТНЫХ МЕХАНИЗМОВ ==========
    
    def _check_protection_before_open(self, stock: StockCandidate) -> Tuple[bool, str]:
        """Проверка всех защитных механизмов перед открытием позиции."""
        try:
            from trading_bot.risk.position_manager import position_manager
            from trading_bot.config import config
            
            tbank = _get_tbank()
            available, total, _ = tbank.get_available_funds()
            
            # В OTC режиме пропускаем часть проверок
            if config.is_otc_mode:
                debug(f"🌙 OTC режим: упрощённая проверка защиты для {stock.ticker}")
                # Проверяем только резерв средств
                if available < self.MIN_RESERVE:
                    return False, f"Резерв {available:.0f}₽ < {self.MIN_RESERVE}₽"
                return True, "OTC режим — все проверки пройдены"
            
            # ===== 1. ВТОРОЙ ЭШЕЛОН ЗАЩИТЫ (правило 11) =====
            if hasattr(position_manager, 'drawdown_tracker'):
                equity_status = position_manager.drawdown_tracker.update_equity(total)
                
                if equity_status['drawdown_pct'] > 15.0:
                    return False, f"Второй эшелон: просадка {equity_status['drawdown_pct']:.1f}% > 15%"
                
                if equity_status['drawdown_pct'] > 10.0:
                    warning(f"⚠️ Просадка {equity_status['drawdown_pct']:.1f}% > 10% — осторожно!")
            
            # ===== 2. ТРИ ПРАВИЛА УСПЕШНОГО ТРЕЙДЕРА =====
            if hasattr(position_manager, 'apply_three_rules'):
                can_trade, reason = position_manager.apply_three_rules(available, total)
                if not can_trade:
                    return False, f"Три правила: {reason}"
            
            # ===== 3. КОНТРОЛЬ ПРОСАДКИ ПО ТАЙМ-ФРЕЙМАМ =====
            if hasattr(position_manager, 'drawdown_tracker'):
                tf_status = position_manager.drawdown_tracker.get_timeframe_status()
                if 5 in tf_status and tf_status[5].get('blocked', False):
                    return False, f"Тайм-фрейм 5мин заблокирован (просадка {tf_status[5]['drawdown']:.1f}%)"
            
            # ===== 4. ПРОВЕРКА МАРЖИ =====
            margin_info = tbank.get_margin_info()
            margin_rate = margin_info.get('margin_rate', 0)
            
            if margin_rate > 70:
                return False, f"Маржа {margin_rate:.1f}% > 70%"
            
            # ===== 5. ПРОВЕРКА РЕЗЕРВА СРЕДСТВ =====
            min_reserve = getattr(config, 'min_reserve_after_trade', 500)
            if available < min_reserve:
                return False, f"Резерв {available:.0f}₽ < {min_reserve}₽"
            
            return True, "Все проверки пройдены"
            
        except Exception as e:
            debug(f"Ошибка проверки защитных механизмов: {e}")
            return True, "Ошибка проверки (пропускаем)"

    def get_protection_status(self) -> Dict:
        """Получение статуса всех защитных механизмов."""
        try:
            from trading_bot.risk.position_manager import position_manager
            from trading_bot.config import config
            
            tbank = _get_tbank()
            available, total, _ = tbank.get_available_funds()
            
            status = {
                'can_trade': True,
                'reasons': [],
                'drawdown': 0,
                'max_drawdown': 0,
                'margin_rate': 0,
                'reserve': available,
                'min_reserve': getattr(config, 'min_reserve_after_trade', 500),
                'timeframes': {},
                'is_otc_mode': config.is_otc_mode
            }
            
            # В OTC режиме упрощённая проверка
            if config.is_otc_mode:
                if available < self.MIN_RESERVE:
                    status['can_trade'] = False
                    status['reasons'].append(f"Резерв {available:.0f}₽ < {self.MIN_RESERVE}₽")
                return status
            
            if hasattr(position_manager, 'drawdown_tracker'):
                equity_status = position_manager.drawdown_tracker.update_equity(total)
                status['drawdown'] = equity_status['drawdown_pct']
                status['max_drawdown'] = equity_status['max_drawdown_pct']
                status['can_trade'] = equity_status['can_open']
                
                if not equity_status['can_open']:
                    status['reasons'].append(f"Просадка {equity_status['drawdown_pct']:.1f}% > 15%")
                
                status['timeframes'] = position_manager.drawdown_tracker.get_timeframe_status()
            
            margin_info = tbank.get_margin_info()
            status['margin_rate'] = margin_info.get('margin_rate', 0)
            
            if status['margin_rate'] > 70:
                status['can_trade'] = False
                status['reasons'].append(f"Маржа {status['margin_rate']:.1f}% > 70%")
            
            if available < status['min_reserve']:
                status['can_trade'] = False
                status['reasons'].append(f"Резерв {available:.0f}₽ < {status['min_reserve']}₽")
            
            return status
            
        except Exception as e:
            debug(f"Ошибка получения статуса защиты: {e}")
            return {'can_trade': True, 'reasons': [], 'error': str(e)}
    
    def print_protection_status(self):
        """Вывод статуса защиты в консоль"""
        status = self.get_protection_status()
        
        info("\n" + "═" * 50)
        info("🛡️ СТАТУС ЗАЩИТЫ ПЕРЕД СКАНИРОВАНИЕМ")
        info("═" * 50)
        
        if status.get('error'):
            info(f"⚠️ Ошибка: {status['error']}")
        else:
            info(f"🌙 OTC режим: {'✅ ВКЛЮЧЁН' if status.get('is_otc_mode') else '❌ ВЫКЛЮЧЕН'}")
            info(f"📊 Просадка: {status['drawdown']:.1f}% / 15%")
            info(f"📊 Макс. просадка: {status['max_drawdown']:.1f}%")
            info(f"📈 Маржа: {status['margin_rate']:.1f}% / 70%")
            info(f"💰 Резерв: {status['reserve']:.0f}₽ / {status['min_reserve']}₽")
            
            if status['timeframes']:
                info("\n📊 Тайм-фреймы:")
                for tf, data in status['timeframes'].items():
                    status_icon = "🔴" if data.get('blocked') else "🟢"
                    info(f"   {status_icon} {tf}мин: просадка {data['drawdown']:.1f}% | сделок: {data['trades']}")
            
            if status['can_trade']:
                success("\n✅ Все проверки пройдены — можно открывать позиции")
            else:
                error(f"\n❌ НЕЛЬЗЯ ОТКРЫВАТЬ ПОЗИЦИИ:")
                for reason in status['reasons']:
                    error(f"   - {reason}")
        
        info("═" * 50 + "\n")

    def _calculate_tf_allocation(self, multi_tf_result: Dict, total_capital: float) -> Dict:
        """Распределение капитала между тайм-фреймами."""
        active_tfs = multi_tf_result.get('active_tfs', 0)
        if active_tfs == 0:
            return {}
        
        active_results = {}
        total_confidence = 0
        
        for tf, result in multi_tf_result.get('timeframes', {}).items():
            if result.get('signal') != 'HOLD' and result.get('confidence', 0) > 30:
                confidence = result['confidence'] / 100
                active_results[tf] = confidence
                total_confidence += confidence
        
        if total_confidence == 0:
            return {}
        
        allocation = {}
        for tf, confidence in active_results.items():
            min_allocation = total_capital * 0.05
            max_allocation = total_capital * 0.4
            
            allocated = (confidence / total_confidence) * total_capital * 0.7
            allocated = max(min_allocation, min(max_allocation, allocated))
            allocation[tf] = round(allocated, 2)
        
        return allocation