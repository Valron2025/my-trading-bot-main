# trading_bot/api/order_emulator.py
"""Эмуляция заявок для инструментов, требующих подтверждения (30240)"""

from typing import Optional
from datetime import datetime

from trading_bot.logger import info, success, error, warning, debug


class OrderEmulator:
    """
    Эмуляция заявок для инструментов с ошибкой 30240
    (требуют подтверждения сделок)
    """

    def __init__(self):
        self._emulated_orders = {}

    def emulate(
            self,
            figi: str,
            quantity: int,
            direction: str,
            price: float,
            ticker: Optional[str] = None,
            is_close: bool = False  # ✅ НОВЫЙ ПАРАМЕТР
    ) -> bool:
        """
        Эмуляция заявки

        Args:
            figi: FIGI инструмента
            quantity: Количество
            direction: "BUY" или "SELL"
            price: Цена
            ticker: Тикер (опционально)
            is_close: True если это закрытие позиции (НЕ создавать новую)
        """
        if ticker is None:
            ticker = figi[:8]

        info(f"📋 ЭМУЛЯЦИЯ: {direction} {quantity} шт {ticker} по {price:.2f}₽")

        # ✅ ЕСЛИ ЭТО ЗАКРЫТИЕ — НЕ СОЗДАЁМ НОВУЮ ПОЗИЦИЮ!
        if is_close:
            info(f"   ➜ ЗАКРЫТИЕ позиции {ticker} (требует подтверждения)")
            
            # Удаляем позицию из менеджера
            try:
                from trading_bot.risk.position_manager import position_manager
                
                # Проверяем, есть ли позиция
                pos = position_manager.get_position(figi)
                if pos:
                    info(f"   ✅ Позиция {ticker} ({pos.side.value}) удалена из менеджера")
                    position_manager.remove_position(figi)
                    return True
                else:
                    warning(f"⚠️ Позиция {ticker} не найдена в менеджере")
                    # Всё равно считаем, что закрытие выполнено
                    return True
                    
            except Exception as e:
                error(f"❌ Ошибка удаления позиции: {e}")
                return False

        # ========== ОТКРЫТИЕ НОВОЙ ПОЗИЦИИ (оригинальная логика) ==========
        info(f"   ➜ Инструмент требует подтверждения сделок (30240)")
        info(f"   ➜ Позиция будет обновлена в менеджере")

        try:
            # Сохраняем эмулированную заявку
            order_id = f"emulated_{figi}_{datetime.now().timestamp()}"
            self._emulated_orders[order_id] = {
                'figi': figi,
                'ticker': ticker,
                'quantity': quantity,
                'direction': direction,
                'price': price,
                'created_at': datetime.now(),
                'status': 'emulated',
            }

            # ✅ Регистрируем позицию ТОЛЬКО если это НЕ закрытие
            if not is_close:
                self._register_position(figi, ticker, quantity, price, direction)

            # Отправляем уведомление (только если не закрытие)
            if not is_close:
                self._send_notification(figi, ticker, quantity, price, direction)

            success(f"✅ Эмуляция {direction} {ticker} выполнена")
            return True

        except Exception as e:
            error(f"❌ Ошибка эмуляции: {e}")
            return False

    def _register_position(self, figi: str, ticker: str, quantity: int, price: float, direction: str):
        """Регистрация позиции в менеджере"""
        try:
            from trading_bot.risk.position_manager import position_manager
            from trading_bot.models import OrderSide
            from trading_bot.config import config

            side = OrderSide.LONG if direction == "BUY" else OrderSide.SHORT

            # Проверяем, не существует ли уже позиция
            existing = position_manager.get_position(figi)
            if existing:
                warning(f"⚠️ Позиция {ticker} уже существует ({existing.side.value})")
                return

            # Проверяем, доступен ли инструмент для стоп-приказов
            try:
                from trading_bot.api.tbank_client import tbank
                can_trade, _ = tbank.is_instrument_tradable(figi)
                auto_set_stop = can_trade
            except Exception:
                auto_set_stop = False

            position_manager.add_position(
                figi=figi,
                ticker=ticker,
                quantity=quantity,
                price=price,
                side=side,
                take_profit_pct=config.take_profit_pct,
                stop_loss_pct=config.stop_loss_pct,
                trailing_stop_pct=config.trailing_stop_pct,
                auto_set_stop=auto_set_stop
            )
        except Exception as e:
            warning(f"⚠️ Не удалось зарегистрировать позицию: {e}")

    def _send_notification(self, figi: str, ticker: str, quantity: int, price: float, direction: str):
        """Отправка уведомления в Telegram"""
        try:
            from trading_bot.telegram.telegram_notifier import get_telegram_notifier

            telegram = get_telegram_notifier()
            if telegram and telegram.enabled:
                telegram.send_info(
                    f"📋 ЭМУЛЯЦИЯ: {direction} {quantity} {ticker}\n"
                    f"Цена: {price:.2f}₽\n"
                    f"Инструмент требует подтверждения сделок"
                )
        except Exception:
            pass

    def get_emulated_orders(self) -> dict:
        """Получение всех эмулированных заявок"""
        return self._emulated_orders.copy()

    def clear_emulated_orders(self):
        """Очистка эмулированных заявок"""
        self._emulated_orders.clear()