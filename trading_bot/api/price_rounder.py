# trading_bot/api/price_rounder.py
"""Сервис для округления цен до минимального шага"""

from typing import Optional, Dict
from trading_bot.api.api_gateway import APIGateway


class PriceRounder:
    """Округление цен до минимального шага инструмента"""

    def __init__(self, gateway: APIGateway):
        self.gateway = gateway
        self._step_cache = {}

    def get_min_price_increment(self, figi: str) -> float:
        """Получение минимального шага цены для инструмента"""
        # Проверяем кэш
        if figi in self._step_cache:
            return self._step_cache[figi]

        # Получаем через API
        instrument = self.gateway.get_instrument_by_figi(figi)
        if instrument:
            step = instrument.get('min_price_increment', 0.01)
            if step > 0:
                self._step_cache[figi] = step
                return step

        return 0.01

    def round_price(self, figi: str, price: float) -> float:
        """
        Округление цены до минимального шага инструмента

        Args:
            figi: FIGI инструмента
            price: Цена для округления

        Returns:
            float: Округленная цена
        """
        step = self.get_min_price_increment(figi)
        if step <= 0:
            step = 0.01

        # Округляем до шага
        rounded = round(price / step) * step

        # Определяем количество знаков после запятой
        step_str = str(step)
        if '.' in step_str:
            decimal_places = len(step_str.split('.')[1])
        else:
            decimal_places = 0

        result = round(rounded, decimal_places)

        # Гарантируем положительное значение
        if result <= 0 and price > 0:
            result = step if step >= 0.01 else 0.01

        return result

    def round_price_safe(self, figi: str, price: float) -> float:
        """
        Безопасное округление с логированием отклонений
        """
        rounded = self.round_price(figi, price)

        # Логируем значительные отклонения
        if abs(rounded - price) > 0.001:
            from trading_bot.logger import debug
            debug(f"💰 Цена скорректирована: {price:.4f} → {rounded:.4f}")

        return rounded

    def clear_cache(self):
        """Очистка кэша шагов цен"""
        self._step_cache.clear()