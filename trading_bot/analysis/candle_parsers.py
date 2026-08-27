# trading_bot/analysis/candle_parsers.py
"""Парсеры свечей для разных форматов - РЕФАКТОРИНГ."""

from abc import ABC, abstractmethod
from typing import Any


class CandleParser(ABC):
    """Базовый класс для парсинга свечей."""

    @abstractmethod
    def parse(self, candle: Any) -> tuple[float, float, float, float] | None:
        """Парсит одну свечу в формат (high, low, close, open)."""

    @abstractmethod
    def supports(self, candle: Any) -> bool:
        """Проверяет, поддерживает ли парсер данный формат свечи."""


class ObjectCandleParser(CandleParser):
    """Парсер для объектов с атрибутами high, low, close, open."""

    def supports(self, candle: Any) -> bool:
        return hasattr(candle, "high") and hasattr(candle, "low") and hasattr(candle, "close")

    def parse(self, candle: Any) -> tuple[float, float, float, float] | None:
        try:
            high = getattr(candle, "high", 0)
            low = getattr(candle, "low", 0)
            close = getattr(candle, "close", 0)
            open_price = getattr(candle, "open", close)

            if high <= 0 or low <= 0 or close <= 0:
                return None
            return (float(high), float(low), float(close), float(open_price))
        except (TypeError, ValueError):
            return None


class DictCandleParser(CandleParser):
    """Парсер для словарей с ключами high, low, close, open."""

    def supports(self, candle: Any) -> bool:
        return isinstance(candle, dict) and "close" in candle

    def parse(self, candle: Any) -> tuple[float, float, float, float] | None:
        try:
            high = candle.get("high", 0)
            low = candle.get("low", 0)
            close = candle.get("close", 0)
            open_price = candle.get("open", close)

            if high <= 0 or low <= 0 or close <= 0:
                return None
            return (float(high), float(low), float(close), float(open_price))
        except (TypeError, ValueError):
            return None


class ListCandleParser(CandleParser):
    """
    Парсер для списков/кортежей.
    
    Поддерживает форматы:
    - [close, volume] - только цена закрытия и объём
    - [open, high, low, close] - полный OHLC
    - [close, high, low, open] - OHLC в другом порядке
    - [close] - только цена закрытия
    """

    def supports(self, candle: Any) -> bool:
        return isinstance(candle, (list, tuple)) and len(candle) >= 1

    def parse(self, candle: Any) -> tuple[float, float, float, float] | None:
        try:
            length = len(candle)
            
            # Только цена (1 элемент)
            if length == 1:
                price = float(candle[0])
                if price <= 0:
                    return None
                return (price, price, price, price)
            
            # [close, volume] (2 элемента)
            if length == 2:
                price = float(candle[0])
                if price <= 0:
                    return None
                return (price, price, price, price)
            
            # 4+ элементов - определяем формат
            if length >= 4:
                c1, c2, c3, c4 = float(candle[0]), float(candle[1]), float(candle[2]), float(candle[3])
                
                # Проверка: [open, high, low, close]
                # high >= low и high >= open и high >= close
                if c2 >= c3 and c2 >= c1 and c2 >= c4:
                    return (c2, c3, c4, c1)
                
                # Проверка: [close, high, low, open]
                if c1 >= c2 and c1 >= c3 and c1 >= c4:
                    return (c2, c3, c1, c4)
                
                # Проверка: [open, close, high, low]
                if c2 >= c1 and c2 >= c3 and c2 >= c4:
                    return (c3, c4, c2, c1)
                
                # Проверка: [close, open, high, low]
                if c3 >= c1 and c3 >= c2 and c3 >= c4:
                    return (c3, c4, c1, c2)
                
                # Fallback: предполагаем [open, high, low, close]
                if c2 >= c1 and c2 >= c4 and c3 <= c1 and c3 <= c4:
                    return (c2, c3, c4, c1)
                
                # Если ничего не подошло, берём [close] как есть
                if c1 > 0:
                    return (c1, c1, c1, c1)
                if c4 > 0:
                    return (c4, c4, c4, c4)
                if c2 > 0:
                    return (c2, c2, c2, c2)
                if c3 > 0:
                    return (c3, c3, c3, c3)
            
            # Любой другой случай
            for val in candle:
                if isinstance(val, (int, float)) and val > 0:
                    price = float(val)
                    return (price, price, price, price)
                    
            return None
            
        except (TypeError, ValueError, IndexError):
            return None


class CandleParserFactory:
    """Фабрика для создания парсеров свечей."""

    def __init__(self):
        self._parsers = [
            ObjectCandleParser(),
            DictCandleParser(),
            ListCandleParser(),
        ]

    def get_parser(self, candle: Any) -> CandleParser:
        """Возвращает подходящий парсер для свечи."""
        for parser in self._parsers:
            if parser.supports(candle):
                return parser
        # Всегда должен быть хотя бы один подходящий парсер
        return self._parsers[-1]  # ListCandleParser

    def parse_candle(self, candle: Any, prices: list[float], index: int) -> tuple:
        """
        Парсит одну свечу, возвращает (high, low, close, open).
        
        Args:
            candle: Свеча в любом формате
            prices: Список цен (используется как fallback)
            index: Индекс свечи в списке
            
        Returns:
            Tuple[float, float, float, float]: (high, low, close, open)
        """
        parser = self.get_parser(candle)
        result = parser.parse(candle)
        
        if result is not None:
            return result
        
        # Fallback: используем цену из массива
        price = prices[index] if index < len(prices) and prices[index] > 0 else 0.0
        if price <= 0:
            # Последняя надежда: пробуем извлечь цену из candle
            if isinstance(candle, (list, tuple)) and len(candle) > 0:
                try:
                    price = float(candle[0])
                except (TypeError, ValueError):
                    price = 0.0
        return (price, price, price, price)


# Глобальная фабрика
candle_parser_factory = CandleParserFactory()


# ========================================================================
# ВСПОМОГАТЕЛЬНАЯ ФУНКЦИЯ
# ========================================================================

def parse_candle_simple(candle: Any) -> tuple[float, float, float, float] | None:
    """
    Простая функция для быстрого парсинга одной свечи.
    
    Args:
        candle: Свеча в любом формате
        
    Returns:
        Tuple[float, float, float, float]: (high, low, close, open) или None
    """
    return candle_parser_factory.get_parser(candle).parse(candle)


# ========================================================================
# ТЕСТИРОВАНИЕ
# ========================================================================

if __name__ == "__main__":
    # Тестовые данные
    test_candles = [
        # Объект
        type('Obj', (), {'high': 110, 'low': 90, 'close': 105, 'open': 100})(),
        # Словарь
        {'high': 110, 'low': 90, 'close': 105, 'open': 100},
        # Список [open, high, low, close]
        [100, 110, 90, 105],
        # Список [close, volume]
        [105, 1000],
        # Список [close]
        [105],
        # Кортеж
        (100, 110, 90, 105),
        # Список [close, high, low, open]
        [105, 110, 90, 100],
    ]
    
    print("=" * 60)
    print("🧪 ТЕСТ ПАРСЕРОВ СВЕЧЕЙ")
    print("=" * 60)
    
    for i, candle in enumerate(test_candles, 1):
        result = parse_candle_simple(candle)
        print(f"{i}. {type(candle).__name__}: {result}")
    
    print("=" * 60)
    print("✅ Тест завершён")
