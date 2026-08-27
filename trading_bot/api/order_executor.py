# trading_bot/api/order_executor.py
"""Сервис для отправки заявок"""

from typing import Optional, Tuple, Dict, Any
from decimal import Decimal
import time
import uuid

from trading_bot.api.api_gateway import APIGateway
from trading_bot.api.rate_limiter import RateLimiter
from trading_bot.api.price_rounder import PriceRounder
from trading_bot.api.validation_service import ValidationService
from trading_bot.api.order_emulator import OrderEmulator
from trading_bot.api.data_fetcher import DataFetcher
from trading_bot.logger import info, success, error, warning, debug


class OrderExecutor:
    """
    Отправка заявок (рыночные, лимитные, стоп-приказы)
    """

    def __init__(
            self,
            gateway: APIGateway,
            rate_limiter: RateLimiter,
            price_rounder: PriceRounder,
            validation_service: ValidationService,
            order_emulator: OrderEmulator,
            data_fetcher: DataFetcher,
    ):
        self.gateway = gateway
        self.rate_limiter = rate_limiter
        self.price_rounder = price_rounder
        self.validation_service = validation_service
        self.order_emulator = order_emulator
        self.data_fetcher = data_fetcher

        # Кэш для проверки подтверждения
        self._confirmation_cache = {}
        self._confirmation_cache_time = {}
        self._confirmation_cache_ttl = 3600  # 1 час

    # ==================== ПУБЛИЧНЫЕ МЕТОДЫ ====================

    def buy(self, figi: str, quantity: int, use_market: bool = None, is_close: bool = False) -> bool:
        """Покупка с параметром is_close"""
        from trading_bot.config import config

        if config.is_otc_mode:
            debug(f"🌙 OTC режим: пропускаем проверку статуса для покупки {figi}")
            price = self.data_fetcher.get_current_price(figi)
            if not price:
                error(f"❌ Не удалось получить цену для покупки {figi}")
                return False
            return self._place_order_direct(figi, quantity, "BUY", price, use_market, is_close)

        price = self.data_fetcher.get_current_price(figi)
        if not price:
            error(f"❌ Не удалось получить цену для покупки {figi}")
            return False

        total = quantity * price
        ticker = self._get_ticker(figi)

        # Проверка средств
        available, total_cap, _ = self.data_fetcher.get_available_funds()
        if total > available:
            warning(f"⚠️ Недостаточно средств: нужно {total:.2f}₽, доступно {available:.2f}₽")
            return False

        if use_market is None:
            use_market = self._should_use_market(figi)

        if use_market:
            info(f"🟢 РЫНОЧНАЯ ПОКУПКА: {quantity} шт {ticker or figi} (сумма: {total:.0f}₽)")
            result = self._place_market_order(figi, quantity, "BUY", is_short=False, is_close=is_close)
            if not result:
                warning(f"🔄 Рыночная не удалась, пробуем лимитную...")
                limit_price = self.price_rounder.round_price(figi, price * 1.01)
                result = self.place_limit_order(figi, quantity, "BUY", limit_price)
            return result
        else:
            limit_price = self.price_rounder.round_price(figi, price * 1.01)
            info(f"📋 ЛИМИТНАЯ ПОКУПКА: {quantity} шт {ticker or figi} по {limit_price:.2f}₽ (+1%)")
            return self.place_limit_order(figi, quantity, "BUY", limit_price)

    def sell(self, figi: str, quantity: int, use_market: bool = None, is_close: bool = False) -> bool:
        """Продажа с параметром is_close"""
        from trading_bot.config import config

        if config.is_otc_mode:
            debug(f"🌙 OTC режим: пропускаем проверку статуса для продажи {figi}")
            price = self.data_fetcher.get_current_price(figi)
            if not price:
                error(f"❌ Не удалось получить цену для продажи {figi}")
                return False
            return self._place_order_direct(figi, quantity, "SELL", price, use_market, is_close)

        price = self.data_fetcher.get_current_price(figi)
        if not price:
            error(f"❌ Не удалось получить цену для продажи {figi}")
            return False

        ticker = self._get_ticker(figi)

        if use_market is None:
            use_market = self._should_use_market(figi)

        if use_market:
            info(f"🔴 РЫНОЧНАЯ ПРОДАЖА: {quantity} шт {ticker or figi}")
            result = self._place_market_order(figi, quantity, "SELL", is_short=False, is_close=is_close)
            if not result:
                warning(f"🔄 Рыночная не удалась, пробуем лимитную...")
                limit_price = self.price_rounder.round_price(figi, price * 0.99)
                result = self.place_limit_order(figi, quantity, "SELL", limit_price)
            return result
        else:
            limit_price = self.price_rounder.round_price(figi, price * 0.99)
            info(f"📋 ЛИМИТНАЯ ПРОДАЖА: {quantity} шт {ticker or figi} по {limit_price:.2f}₽ (-1%)")
            return self.place_limit_order(figi, quantity, "SELL", limit_price)

    def sell_short(self, figi: str, quantity: int) -> bool:
        """Открытие SHORT позиции"""
        price = self.data_fetcher.get_current_price(figi)
        if not price:
            error(f"❌ Не удалось получить цену для SHORT {figi}")
            return False

        ticker = self._get_ticker(figi)
        info(f"🔴 SHORT: {quantity} шт {ticker or figi} по ~{price:.2f}₽")

        result = self._place_market_order(figi, quantity, "SELL", is_short=True)

        if not result:
            warning(f"🔄 Рыночная SHORT не удалась, пробуем лимитную...")
            limit_price = self.price_rounder.round_price(figi, price * 0.99)
            result = self.place_limit_order(figi, quantity, "SELL", limit_price)

        return result

    def place_limit_order(self, figi: str, quantity: int, direction: str, target_price: float) -> bool:
        """Лимитная заявка"""
        self.rate_limiter.wait("order")

        ticker = self._get_ticker(figi) or figi[:8]

        # ✅ ПРЕОБРАЗУЕМ ШТУКИ → ЛОТЫ ДЛЯ API
        lot = self._get_lot(figi)
        if lot > 1:
            if quantity % lot != 0:
                warning(f"⚠️ Количество {quantity} шт не кратно лоту {lot} для {ticker}")
                quantity = (quantity // lot) * lot
                if quantity == 0:
                    quantity = lot
                info(f"   ➜ Скорректировано до {quantity} шт")
            lots = quantity // lot
            if lots == 0:
                lots = 1
        else:
            lots = quantity

        # Проверка подтверждения
        if self.is_confirmation_required(figi):
            warning(f"⚠️ {ticker} требует подтверждения сделок (30240)")
            return self.order_emulator.emulate(figi, quantity, direction, target_price, ticker)

        # Проверка остановки бота
        if self._is_shutting_down():
            debug(f"🛑 Пропускаем лимитную заявку {direction} {ticker} - бот останавливается")
            return False

        # Проверка доступности инструмента
        can_trade, reason = self.data_fetcher.is_instrument_tradable(figi)
        if not can_trade:
            warning(f"⏸️ {ticker}: {reason}, пропускаем лимитную заявку")
            return False

        # Округляем цену
        target_price = self.price_rounder.round_price_safe(figi, target_price)
        if target_price <= 0:
            error(f"❌ Некорректная цена для {ticker}: {target_price}")
            return False

        # Определяем, нужна ли маржа
        needs_margin = self._needs_margin(figi, direction)

        info(f"📋 ЛИМИТНАЯ: {direction} {quantity} шт {ticker} по {target_price:.2f}₽ (маржа={needs_margin})")

        try:
            result = self.gateway.post_order(
            figi=figi,
            quantity=lots,
            direction=direction,
            price=target_price,
            order_type="LIMIT",
            confirm_margin=needs_margin
        )

            if result:
                info(f"✅ Лимитная заявка {direction} для {ticker} размещена")
                self.rate_limiter.reset_errors("order")
                return True
            return False

        except Exception as e:
            return self._handle_order_error(e, figi, ticker, direction, quantity, target_price)

    def place_stop_loss_order(self, figi: str, quantity: int, stop_price: float, side: str) -> bool:
        """Установка стоп-лосса"""
        ticker = self._get_ticker(figi) or figi[:8]
        self.rate_limiter.wait("stop_order")

        # ✅ ПРЕОБРАЗУЕМ ШТУКИ → ЛОТЫ ДЛЯ API
        lot = self._get_lot(figi)
        if lot > 1:
            # Проверяем, что количество кратно лоту
            if quantity % lot != 0:
                warning(f"⚠️ Количество {quantity} шт не кратно лоту {lot} для {ticker}")
                quantity = (quantity // lot) * lot
                if quantity == 0:
                    quantity = lot
                info(f"   ➜ Скорректировано до {quantity} шт")
            
            # Преобразуем штуки в лоты для API
            lots = quantity // lot
            if lots == 0:
                lots = 1
        else:
            lots = quantity

        # Проверка подтверждения
        if self.is_confirmation_required(figi):
            info(f"📋 {ticker} требует подтверждения (30240) → стоп-лосс эмулирован")
            return True

        # Проверка остановки бота
        if self._is_shutting_down():
            debug(f"🛑 Пропускаем стоп-лосс для {ticker} - бот останавливается")
            return False

        try:
            # Определяем направление
            direction = "SELL" if side == "LONG" else "BUY"

            # Округляем цену
            stop_price = self.price_rounder.round_price_safe(figi, stop_price)
            if stop_price <= 0:
                warning(f"⚠️ {ticker}: цена стоп-лосса {stop_price} <= 0")
                return False

            # Корректировка цены (не должна быть слишком близко к текущей)
            stop_price = self._adjust_stop_price(figi, stop_price, side)

            info(f"📊 СТОП-ЛОСС: {side} {lots} лотов ({quantity} шт) {ticker} по {stop_price:.2f}₽")

            result = self.gateway.post_stop_order(
                figi=figi,
                quantity=lots,  # ✅ ПЕРЕДАЁМ ЛОТЫ!
                stop_price=stop_price,
                direction=direction,
                confirm_margin=True
            )

            if result:
                success(f"✅ Стоп-лосс {side} для {ticker} установлен на {stop_price:.2f}₽")
                return True

            return False

        except Exception as e:
            error_msg = str(e)

            if "30099" in error_msg:
                warning(f"⚠️ {ticker}: цена стоп-лосса вне лимитов (30099)")
                current_price = self.data_fetcher.get_current_price(figi)
                if current_price:
                    if side == "LONG":
                        new_stop = current_price * 0.95
                    else:
                        new_stop = current_price * 1.05
                    new_stop = self.price_rounder.round_price(figi, new_stop)
                    if new_stop != stop_price:
                        info(f"   ➜ Пробуем с новой ценой: {new_stop:.2f}₽")
                        return self.place_stop_loss_order(figi, quantity, new_stop, side)
                return False

            elif "30240" in error_msg or "30042" in error_msg:
                debug(f"📋 {ticker}: стоп-лосс эмулирован ({error_msg[:20]})")
                return True
            else:
                warning(f"⚠️ Ошибка установки стоп-лосса для {ticker}: {error_msg[:80]}")
                return True

    def place_take_profit_order(self, figi: str, quantity: int, take_profit_price: float, side: str) -> bool:
        """Установка тейк-профита"""
        ticker = self._get_ticker(figi) or figi[:8]
        self.rate_limiter.wait("order")

        # ✅ ПРЕОБРАЗУЕМ ШТУКИ → ЛОТЫ ДЛЯ API
        lot = self._get_lot(figi)
        if lot > 1:
            if quantity % lot != 0:
                warning(f"⚠️ Количество {quantity} шт не кратно лоту {lot} для {ticker}")
                quantity = (quantity // lot) * lot
                if quantity == 0:
                    quantity = lot
                info(f"   ➜ Скорректировано до {quantity} шт")
            lots = quantity // lot
            if lots == 0:
                lots = 1
        else:
            lots = quantity

        if self.is_confirmation_required(figi):
            info(f"📋 {ticker} требует подтверждения (30240) → тейк-профит эмулирован")
            return True

        if self._is_shutting_down():
            debug(f"🛑 Пропускаем тейк-профит для {ticker} - бот останавливается")
            return False

        try:
            direction = "SELL" if side == "LONG" else "BUY"

            take_profit_price = self.price_rounder.round_price_safe(figi, take_profit_price)
            if take_profit_price <= 0:
                warning(f"⚠️ {ticker}: цена тейк-профита {take_profit_price} <= 0")
                return True

            take_profit_price = self._adjust_take_profit_price(figi, take_profit_price, side)

            info(f"📊 ТЕЙК-ПРОФИТ: {side} {lots} лотов ({quantity} шт) {ticker} по {take_profit_price:.2f}₽")

            result = self.gateway.post_order(
                figi=figi,
                quantity=lots,  # ✅ ПЕРЕДАЁМ ЛОТЫ!
                direction=direction,
                price=take_profit_price,
                order_type="LIMIT",
                confirm_margin=False
            )

            if result:
                success(f"✅ Тейк-профит {side} для {ticker} установлен на {take_profit_price:.2f}₽")
                return True

            return False

        except Exception as e:
            error_msg = str(e)

            if "30099" in error_msg:
                warning(f"⚠️ {ticker}: цена тейк-профита вне лимитов (30099)")
                current_price = self.data_fetcher.get_current_price(figi)
                if current_price:
                    if side == "LONG":
                        new_tp = current_price * 1.05
                    else:
                        new_tp = current_price * 0.95
                    new_tp = self.price_rounder.round_price(figi, new_tp)
                    if new_tp != take_profit_price:
                        info(f"   ➜ Пробуем с новой ценой: {new_tp:.2f}₽")
                        return self.place_take_profit_order(figi, quantity, new_tp, side)
                return False

            elif "30240" in error_msg or "30042" in error_msg:
                debug(f"📋 {ticker}: тейк-профит эмулирован ({error_msg[:20]})")
                return True
            else:
                warning(f"⚠️ Ошибка установки тейк-профита для {ticker}: {error_msg[:80]}")
                return True

    def place_pending_order(self, figi: str, quantity: int, direction: str, target_price: float,
                            expiry_hours: int = 24) -> bool:
        """Отложенная заявка (реализована как лимитная)"""
        return self.place_limit_order(figi, quantity, direction, target_price)

    # ==================== ПРОВЕРКИ ====================

    def is_confirmation_required(self, figi: str) -> bool:
        """Проверка, требует ли инструмент подтверждения сделок"""
        # Проверяем кэш
        if figi in self._confirmation_cache:
            cache_time = self._confirmation_cache_time.get(figi, 0)
            if time.time() - cache_time < self._confirmation_cache_ttl:
                return self._confirmation_cache[figi]

        try:
            status = self.data_fetcher.get_trading_status(figi)
            if status:
                # DEALER_NORMAL_TRADING (14) - не требует подтверждения
                if status.get('trading_status') == 14:
                    result = False
                # NORMAL_TRADING (5) - может требовать
                elif status.get('trading_status') == 5:
                    result = not status.get('market_order_available', False)
                else:
                    result = False
            else:
                result = False

            # Сохраняем в кэш
            self._confirmation_cache[figi] = result
            self._confirmation_cache_time[figi] = time.time()
            return result

        except Exception:
            return False

    def get_recommended_order_type(self, figi: str, score: int = 0) -> Tuple[str, str]:
        """Рекомендация типа заявки"""
        try:
            status = self.data_fetcher.get_trading_status(figi)

            if not status:
                return "LIMIT", "Неизвестный статус, используем лимитную"

            market_available = status.get('market_order_available', False)
            limit_available = status.get('limit_order_available', False)

            if not market_available and limit_available:
                return "LIMIT", "Рыночные заявки недоступны"

            if not limit_available and market_available:
                return "MARKET", "Лимитные заявки недоступны"

            if abs(score) >= 7:
                return "MARKET", f"Высокий score ({score}), срочное исполнение"
            else:
                return "LIMIT", f"Нормальный score ({score}), лимитная заявка"

        except Exception as e:
            return "LIMIT", f"Ошибка: {str(e)[:30]}"

    # ==================== ВНУТРЕННИЕ МЕТОДЫ ====================

    def _should_use_market(self, figi: str) -> bool:
        """Определение, использовать ли рыночную заявку"""
        market_available = self._is_market_order_available(figi)
        urgent = hasattr(self, '_current_score') and getattr(self, '_current_score', 0) >= 7
        is_otc = self._is_otc_mode(figi)

        return market_available and (urgent or not is_otc)

    def _is_market_order_available(self, figi: str) -> bool:
        """Проверка доступности рыночных заявок"""
        try:
            status = self.data_fetcher.get_trading_status(figi)
            return status.get('market_order_available', False)
        except Exception:
            return True

    def _is_otc_mode(self, figi: str = None) -> bool:
        """Проверка OTC режима"""
        from trading_bot.config import config
        if config.is_otc_mode:
            return True

        if figi:
            status = self.data_fetcher.get_trading_status(figi)
            if status and status.get('trading_status') == 14:  # DEALER_NORMAL_TRADING
                return True

        return False

    def _place_market_order(self, figi: str, quantity: int, direction: str, 
                            is_short: bool = False, is_close: bool = False) -> bool:
        """Рыночная заявка с параметром is_close"""
        self.rate_limiter.wait("order")

        ticker = self._get_ticker(figi) or figi[:8]

        # ✅ ПРОВЕРКА КРАТНОСТИ ЛОТУ
        lot = self._get_lot(figi)
        if lot > 1 and quantity % lot != 0:
            warning(f"⚠️ Количество {quantity} не кратно лоту {lot} для {ticker}")
            original_qty = quantity
            quantity = (quantity // lot) * lot
            if quantity == 0:
                quantity = lot
            info(f"   ➜ Скорректировано: {original_qty} → {quantity} шт")
        
        # ✅ ПРЕОБРАЗУЕМ ШТУКИ → ЛОТЫ ДЛЯ API
        lots = quantity // lot if lot > 0 else quantity
        if lots == 0:
            lots = 1

        # Проверка подтверждения
        if self.is_confirmation_required(figi):
            warning(f"⚠️ {ticker} требует подтверждения сделок (30240)")
            current_price = self.data_fetcher.get_current_price(figi)
            if current_price:
                return self.order_emulator.emulate(
                    figi, quantity, direction, current_price, ticker, is_close
                )
            return False

        # Проверка остановки бота
        if self._is_shutting_down():
            debug(f"🛑 Пропускаем заявку {direction} {ticker} - бот останавливается")
            return False

        # Проверка маржи для SHORT
        if direction == "SELL" and is_short:
            margin_allowed, reason = self.data_fetcher.check_margin_trading_allowed()
            if not margin_allowed:
                error(f"🔻 SHORT невозможен для {ticker}: {reason}")
                return False

            margin_info = self.data_fetcher.get_margin_info()
            if margin_info.get('margin_rate', 0) > 70:
                error(f"🔻 Высокая маржа ({margin_info.get('margin_rate', 0):.1f}%), SHORT невозможен")
                return False

        # Проверка доступности инструмента
        can_trade, reason = self.data_fetcher.is_instrument_tradable(figi)
        if not can_trade:
            warning(f"⏸️ {ticker}: {reason}, пропускаем")
            return False

        # Определяем нужна ли маржа
        needs_margin = (direction == "SELL" and is_short)

        debug(f"📋 Рыночная заявка {direction} {lots} лотов ({quantity} шт) {ticker}, is_short={is_short}, needs_margin={needs_margin}")

        try:
            result = self.gateway.post_order(
                figi=figi,
                quantity=lots,  # ✅ ПЕРЕДАЁМ ЛОТЫ!
                direction=direction,
                order_type="MARKET",
                confirm_margin=needs_margin
            )

            if result:
                debug(f"📋 Рыночная заявка {direction} {lots} лотов ({quantity} шт) {ticker} размещена")
                self.rate_limiter.reset_errors("order")
                return True
            return False

        except Exception as e:
            return self._handle_order_error(
                e, figi, ticker, direction, quantity, None, is_close
            )

    def _get_lot(self, figi: str) -> int:
        """Получение лота для инструмента"""
        try:
            instrument = self.gateway.get_instrument_by_figi(figi)
            if instrument:
                return instrument.get('lot', 1)
        except Exception:
            pass
        return 1

    def _place_order_direct(self, figi: str, quantity: int, direction: str, price: float,
                            use_market: bool = None) -> bool:
        """Прямое размещение заявки (для OTC)"""
        ticker = self._get_ticker(figi) or figi[:8]

        if use_market is None:
            use_market = False
            info(f"📋 OTC режим: ЛИМИТНАЯ заявка для {ticker}")

        if use_market:
            info(f"🟢 OTC РЫНОЧНАЯ {direction}: {quantity} шт {ticker}")
            return self._place_market_order(figi, quantity, direction, is_short=(direction == "SELL"))
        else:
            limit_price = self.price_rounder.round_price(figi, price * (1.01 if direction == "BUY" else 0.99))
            info(f"📋 OTC ЛИМИТНАЯ {direction}: {quantity} шт {ticker} по {limit_price:.2f}₽")
            return self.place_limit_order(figi, quantity, direction, limit_price)

    def _needs_margin(self, figi: str, direction: str) -> bool:
        """Определение, нужна ли маржа для заявки"""
        if direction == "BUY":
            return False
        else:  # SELL
            # Проверяем, есть ли LONG позиция для закрытия
            positions = self.data_fetcher.get_positions()
            for pos in positions:
                if pos.get('figi') == figi and pos.get('quantity', 0) > 0:
                    return False  # Закрываем LONG - маржа не нужна
            return True  # Открываем SHORT - маржа нужна

    def _adjust_stop_price(self, figi: str, stop_price: float, side: str) -> float:
        """Корректировка цены стоп-лосса"""
        current_price = self.data_fetcher.get_current_price(figi)
        if not current_price:
            return stop_price

        if side == "LONG" and stop_price >= current_price:
            warning(f"⚠️ Стоп-лосс {stop_price:.2f}₽ >= текущая цена {current_price:.2f}₽")
            new_stop = current_price * 0.98
            return self.price_rounder.round_price(figi, new_stop)

        if side == "SHORT" and stop_price <= current_price:
            warning(f"⚠️ Стоп-лосс {stop_price:.2f}₽ <= текущая цена {current_price:.2f}₽")
            new_stop = current_price * 1.02
            return self.price_rounder.round_price(figi, new_stop)

        return stop_price

    def _adjust_take_profit_price(self, figi: str, tp_price: float, side: str) -> float:
        """Корректировка цены тейк-профита"""
        current_price = self.data_fetcher.get_current_price(figi)
        if not current_price:
            return tp_price

        if side == "LONG" and tp_price <= current_price:
            warning(f"⚠️ Тейк-профит {tp_price:.2f}₽ <= текущая цена {current_price:.2f}₽")
            new_tp = current_price * 1.02
            return self.price_rounder.round_price(figi, new_tp)

        if side == "SHORT" and tp_price >= current_price:
            warning(f"⚠️ Тейк-профит {tp_price:.2f}₽ >= текущая цена {current_price:.2f}₽")
            new_tp = current_price * 0.98
            return self.price_rounder.round_price(figi, new_tp)

        return tp_price

    def _handle_order_error(self, e: Exception, figi: str, ticker: str, direction: str,
                            quantity: int, price: Optional[float], is_close: bool = False) -> bool:
        """Обработка ошибок при отправке заявок"""
        error_msg = str(e)

        if "30240" in error_msg:
            info(f"⚠️ {ticker} требует подтверждения сделок (30240)")
            current_price = self.data_fetcher.get_current_price(figi)
            if current_price:
                # ✅ ПЕРЕДАЁМ is_close
                return self.order_emulator.emulate(
                    figi, quantity, direction, current_price, ticker, is_close
                )
            return False

        elif "80006" in error_msg or "RESOURCE_EXHAUSTED" in error_msg:
            error(f"❌ Превышен лимит запросов для {ticker} (80006)")
            self.rate_limiter.record_error("order")
            time.sleep(3)
            return False

        elif "30042" in error_msg:
            error(f"❌ {ticker}: Недостаточно активов для маржинальной торговли (30042)")
            self.rate_limiter.record_error("order")
            return False

        elif "30079" in error_msg:
            info(f"⏸️ {ticker}: Рынок закрыт")
            return False

        elif "30049" in error_msg:
            info(f"⏸️ {ticker}: Торги приостановлены")
            return False

        elif "30014" in error_msg:
            warning(f"⚠️ {ticker}: Инструмент не найден")
            return False

        else:
            error(f"❌ Ошибка {ticker}: {error_msg[:100]}")
            self.rate_limiter.record_error("order")
            return False

    def _get_ticker(self, figi: str) -> Optional[str]:
        """Получение тикера по FIGI"""
        return self.data_fetcher.get_ticker_by_figi(figi)

    def _is_shutting_down(self) -> bool:
        """Проверка, останавливается ли бот"""
        try:
            from trading_bot import trading_bot
            return hasattr(trading_bot, '_shutting_down') and trading_bot._shutting_down
        except Exception:
            return False