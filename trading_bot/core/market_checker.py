"""Проверка состояния рынка"""

from datetime import datetime, time as dt_time

from ..utils.time_utils import get_moscow_time


class MarketChecker:
    """Проверка состояния рынка и режимов торгов"""

    def __init__(self):
        self._otc_mode_cache = None
        self._otc_cache_time = 0

    def is_otc_mode(self, figi: str = None) -> bool:
        """Проверка OTC режима с API проверкой"""
        # 1. Локальная проверка (fallback)
        if self._is_otc_by_time():
            return True
        
        # 2. Проверка через API (если есть figi)
        if figi:
            try:
                from trading_bot.api.tbank_client import tbank
                status = tbank.get_trading_status(figi)
                if status and status.get('trading_status') == 14:  # DEALER_NORMAL_TRADING
                    return True
            except Exception:
                pass
        
        return False

    def _is_otc_by_time(self) -> bool:
        """Проверка OTC по времени (fallback)"""
        now = get_moscow_time()
        current_time = now.time()
        weekday = now.weekday()
        is_weekend = weekday >= 5

        if is_weekend:
            return True

        EVENING_START = dt_time(19, 0)
        MORNING_START = dt_time(6, 50)
        MORNING_END = dt_time(9, 50)

        if current_time >= EVENING_START:
            return True

        if MORNING_START <= current_time <= MORNING_END:
            return False

        MAIN_START = dt_time(9, 50)
        MAIN_END = dt_time(18, 59)

        if MAIN_START <= current_time <= MAIN_END:
            return False

        return True

    def is_main_session(self) -> bool:
        """Проверка основной сессии"""
        now = get_moscow_time()
        current_time = now.time()
        weekday = now.weekday()

        if weekday >= 5:  # выходные
            return False

        MAIN_START = dt_time(9, 50)
        MAIN_END = dt_time(18, 59)

        return MAIN_START <= current_time <= MAIN_END

    def is_evening_session(self) -> bool:
        """Проверка вечерней сессии"""
        now = get_moscow_time()
        current_time = now.time()
        weekday = now.weekday()

        if weekday >= 5:
            return False

        EVENING_START = dt_time(19, 0, 1)
        EVENING_END = dt_time(23, 49, 59)

        return EVENING_START <= current_time <= EVENING_END

    def is_morning_session(self) -> bool:
        """Проверка утренней сессии"""
        now = get_moscow_time()
        current_time = now.time()
        weekday = now.weekday()

        if weekday >= 5:
            return False

        MORNING_START = dt_time(6, 50)
        MORNING_END = dt_time(9, 49, 59)

        return MORNING_START <= current_time <= MORNING_END

    def get_session_name(self) -> str:
        """Получение названия текущей сессии"""
        if self.is_morning_session():
            return "morning"
        elif self.is_main_session():
            return "main"
        elif self.is_evening_session():
            return "evening"
        else:
            return "closed"


# Глобальный экземпляр
market_checker = MarketChecker()
