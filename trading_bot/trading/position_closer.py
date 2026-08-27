"""Закрытие позиций"""

import time
from typing import List, Dict, Any, Optional

from ..logger import info, success, warning, error, debug, get_logger
from ..models import OrderSide


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


def _get_telegram():
    from trading_bot.telegram.telegram_notifier import get_telegram_notifier
    return get_telegram_notifier()


def _get_position_manager():
    try:
        from trading_bot.risk.position_manager import position_manager
        return position_manager
    except ImportError:
        return None


class PositionCloser:
    """Закрытие позиций (обычное и аварийное)"""

    def __init__(self, bot):
        self.bot = bot
        self._last_close_attempt = 0
        self._close_cooldown = 60  # 60 секунд между попытками

    # ==================== ОСНОВНЫЕ МЕТОДЫ ====================

    def sync_existing_positions(self):
        """Синхронизация существующих позиций с менеджером"""
        try:
            positions = _get_tbank().get_positions()
            if not positions:
                return

            from trading_bot.risk.position_manager import position_manager

            for pos in positions:
                figi = pos['figi']
                current_price = _get_tbank().get_current_price(figi)
                if not current_price:
                    continue

                avg_price = pos['avg_price']
                quantity = abs(pos['quantity'])

                if quantity == 0:
                    continue

                # ✅ ПОЛУЧАЕМ ТИКЕР
                ticker = self._get_ticker_by_figi(figi) or figi[:8]

                # Проверяем, есть ли уже позиция в менеджере
                if position_manager.get_position(figi):
                    continue

                # Определяем сторону
                if pos['quantity'] < 0:
                    position = position_manager.add_position(
                        figi, quantity, avg_price, OrderSide.SHORT, ticker=ticker
                    )
                    position.lowest_price = current_price
                    info(f"📌 Синхронизирована SHORT позиция: {ticker} {quantity}шт по {avg_price:.2f}₽")
                else:
                    position = position_manager.add_position(
                        figi, quantity, avg_price, OrderSide.LONG, ticker=ticker
                    )
                    position.highest_price = current_price
                    info(f"📌 Синхронизирована LONG позиция: {ticker} {quantity}шт по {avg_price:.2f}₽")

        except Exception as e:
            debug(f"Ошибка синхронизации позиций: {e}")

    def _get_ticker_by_figi(self, figi: str) -> str:
        """Получение тикера по FIGI"""
        try:
            all_shares = _get_tbank().get_all_shares(limit=500)
            for stock in all_shares:
                if stock.get('figi') == figi:
                    return stock.get('ticker', figi[:8])
        except Exception:
            pass
        return figi[:8]

    def close_position(self, figi: str, quantity: Optional[int] = None) -> bool:
        """Закрытие конкретной позиции"""
        try:
            ticker = self.bot._get_ticker_by_figi(figi) or figi[:8]
            
            positions = _get_tbank().get_positions()
            pos = None
            for p in positions:
                if p.get('figi') == figi:
                    pos = p
                    break
            
            if not pos:
                warning(f"⚠️ Позиция {ticker} не найдена")
                return False
            
            qty = pos.get('quantity', 0)
            avg_price = pos.get('avg_price', 0)
            
            if qty == 0:
                warning(f"⚠️ Нулевая позиция {ticker}")
                return True
            
            close_qty = abs(qty) if quantity is None else quantity
            if close_qty <= 0:
                warning(f"⚠️ Количество для закрытия <= 0: {close_qty}")
                return True
            
            # ✅ ПРОВЕРКА КРАТНОСТИ ЛОТУ
            lot = self._get_lot(figi)
            if lot > 1 and close_qty % lot != 0:
                warning(f"⚠️ Количество {close_qty} не кратно лоту {lot}")
                original_qty = close_qty
                close_qty = (close_qty // lot) * lot
                if close_qty == 0:
                    close_qty = lot
                info(f"   ➜ Скорректировано: {original_qty} → {close_qty} шт")
            
            # ========== ✅ ПРОВЕРКА СТАТУСА ТОРГОВ ==========
            from trading_bot.api.tbank_client import tbank
            tbank = _get_tbank()
            
            status = tbank.get_trading_status(figi)
            if not status:
                warning(f"⏸️ {ticker}: не удалось получить статус торгов")
                return False
            
            # ========== ✅ ПРОВЕРКА ДИЛЕРСКОГО РЕЖИМА (статус 14) ==========
            trading_status = status.get('trading_status', 0)
            is_dealer_mode = (trading_status == 14)  # DEALER_NORMAL_TRADING
            
            # Проверяем доступность
            if not status.get('api_trade_available', False):
                warning(f"⏸️ {ticker}: API торговля недоступна")
                return False
            
            # Проверяем, можно ли торговать
            can_trade, reason = tbank.is_instrument_tradable(figi)
            if not can_trade:
                warning(f"⏸️ {ticker}: {reason}, пропускаем")
                return False
            
            # Определяем направление
            if qty < 0:
                # SHORT позиция - нужно купить для закрытия
                info(f"🔴 Закрытие SHORT {ticker}: {close_qty} шт по ~{avg_price:.2f}₽")
                
                # Проверяем достаточно ли средств
                available, total, _ = tbank.get_available_funds()
                current_price = self.bot._get_current_price(figi) or avg_price
                needed = close_qty * current_price * 1.05
                if available < needed:
                    warning(f"⚠️ Недостаточно средств для закрытия SHORT {ticker}")
                    warning(f"   Нужно: {needed:.0f}₽, Доступно: {available:.0f}₽")
                    # Пробуем закрыть частично
                    max_qty = int(available * 0.9 / current_price)
                    max_qty = (max_qty // self._get_lot(figi)) * self._get_lot(figi)
                    if max_qty > 0 and max_qty < close_qty:
                        warning(f"🔄 Пробуем частично: {max_qty} из {close_qty} шт")
                        # ✅ is_close=True
                        result = tbank.buy(figi, max_qty, is_close=True)
                        if result:
                            success(f"✅ Частично закрыт SHORT {ticker}: {max_qty} шт")
                            self._update_position_quantity(figi, close_qty - max_qty)
                            return True
                    return False
                
                # ✅ В дилерском режиме используем ЛИМИТНУЮ заявку
                if is_dealer_mode:
                    current_price = self.bot._get_current_price(figi)
                    if current_price:
                        limit_price = current_price * 1.005  # +0.5%
                        limit_price = tbank.price_rounder.round_price(figi, limit_price)
                        info(f"📋 Дилерский режим: лимитная заявка на покупку {ticker} по {limit_price:.2f}₽")
                        # ✅ is_close=True
                        result = tbank.place_limit_order(figi, close_qty, "BUY", limit_price)
                    else:
                        result = False
                else:
                    # ✅ is_close=True
                    result = tbank.buy(figi, close_qty, is_close=True)
            else:
                # LONG позиция - нужно продать для закрытия
                info(f"🔴 Закрытие LONG {ticker}: {close_qty} шт по ~{avg_price:.2f}₽")
                
                # ✅ В дилерском режиме используем ЛИМИТНУЮ заявку
                if is_dealer_mode:
                    current_price = self.bot._get_current_price(figi)
                    if current_price:
                        limit_price = current_price * 0.995  # -0.5%
                        limit_price = tbank.price_rounder.round_price(figi, limit_price)
                        info(f"📋 Дилерский режим: лимитная заявка на продажу {ticker} по {limit_price:.2f}₽")
                        # ✅ is_close=True
                        result = tbank.place_limit_order(figi, close_qty, "SELL", limit_price)
                    else:
                        result = False
                else:
                    # ✅ is_close=True
                    result = tbank.sell(figi, close_qty, is_close=True)
            
            if result:
                success(f"✅ Позиция {ticker} закрыта")
                pm = _get_position_manager()
                if pm:
                    pm.remove_position(figi)
                return True
            else:
                error(f"❌ Не удалось закрыть позицию {ticker}")
                return False
                
        except Exception as e:
            error(f"❌ Ошибка закрытия позиции: {e}")
            return False

    def close_all_positions(self) -> int:
        """
        Закрытие всех позиций
        
        Returns:
            int: Количество закрытых позиций
        """
        try:
            info("🔴 Закрытие всех позиций...")
            
            positions = _get_tbank().get_positions()
            if not positions:
                debug("📊 Нет позиций для закрытия")
                return 0
            
            closed = 0
            for pos in positions:
                figi = pos.get('figi')
                if figi:
                    if self.close_position(figi):
                        closed += 1
            
            if closed > 0:
                success(f"✅ Закрыто {closed} позиций")
                
                # Отправляем уведомление в Telegram
                telegram = _get_telegram()
                if telegram:
                    telegram.send_info(f"🔴 Закрыто {closed} позиций")
            
            return closed
            
        except Exception as e:
            error(f"❌ Ошибка закрытия всех позиций: {e}")
            return 0

    def close_all_positions_forced(self, session: str, minutes_left: float) -> int:
        """Принудительное закрытие всех позиций перед закрытием сессии"""
        warning(f"\n{'=' * 60}")
        warning(f"🔒 ДО ОКОНЧАНИЯ {session.upper()} СЕССИИ {minutes_left:.0f} МИНУТ!")
        warning(f"   Закрываем все позиции")
        warning(f"{'=' * 60}")

        positions = _get_tbank().get_positions()
        if not positions:
            info("   📭 Нет открытых позиций")
            return 0

        closed_count = 0
        for pos in positions:
            figi = pos['figi']
            quantity = abs(pos['quantity'])
            ticker = self.bot._get_ticker_by_figi(figi) or figi[:8]

            if pos['quantity'] < 0:  # SHORT
                info(f"   Закрытие SHORT {ticker}: покупка {quantity} шт")
                if _get_tbank().buy(figi, quantity, is_close=True):
                    closed_count += 1
                    success(f"   ✅ SHORT {ticker} закрыт")
                    self._remove_position(figi)
                else:
                    error(f"   ❌ Не удалось закрыть SHORT {ticker}")
            else:  # LONG
                info(f"   Закрытие LONG {ticker}: продажа {quantity} шт")
                if _get_tbank().sell(figi, quantity, is_close=True):
                    closed_count += 1
                    success(f"   ✅ LONG {ticker} закрыт")
                    self._remove_position(figi)
                else:
                    error(f"   ❌ Не удалось закрыть LONG {ticker}")

        info(f"   ✅ Закрыто позиций: {closed_count}")
        return closed_count

    def emergency_close_all(self) -> int:
        """Аварийное закрытие всех позиций"""
        if hasattr(self.bot, '_emergency_closing') and self.bot._emergency_closing:
            warning("🚨 Уже выполняется аварийное закрытие, пропускаем...")
            return 0

        self.bot._emergency_closing = True

        try:
            warning("🚨 АВАРИЙНОЕ ЗАКРЫТИЕ ВСЕХ ПОЗИЦИЙ!")

            available, total, _ = _get_tbank().get_available_funds()
            if available < 500:
                error(f"🚨 КРИТИЧЕСКИ МАЛО СРЕДСТВ: {available:.0f}₽")
                return 0

            closed = 0
            positions = _get_tbank().get_positions()
            margin_info = _get_tbank().get_margin_info()
            margin_rate = margin_info.get('margin_rate', 0)
            is_critical = margin_rate > 85

            for pos in positions:
                figi = pos['figi']
                quantity = abs(pos['quantity'])
                ticker = self.bot._get_ticker_by_figi(figi) or figi[:8]

                if pos['quantity'] < 0:  # SHORT
                    success = self._emergency_close_short(figi, quantity, ticker, is_critical)
                    if success:
                        closed += 1
                else:  # LONG
                    success = self._emergency_close_long(figi, quantity, ticker)
                    if success:
                        closed += 1

            info(f"✅ Аварийно закрыто {closed} позиций")
            
            # Отправляем уведомление в Telegram
            telegram = _get_telegram()
            if telegram:
                telegram.send_warning(f"🚨 Аварийно закрыто {closed} позиций")
            
            return closed

        except Exception as e:
            error(f"❌ Ошибка при аварийном закрытии: {e}")
            return 0
        finally:
            self.bot._emergency_closing = False

    def emergency_close_shorts(self) -> int:
        """Аварийное закрытие только SHORT позиций"""
        warning("🚨 АВАРИЙНОЕ ЗАКРЫТИЕ ВСЕХ SHORT ПОЗИЦИЙ!")

        try:
            closed = 0
            positions = _get_tbank().get_positions()
            shorts = [p for p in positions if p['quantity'] < 0]

            if not shorts:
                info("   Нет SHORT позиций для закрытия")
                return 0

            for pos in shorts:
                figi = pos['figi']
                quantity = abs(pos['quantity'])
                ticker = self.bot._get_ticker_by_figi(figi) or figi[:8]
                current_price = self.bot._get_current_price(figi)

                # Проверяем, можно ли торговать
                from trading_bot.api.tbank_client import tbank
                can_trade, reason = tbank.is_instrument_tradable(figi)
                if not can_trade:
                    warning(f"⏸️ {ticker}: {reason}, пропускаем")
                    continue

                info(f"   Аварийное закрытие SHORT {ticker}: покупка {quantity} шт")

                success = self._emergency_close_short(figi, quantity, ticker, False)
                if success:
                    closed += 1

            return closed

        except Exception as e:
            error(f"❌ Ошибка: {e}")
            return 0

    def close_profitable_positions(self) -> int:
        """
        Закрытие прибыльных позиций
        
        Returns:
            int: Количество закрытых позиций
        """
        try:
            info("💵 Закрытие прибыльных позиций...")
            
            positions = _get_tbank().get_positions()
            if not positions:
                return 0
            
            closed = 0
            for pos in positions:
                figi = pos.get('figi')
                if not figi:
                    continue
                
                current_price = self.bot._get_current_price(figi)
                if not current_price:
                    continue
                
                qty = pos.get('quantity', 0)
                avg_price = pos.get('avg_price', 0)
                
                if qty == 0:
                    continue
                
                if qty < 0:
                    pnl = (avg_price - current_price) * abs(qty)
                else:
                    pnl = (current_price - avg_price) * qty
                
                if pnl > 0:
                    if self.close_position(figi):
                        closed += 1
            
            if closed > 0:
                success(f"✅ Закрыто {closed} прибыльных позиций")
            
            return closed
            
        except Exception as e:
            error(f"❌ Ошибка закрытия прибыльных позиций: {e}")
            return 0

    def close_losing_positions(self) -> int:
        """
        Закрытие убыточных позиций
        
        Returns:
            int: Количество закрытых позиций
        """
        try:
            warning("🔴 Закрытие убыточных позиций...")
            
            positions = _get_tbank().get_positions()
            if not positions:
                return 0
            
            closed = 0
            for pos in positions:
                figi = pos.get('figi')
                if not figi:
                    continue
                
                current_price = self.bot._get_current_price(figi)
                if not current_price:
                    continue
                
                qty = pos.get('quantity', 0)
                avg_price = pos.get('avg_price', 0)
                
                if qty == 0:
                    continue
                
                if qty < 0:
                    pnl = (avg_price - current_price) * abs(qty)
                else:
                    pnl = (current_price - avg_price) * qty
                
                if pnl < -5:  # Закрываем только значительные убытки
                    if self.close_position(figi):
                        closed += 1
            
            if closed > 0:
                success(f"✅ Закрыто {closed} убыточных позиций")
            
            return closed
            
        except Exception as e:
            error(f"❌ Ошибка закрытия убыточных позиций: {e}")
            return 0

    def close_by_pnl_threshold(self, max_loss: float = 100) -> int:
        """
        Закрытие позиций при превышении порога убытка
        
        Args:
            max_loss: Максимальный допустимый убыток (в рублях)
        
        Returns:
            int: Количество закрытых позиций
        """
        try:
            info(f"🔴 Проверка порога убытка: {max_loss}₽")
            
            positions = _get_tbank().get_positions()
            if not positions:
                return 0
            
            closed = 0
            for pos in positions:
                figi = pos.get('figi')
                if not figi:
                    continue
                
                current_price = self.bot._get_current_price(figi)
                if not current_price:
                    continue
                
                qty = pos.get('quantity', 0)
                avg_price = pos.get('avg_price', 0)
                
                if qty == 0:
                    continue
                
                if qty < 0:
                    pnl = (avg_price - current_price) * abs(qty)
                else:
                    pnl = (current_price - avg_price) * qty
                
                if pnl < -max_loss:
                    info(f"⚠️ Убыток {pnl:.2f}₽ превышает порог {max_loss}₽ для {figi[:8]}")
                    if self.close_position(figi):
                        closed += 1
            
            if closed > 0:
                success(f"✅ Закрыто {closed} позиций по порогу убытка")
            
            return closed
            
        except Exception as e:
            error(f"❌ Ошибка закрытия по порогу убытка: {e}")
            return 0

    # ==================== ВСПОМОГАТЕЛЬНЫЕ МЕТОДЫ ====================

    def _get_lot(self, figi: str) -> int:
        """Получение лота для инструмента"""
        try:
            all_shares = _get_tbank().get_all_shares(limit=500)
            for stock in all_shares:
                if stock.get('figi') == figi:
                    return stock.get('lot', 1)
        except Exception:
            pass
        return 1

    def _remove_position(self, figi: str):
        """Удаление позиции из менеджера"""
        try:
            from trading_bot.risk.position_manager import position_manager
            position_manager.remove_position(figi)
        except ImportError:
            pass

    def _update_position_quantity(self, figi: str, new_quantity: int):
        """Обновление количества позиции"""
        try:
            from trading_bot.risk.position_manager import position_manager
            pos = position_manager.get_position(figi)
            if pos:
                pos.quantity = new_quantity
                if pos.quantity <= 0:
                    position_manager.remove_position(figi)
        except ImportError:
            pass

    def _round_price(self, price: float) -> float:
        """Округление цены до шага"""
        return round(price / 0.01) * 0.01

    def _emergency_close_short(self, figi: str, quantity: int, ticker: str, is_critical: bool) -> bool:
        """Аварийное закрытие одной SHORT позиции"""
        tbank = _get_tbank()

        # Получаем лот
        lot = self._get_lot(figi)

        # Получаем текущую цену
        current_price = self.bot._get_current_price(figi)
        if not current_price:
            error(f"❌ Не удалось получить текущую цену для {ticker}")
            return False

        # Проверка достаточности средств
        buy_back_cost = quantity * current_price
        available, total, _ = tbank.get_available_funds()

        # Если не хватает средств - пробуем частично
        if available < buy_back_cost * 1.05:
            warning(f"⚠️ Недостаточно средств для закрытия SHORT {ticker}")
            warning(f"   Нужно: {buy_back_cost:.0f}₽, Доступно: {available:.0f}₽")

            max_affordable_qty = int(available * 0.9 / current_price)
            if max_affordable_qty >= lot:
                partial_qty = (max_affordable_qty // lot) * lot
                if partial_qty < lot:
                    partial_qty = lot

                if partial_qty < quantity:
                    warning(f"🔄 Пробуем частичное закрытие SHORT {ticker}: {partial_qty} из {quantity} шт")
                    # ✅ is_close=True
                    if tbank.buy(figi, partial_qty, is_close=True):
                        success(f"✅ Частично закрыт SHORT {ticker}: {partial_qty} шт")
                        self._update_position_quantity(figi, quantity - partial_qty)
                        return True
                    else:
                        warning(f"⚠️ Не удалось частично закрыть SHORT {ticker}")
                        return False
            else:
                error(f"❌ Невозможно закрыть SHORT {ticker}: даже {lot} лот стоит {current_price * lot:.0f}₽ > {available:.0f}₽")
                return False

        # Критический режим - экстренная заявка
        if is_critical and hasattr(tbank, '_place_market_order_emergency'):
            if tbank._place_market_order_emergency(figi, quantity, "BUY"):
                self._remove_position(figi)
                success(f"✅ Критический SHORT {ticker} закрыт (экстренная заявка)")
                return True

        # ✅ Рыночная заявка с is_close=True
        if tbank.buy(figi, quantity, is_close=True):
            self._remove_position(figi)
            success(f"✅ SHORT {ticker} закрыт (рыночная заявка)")
            return True

        # ✅ Лимитная заявка (+2%) с is_close=True
        if current_price:
            limit_price = current_price * 1.02
            limit_price = tbank.price_rounder.round_price(figi, limit_price)
            if hasattr(tbank, 'place_pending_order'):
                if tbank.place_pending_order(figi, quantity, "BUY", limit_price, is_close=True):
                    self._remove_position(figi)
                    success(f"✅ SHORT {ticker} закрыт (лимитная заявка +2%)")
                    return True

        # ✅ Лимитная заявка (+5%) с is_close=True
        if current_price:
            limit_price = current_price * 1.05
            limit_price = tbank.price_rounder.round_price(figi, limit_price)
            if hasattr(tbank, 'place_pending_order'):
                if tbank.place_pending_order(figi, quantity, "BUY", limit_price, is_close=True):
                    self._remove_position(figi)
                    success(f"✅ SHORT {ticker} закрыт (лимитная заявка +5%)")
                    return True

        error(f"❌ НЕ УДАЛОСЬ ЗАКРЫТЬ SHORT {ticker} ни одним способом")
        return False

    def _emergency_close_long(self, figi: str, quantity: int, ticker: str) -> bool:
        """Аварийное закрытие одной LONG позиции"""
        tbank = _get_tbank()
        
        # ✅ Рыночная заявка с is_close=True
        if tbank.sell(figi, quantity, is_close=True):
            self._remove_position(figi)
            return True

        # ✅ Лимитная заявка (-2%) с is_close=True
        current_price = self.bot._get_current_price(figi)
        if current_price:
            limit_price = current_price * 0.98
            limit_price = tbank.price_rounder.round_price(figi, limit_price)
            if hasattr(tbank, 'place_pending_order'):
                if tbank.place_pending_order(figi, quantity, "SELL", limit_price, is_close=True):
                    self._remove_position(figi)
                    return True

        # ✅ Лимитная заявка (-5%) с is_close=True
        if current_price:
            limit_price = current_price * 0.95
            limit_price = tbank.price_rounder.round_price(figi, limit_price)
            if hasattr(tbank, 'place_pending_order'):
                if tbank.place_pending_order(figi, quantity, "SELL", limit_price, is_close=True):
                    self._remove_position(figi)
                    return True

        return False