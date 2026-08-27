# trading_bot/monitoring/drawdown_tracker.py
"""Отслеживание просадок (drawdown) - ПОЛНАЯ ВЕРСИЯ по книге Чеботарева"""

import time
from typing import List, Dict, Tuple
from datetime import datetime, timedelta, timezone

from ..logger import info, success, warning, error, debug, get_logger

MOSCOW_TZ = timezone(timedelta(hours=3))


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


def _get_telegram():
    from trading_bot.telegram.telegram_notifier import get_telegram_notifier
    return get_telegram_notifier()


class DrawdownTracker:
    """
    Отслеживание просадки депозита (второй эшелон защиты).
    По книге Чеботарева: правило 11 — контроль общей просадки.
    """
    
    def __init__(self, bot=None):
        self.bot = bot
        self._equity_peak = None
        self._equity_history = []
        self._max_drawdown_pct = 0
        self._drawdown_start_time = None
        self._recovery_time = None
        self._timeframe_drawdowns = {}  # {timeframe: [history]}
        self._timeframe_blocked = set()  # Заблокированные ТФ
        self._last_check_time = datetime.now(MOSCOW_TZ)
        self._last_drawdown_warning = 0
        self._max_points = 1000
        
    def update_equity(self, current_equity: float) -> Dict:
        """
        Обновление текущей эквити и проверка просадки.
        Возвращает статус: можно ли открывать новые позиции.
        """
        if self._equity_peak is None or current_equity > self._equity_peak:
            self._equity_peak = current_equity
            if self._drawdown_start_time is not None:
                self._recovery_time = datetime.now(MOSCOW_TZ)
                info(f"📈 Восстановление после просадки! Пик: {self._equity_peak:.0f}₽")
                self._drawdown_start_time = None
        
        if self._equity_peak and self._equity_peak > 0:
            drawdown = (self._equity_peak - current_equity) / self._equity_peak * 100
            if drawdown > self._max_drawdown_pct:
                self._max_drawdown_pct = drawdown
        else:
            drawdown = 0
        
        self._equity_history.append({
            'time': datetime.now(MOSCOW_TZ),
            'equity': current_equity,
            'drawdown': drawdown,
            'peak': self._equity_peak
        })
        
        if len(self._equity_history) > self._max_points:
            self._equity_history = self._equity_history[-500:]
        
        return {
            'equity': current_equity,
            'peak': self._equity_peak,
            'drawdown_pct': drawdown,
            'max_drawdown_pct': self._max_drawdown_pct,
            'can_open': drawdown < 15.0,
            'in_drawdown': drawdown > 5.0
        }

    def add_point(self, value: float):
        """Добавление точки эквити (совместимость)"""
        self.update_equity(value)

    def check(self):
        """Проверка текущей просадки (совместимость)"""
        try:
            _, total_capital, _ = _get_tbank().get_available_funds()
            self.update_equity(total_capital)
        except Exception as e:
            debug(f"Ошибка в DrawdownTracker.check: {e}")

    def get_max_drawdown(self) -> float:
        """Получение максимальной просадки"""
        return self._max_drawdown_pct
    
    def check_timeframe_drawdown(self, timeframe: int, pnl: float) -> bool:
        """
        Проверка просадки по тайм-фрейму (из книги).
        Если просадка > 15% — приостанавливаем торговлю на этом ТФ.
        """
        if timeframe not in self._timeframe_drawdowns:
            self._timeframe_drawdowns[timeframe] = []
        
        self._timeframe_drawdowns[timeframe].append(pnl)
        
        if len(self._timeframe_drawdowns[timeframe]) > 100:
            self._timeframe_drawdowns[timeframe] = self._timeframe_drawdowns[timeframe][-50:]
        
        history = self._timeframe_drawdowns[timeframe]
        peak = max(history) if history else 0
        current = history[-1] if history else 0
        
        if peak <= 0 or current <= 0:
            if timeframe in self._timeframe_blocked:
                self._timeframe_blocked.remove(timeframe)
                info(f"✅ Тайм-фрейм {timeframe}мин разблокирован (некорректные данные)")
            return True
        
        drawdown = (peak - current) / peak * 100
        
        if drawdown > 100:
            warning(f"⚠️ Аномальная просадка на ТФ {timeframe}мин: {drawdown:.1f}% — сбрасываем")
            self._timeframe_drawdowns[timeframe] = []
            if timeframe in self._timeframe_blocked:
                self._timeframe_blocked.remove(timeframe)
            return True
        
        if drawdown > 15.0:
            if timeframe not in self._timeframe_blocked:
                self._timeframe_blocked.add(timeframe)
                warning(f"📉 Тайм-фрейм {timeframe}мин: просадка {drawdown:.1f}% > 15% — БЛОКИРОВКА")
            return False
        
        if drawdown < 5.0 and timeframe in self._timeframe_blocked:
            self._timeframe_blocked.remove(timeframe)
            info(f"✅ Тайм-фрейм {timeframe}мин разблокирован (просадка {drawdown:.1f}%)")
        
        return True
    
    def get_timeframe_status(self) -> Dict:
        """Статус всех тайм-фреймов"""
        result = {}
        for tf in self._timeframe_drawdowns:
            history = self._timeframe_drawdowns[tf]
            if history:
                peak = max(history)
                current = history[-1]
                drawdown = (peak - current) / peak * 100 if peak > 0 else 0
                result[tf] = {
                    'drawdown': round(drawdown, 1),
                    'blocked': tf in self._timeframe_blocked,
                    'trades': len(history)
                }
        return result
    
    def reset(self):
        """Сброс трекера"""
        self._equity_peak = None
        self._equity_history = []
        self._max_drawdown_pct = 0
        self._drawdown_start_time = None
        self._recovery_time = None
        self._timeframe_drawdowns = {}
        self._timeframe_blocked = set()
        info("🔄 Трекер просадки сброшен")
    
    def _calculate_max_drawdown(self) -> Tuple[float, float]:
        """Расчёт максимальной просадки (для совместимости)"""
        max_drawdown = 0
        max_drawdown_pct = 0
        running_peak = 0
        
        for entry in self._equity_history:
            value = entry['equity'] if isinstance(entry, dict) else entry
            if value > running_peak:
                running_peak = value
            dd = running_peak - value
            dd_pct = (dd / running_peak * 100) if running_peak > 0 else 0
            if dd_pct > max_drawdown_pct:
                max_drawdown_pct = dd_pct
                max_drawdown = dd
        
        return max_drawdown, max_drawdown_pct