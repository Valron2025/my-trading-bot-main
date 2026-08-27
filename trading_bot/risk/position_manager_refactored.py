# trading_bot/risk/position_manager_refactored.py
"""Оптимизированный PositionManager с разделением ответственности"""

from typing import Optional, List, Dict, Any, Tuple
from datetime import datetime
import time

from trading_bot.models import Position, OrderSide
from trading_bot.logger import info, success, error, warning, debug
from trading_bot.config import config


class PositionRegistry:
    """
    Регистрация и хранение позиций
    """

    def __init__(self):
        self._positions: Dict[str, Position] = {}
        self._temp_skip: Dict[str, float] = {}
        self._blacklist: Dict[str, float] = {}

    def add(self, position: Position) -> bool:
        """Добавление позиции"""
        if position.figi in self._positions:
            warning(f"⚠️ Позиция {position.ticker} уже существует, обновляем")

        self._positions[position.figi] = position
        return True

    def remove(self, figi: str) -> bool:
        """Удаление позиции"""
        if figi in self._positions:
            del self._positions[figi]
            return True
        return False

    def get(self, figi: str) -> Optional[Position]:
        """Получение позиции"""
        return self._positions.get(figi)

    def get_all(self) -> List[Position]:
        """Получение всех позиций"""
        return list(self._positions.values())

    def count(self) -> int:
        """Количество позиций"""
        return len(self._positions)

    def clear(self):
        """Очистка всех позиций"""
        self._positions.clear()

    def is_temp_skipped(self, figi: str) -> bool:
        """Проверка временной блокировки"""
        expiry = self._temp_skip.get(figi)
        if expiry is None:
            return False
        if time.time() > expiry:
            del self._temp_skip[figi]
            return False
        return True

    def add_temp_skip(self, figi: str, minutes: int):
        """Добавление временной блокировки"""
        self._temp_skip[figi] = time.time() + minutes * 60

    def is_blacklisted(self, figi: str) -> bool:
        """Проверка черного списка"""
        expiry = self._blacklist.get(figi)
        if expiry is None:
            return False
        if time.time() > expiry:
            del self._blacklist[figi]
            return False
        return True

    def add_to_blacklist(self, figi: str, minutes: int):
        """Добавление в черный список"""
        self._blacklist[figi] = time.time() + minutes * 60


class StopOrderManager:
    """
    Управление стоп-приказами
    """

    def __init__(self, bot):
        self.bot = bot
        self._active_stop_losses: Dict[str, Dict] = {}
        self._active_take_profits: Dict[str, Dict] = {}

    def set_stop_loss(self, figi: str, side: str, stop_price: float, quantity: int) -> bool:
        """Установка стоп-лосса"""
        try:
            tbank = self.bot._get_tbank()
            result = tbank.place_stop_loss_order(figi, quantity, stop_price, side)

            if result:
                self._active_stop_losses[figi] = {
                    'stop_price': stop_price,
                    'side': side,
                    'quantity': quantity,
                    'set_at': datetime.now()
                }
                success(f"✅ Стоп-лосс установлен для {figi} на {stop_price:.2f}₽")
                return True

            return False

        except Exception as e:
            error(f"❌ Ошибка установки стоп-лосса: {e}")
            return False

    def set_take_profit(self, figi: str, side: str, tp_price: float, quantity: int) -> bool:
        """Установка тейк-профита"""
        try:
            tbank = self.bot._get_tbank()
            result = tbank.place_take_profit_order(figi, quantity, tp_price, side)

            if result:
                self._active_take_profits[figi] = {
                    'tp_price': tp_price,
                    'side': side,
                    'quantity': quantity,
                    'set_at': datetime.now()
                }
                success(f"✅ Тейк-профит установлен для {figi} на {tp_price:.2f}₽")
                return True

            return False

        except Exception as e:
            error(f"❌ Ошибка установки тейк-профита: {e}")
            return False

    def cancel_stop_loss(self, figi: str) -> bool:
        """Отмена стоп-лосса"""
        if figi in self._active_stop_losses:
            del self._active_stop_losses[figi]
            debug(f"📋 Стоп-лосс для {figi} отменен")
            return True
        return False

    def cancel_take_profit(self, figi: str) -> bool:
        """Отмена тейк-профита"""
        if figi in self._active_take_profits:
            del self._active_take_profits[figi]
            debug(f"📋 Тейк-профит для {figi} отменен")
            return True
        return False


class PositionRiskController:
    """
    Контроль рисков для позиций
    """

    def __init__(self, bot):
        self.bot = bot
        self._drawdown_tracker = DrawdownTracker(bot)

    def check_position(self, position: Position, current_price: float) -> Dict[str, Any]:
        """
        Проверка позиции на риски

        Returns:
            Dict: {
                'should_close': bool,
                'reason': str,
                'action': 'close' | 'hold' | 'trailing'
            }
        """
        result = {
            'should_close': False,
            'reason': '',
            'action': 'hold'
        }

        # 1. Проверка стоп-лосса
        if position.stop_loss_price:
            if position.side == OrderSide.LONG:
                if current_price <= position.stop_loss_price:
                    result['should_close'] = True
                    result['reason'] = f'Стоп-лосс сработал ({current_price:.2f}₽ <= {position.stop_loss_price:.2f}₽)'
                    result['action'] = 'close'
                    return result
            else:  # SHORT
                if current_price >= position.stop_loss_price:
                    result['should_close'] = True
                    result['reason'] = f'Стоп-лосс сработал ({current_price:.2f}₽ >= {position.stop_loss_price:.2f}₽)'
                    result['action'] = 'close'
                    return result

        # 2. Проверка тейк-профита
        if position.take_profit_price:
            if position.side == OrderSide.LONG:
                if current_price >= position.take_profit_price:
                    result['should_close'] = True
                    result[
                        'reason'] = f'Тейк-профит сработал ({current_price:.2f}₽ >= {position.take_profit_price:.2f}₽)'
                    result['action'] = 'close'
                    return result
            else:  # SHORT
                if current_price <= position.take_profit_price:
                    result['should_close'] = True
                    result[
                        'reason'] = f'Тейк-профит сработал ({current_price:.2f}₽ <= {position.take_profit_price:.2f}₽)'
                    result['action'] = 'close'
                    return result

        # 3. Проверка трейлинг-стопа
        if position.trailing_stop_pct and position.trailing_stop_pct > 0:
            if position.should_trailing_stop(current_price):
                result['should_close'] = True
                result['reason'] = f'Трейлинг-стоп сработал'
                result['action'] = 'trailing'
                return result

        # 4. Проверка таймаута
        if position.should_timeout(config.get_adaptive_timeout(10000)):
            profit_pct = position.current_profit_pct(current_price)
            if profit_pct > 0:
                result['should_close'] = True
                result['reason'] = f'Таймаут {config.get_adaptive_timeout(10000)} мин при прибыли {profit_pct:.1f}%'
                result['action'] = 'close'
                return result

        return result

    def should_close_all(self, positions: List[Position]) -> bool:
        """Проверка, нужно ли закрыть все позиции"""
        # Проверка дневного лимита убытка
        daily_loss = self.bot.daily_loss_limit
        if not daily_loss.is_trading_allowed():
            return True

        # Проверка маржи
        margin_guard = self.bot.margin_guard
        status = margin_guard.get_margin_status()
        if status.get('margin_rate', 0) > config.emergency_margin_threshold:
            return True

        return False


class DrawdownTracker:
    """Отслеживание просадок"""

    def __init__(self, bot):
        self.bot = bot
        self._equity_history: List[float] = []
        self._peak = 0
        self._max_drawdown = 0
        self._timeframe_drawdowns: Dict[str, float] = {}

    def update_equity(self, current_equity: float):
        """Обновление эквити"""
        self._equity_history.append(current_equity)

        if current_equity > self._peak:
            self._peak = current_equity

        if self._peak > 0:
            drawdown = (self._peak - current_equity) / self._peak * 100
            if drawdown > self._max_drawdown:
                self._max_drawdown = drawdown

    def get_max_drawdown(self) -> float:
        """Получение максимальной просадки"""
        return self._max_drawdown

    def check_timeframe_drawdown(self, timeframe: str, pnl: float) -> bool:
        """
        Проверка просадки по тайм-фрейму

        Returns:
            bool: True если просадка превысила лимит
        """
        limit = config.get_timeframe_drawdown_limit(timeframe)
        current = self._timeframe_drawdowns.get(timeframe, 0)

        if pnl < current:
            current = pnl
            self._timeframe_drawdowns[timeframe] = current

        if abs(current) > limit:
            warning(f"⚠️ {timeframe}: просадка {abs(current):.1f}% > лимит {limit}%")
            return True

        return False


class PositionManagerRefactored:
    """
    Оптимизированный менеджер позиций (фасад)

    Делегирует задачи:
    - PositionRegistry: хранение позиций
    - StopOrderManager: управление стоп-приказами
    - PositionRiskController: контроль рисков
    """

    def __init__(self, bot):
        self.bot = bot
        self.registry = PositionRegistry()
        self.stop_manager = StopOrderManager(bot)
        self.risk_controller = PositionRiskController(bot)

    def add_position(
            self,
            figi: str,
            ticker: str,
            quantity: int,
            price: float,
            side: OrderSide,
            take_profit_pct: float = None,
            stop_loss_pct: float = None,
            trailing_stop_pct: float = None,
            auto_set_stop: bool = True
    ) -> bool:
        """
        Добавление позиции
        """
        # Проверяем, есть ли уже позиция
        if self.registry.get(figi):
            warning(f"⚠️ Позиция {ticker} уже существует")
            return False

        # Создаем позицию
        position = Position(
            figi=figi,
            ticker=ticker,
            quantity=quantity,
            avg_price=price,
            side=side,
            take_profit_pct=take_profit_pct or config.take_profit_pct,
            stop_loss_pct=stop_loss_pct or config.stop_loss_pct,
            trailing_stop_pct=trailing_stop_pct or config.trailing_stop_pct,
            open_time=datetime.now()
        )

        # Рассчитываем SL/TP
        position.calculate_sltp()

        # Добавляем в реестр
        self.registry.add(position)

        # Автоматическая установка стоп-приказов
        if auto_set_stop:
            self._set_stop_orders(position)

        success(f"✅ Позиция {ticker} открыта: {quantity} шт по {price:.2f}₽")
        return True

    def remove_position(self, figi: str) -> bool:
        """Удаление позиции"""
        position = self.registry.get(figi)
        if not position:
            return False

        # Отменяем стоп-приказы
        self.stop_manager.cancel_stop_loss(figi)
        self.stop_manager.cancel_take_profit(figi)

        # Удаляем из реестра
        return self.registry.remove(figi)

    def get_position(self, figi: str) -> Optional[Position]:
        """Получение позиции"""
        return self.registry.get(figi)

    def get_all_positions(self) -> List[Position]:
        """Получение всех позиций"""
        return self.registry.get_all()

    def check_all_positions(self) -> List[Dict[str, Any]]:
        """Проверка всех позиций"""
        results = []

        for position in self.get_all_positions():
            # Получаем текущую цену
            current_price = self.bot._get_tbank().get_current_price(position.figi)
            if not current_price:
                continue

            # Обновляем максимум/минимум для трейлинга
            position.update_high_low(current_price)

            # Проверяем риски
            check_result = self.risk_controller.check_position(position, current_price)

            if check_result['should_close']:
                # Закрываем позицию
                self._close_position(position, current_price, check_result['reason'])

                results.append({
                    'position': position,
                    'action': 'closed',
                    'reason': check_result['reason']
                })
            else:
                results.append({
                    'position': position,
                    'action': 'hold',
                    'reason': 'OK'
                })

        return results

    def _set_stop_orders(self, position: Position):
        """Установка стоп-приказов для позиции"""
        if position.stop_loss_price:
            side = "LONG" if position.side == OrderSide.LONG else "SHORT"
            self.stop_manager.set_stop_loss(
                position.figi,
                side,
                position.stop_loss_price,
                position.quantity
            )

        if position.take_profit_price:
            side = "LONG" if position.side == OrderSide.LONG else "SHORT"
            self.stop_manager.set_take_profit(
                position.figi,
                side,
                position.take_profit_price,
                position.quantity
            )

    def _close_position(self, position: Position, current_price: float, reason: str):
        """Закрытие позиции"""
        try:
            tbank = self.bot._get_tbank()
            side = "BUY" if position.side == OrderSide.SHORT else "SELL"

            result = tbank.sell(position.figi, position.quantity, use_market=True) if side == "SELL" else tbank.buy(
                position.figi, position.quantity, use_market=True)

            if result:
                profit_pct = position.current_profit_pct(current_price)
                profit_amount = position.current_profit_amount(current_price)

                info(f"📊 Закрыта позиция {position.ticker}: {reason}")
                info(f"   Прибыль: {profit_pct:.1f}% ({profit_amount:.2f}₽)")

                self.remove_position(position.figi)
            else:
                error(f"❌ Не удалось закрыть позицию {position.ticker}")

        except Exception as e:
            error(f"❌ Ошибка закрытия позиции {position.ticker}: {e}")