# trading_bot/api/rate_limiter.py
"""Rate Limiting для API запросов"""

import time
from typing import Dict, Optional, Any
from collections import defaultdict


class RateLimiter:
    """Управление лимитами запросов к API"""

    def __init__(self):
        self._last_request_time: Dict[str, float] = {}
        self._error_count: Dict[str, int] = defaultdict(int)

        # Интервалы между запросами (в секундах)
        self._intervals = {
            "order": 0.3,
            "stop_order": 2.0,
            "candles": 2.5,
            "price": 0.2,
            "shares": 0.5,
            "margin": 1.5,
            "trading_status": 1.0,
            "default": 1.0,
        }

    def wait(self, operation_type: str = "default"):
        """
        Ожидание перед запросом (с учетом ошибок)

        Args:
            operation_type: Тип операции (для разных интервалов)
        """
        now = time.time()

        # Получаем базовый интервал
        base_interval = self._intervals.get(operation_type, self._intervals["default"])

        # Учитываем ошибки (пенальти)
        error_count = self._error_count.get(operation_type, 0)
        penalty = min(5.0, error_count * 0.5)

        interval = base_interval + penalty

        # Проверяем последний запрос
        last = self._last_request_time.get(operation_type, 0)
        elapsed = now - last

        if elapsed < interval:
            wait_time = interval - elapsed
            if wait_time > 0.1:  # Не логируем маленькие паузы
                from trading_bot.logger import debug
                debug(f"⏳ Rate limit ({operation_type}): ждём {wait_time:.2f}с")
            time.sleep(wait_time)

        # Обновляем время запроса
        self._last_request_time[operation_type] = time.time()

    def record_error(self, operation_type: str):
        """Запись ошибки (увеличивает пенальти)"""
        self._error_count[operation_type] = min(10, self._error_count.get(operation_type, 0) + 1)

    def reset_errors(self, operation_type: Optional[str] = None):
        """Сброс счетчика ошибок"""
        if operation_type:
            self._error_count[operation_type] = 0
        else:
            self._error_count.clear()

    def get_stats(self) -> Dict[str, Any]:
        """Статистика rate limiter"""
        return {
            'last_requests': self._last_request_time.copy(),
            'error_counts': dict(self._error_count),
            'intervals': self._intervals.copy(),
        }