# trading_bot/core/cache_manager.py
"""Централизованное управление всеми кэшами бота"""

from typing import Optional, Dict, Any
import time

from trading_bot.cache.ttl_cache import TTLCache
from trading_bot.cache.price_cache import PriceCache
from trading_bot.cache.position_cache import PositionCache
from trading_bot.cache.validation_cache import ValidationCache
from trading_bot.logger import debug, info


class CacheManager:
    """
    Централизованное управление кэшами бота

    Содержит все кэши:
    - Цены
    - Позиции
    - Валидация
    - FIGI/Ticker
    - Свечи
    - Сканер
    """

    def __init__(self, config):
        self.config = config

        # Основные кэши
        self.price_cache = PriceCache(default_ttl=config.get_cache_ttl_for_mode(0, 'price'))
        self.position_cache = PositionCache(default_ttl=config.get_cache_ttl_for_mode(0, 'position'))
        self.validation_cache = ValidationCache(default_ttl_hours=config.get_cache_ttl_for_mode(0, 'validation'))

        # Дополнительные кэши (in-memory словари)
        self._figi_to_ticker_cache: Dict[str, str] = {}
        self._ticker_to_figi_cache: Dict[str, str] = {}
        self._temp_skip_cache: Dict[str, float] = {}  # {figi: expiry_timestamp}
        self._blacklist_cache: Dict[str, float] = {}  # {figi: expiry_timestamp}

        # Кэш сканера (используется StockScanner)
        self.scanner_cache = TTLCache(
            default_ttl=config.get_cache_ttl_for_mode(0, 'scanner'),
            max_size=1000,
            name="scanner_cache"
        )

        # Статистика
        self._stats = {
            'price_hits': 0,
            'price_misses': 0,
            'position_hits': 0,
            'position_misses': 0,
            'validation_hits': 0,
            'validation_misses': 0,
        }

    # ==================== ЦЕНЫ ====================

    def get_price(self, figi: str) -> Optional[float]:
        """Получение цены из кэша"""
        price = self.price_cache.get(figi)
        if price is not None:
            self._stats['price_hits'] += 1
        else:
            self._stats['price_misses'] += 1
        return price

    def set_price(self, figi: str, price: float, ttl: Optional[int] = None):
        """Сохранение цены в кэш"""
        self.price_cache.set(figi, price, ttl)

    def invalidate_price(self, figi: str):
        """Инвалидация цены"""
        self.price_cache.invalidate(figi)

    # ==================== ПОЗИЦИИ ====================

    def get_positions(self) -> Optional[list]:
        """Получение позиций из кэша"""
        positions = self.position_cache.get('all')
        if positions is not None:
            self._stats['position_hits'] += 1
        else:
            self._stats['position_misses'] += 1
        return positions

    def set_positions(self, positions: list, ttl: Optional[int] = None):
        """Сохранение позиций в кэш"""
        self.position_cache.set('all', positions, ttl)

    def invalidate_positions(self):
        """Инвалидация позиций"""
        self.position_cache.clear()

    # ==================== ВАЛИДАЦИЯ ====================

    def get_validation(self, ticker: str) -> Optional[Dict]:
        """Получение результата валидации из кэша"""
        result = self.validation_cache.get(ticker)
        if result is not None:
            self._stats['validation_hits'] += 1
        else:
            self._stats['validation_misses'] += 1
        return result

    def set_validation(self, ticker: str, passed: bool, stats: Dict):
        """Сохранение результата валидации"""
        self.validation_cache.set(ticker, passed, stats)

    def invalidate_validation(self, ticker: Optional[str] = None):
        """Инвалидация валидации"""
        if ticker:
            # TODO: добавить метод delete в ValidationCache
            pass
        else:
            self.validation_cache.clear()

    # ==================== FIGI/TICKER ====================

    def get_figi_by_ticker(self, ticker: str) -> Optional[str]:
        """Получение FIGI по тикеру"""
        return self._ticker_to_figi_cache.get(ticker.upper())

    def get_ticker_by_figi(self, figi: str) -> Optional[str]:
        """Получение тикера по FIGI"""
        return self._figi_to_ticker_cache.get(figi)

    def set_figi_ticker_mapping(self, figi: str, ticker: str):
        """Сохранение маппинга FIGI-Ticker"""
        self._figi_to_ticker_cache[figi] = ticker.upper()
        self._ticker_to_figi_cache[ticker.upper()] = figi

    # ==================== ВРЕМЕННЫЕ БЛОКИРОВКИ ====================

    def is_temp_skipped(self, figi: str) -> bool:
        """Проверка, не заблокирован ли инструмент временно"""
        expiry = self._temp_skip_cache.get(figi)
        if expiry is None:
            return False
        if time.time() > expiry:
            del self._temp_skip_cache[figi]
            return False
        return True

    def add_temp_skip(self, figi: str, minutes: int):
        """Добавление временной блокировки"""
        self._temp_skip_cache[figi] = time.time() + minutes * 60

    def is_blacklisted(self, figi: str) -> bool:
        """Проверка, не в черном ли списке"""
        expiry = self._blacklist_cache.get(figi)
        if expiry is None:
            return False
        if time.time() > expiry:
            del self._blacklist_cache[figi]
            return False
        return True

    def add_to_blacklist(self, figi: str, minutes: int):
        """Добавление в черный список"""
        self._blacklist_cache[figi] = time.time() + minutes * 60

    def cleanup_expired(self):
        """Очистка просроченных блокировок"""
        now = time.time()

        # Временные блокировки
        for figi, expiry in list(self._temp_skip_cache.items()):
            if now > expiry:
                del self._temp_skip_cache[figi]

        # Черный список
        for figi, expiry in list(self._blacklist_cache.items()):
            if now > expiry:
                del self._blacklist_cache[figi]

    def clear_all(self):
        """Очистка всех кэшей"""
        self.price_cache.clear()
        self.position_cache.clear()
        self.validation_cache.clear()
        self.scanner_cache.clear_all()
        self._figi_to_ticker_cache.clear()
        self._ticker_to_figi_cache.clear()
        self._temp_skip_cache.clear()
        self._blacklist_cache.clear()

    # ==================== СТАТИСТИКА ====================

    def get_stats(self) -> Dict[str, Any]:
        """Получение статистики всех кэшей"""
        return {
            'price': {
                'hits': self._stats['price_hits'],
                'misses': self._stats['price_misses'],
                'hit_rate': self._get_hit_rate(self._stats['price_hits'], self._stats['price_misses']),
                'size': len(self.price_cache._cache) if hasattr(self.price_cache, '_cache') else 0,
            },
            'position': {
                'hits': self._stats['position_hits'],
                'misses': self._stats['position_misses'],
                'hit_rate': self._get_hit_rate(self._stats['position_hits'], self._stats['position_misses']),
            },
            'validation': {
                'hits': self._stats['validation_hits'],
                'misses': self._stats['validation_misses'],
                'hit_rate': self._get_hit_rate(self._stats['validation_hits'], self._stats['validation_misses']),
                'size': len(self.validation_cache._cache) if hasattr(self.validation_cache, '_cache') else 0,
            },
            'scanner': {
                'size': len(self.scanner_cache),
                'max_size': self.scanner_cache._max_size if hasattr(self.scanner_cache, '_max_size') else 1000,
            },
            'figi_mapping': {
                'figi_to_ticker': len(self._figi_to_ticker_cache),
                'ticker_to_figi': len(self._ticker_to_figi_cache),
            },
            'temp_skip': len(self._temp_skip_cache),
            'blacklist': len(self._blacklist_cache),
        }

    def _get_hit_rate(self, hits: int, misses: int) -> float:
        """Расчет процента попаданий"""
        total = hits + misses
        if total == 0:
            return 0.0
        return hits / total * 100

    def print_stats(self):
        """Вывод статистики в консоль"""
        stats = self.get_stats()

        print("\n" + "=" * 60)
        print("📊 СТАТИСТИКА КЭШЕЙ")
        print("=" * 60)

        print(f"\n💰 Цены:")
        print(f"   Попаданий: {stats['price']['hits']}")
        print(f"   Промахов: {stats['price']['misses']}")
        print(f"   Процент: {stats['price']['hit_rate']:.1f}%")
        print(f"   Размер: {stats['price']['size']}")

        print(f"\n📈 Позиции:")
        print(f"   Попаданий: {stats['position']['hits']}")
        print(f"   Промахов: {stats['position']['misses']}")
        print(f"   Процент: {stats['position']['hit_rate']:.1f}%")

        print(f"\n✅ Валидация:")
        print(f"   Попаданий: {stats['validation']['hits']}")
        print(f"   Промахов: {stats['validation']['misses']}")
        print(f"   Процент: {stats['validation']['hit_rate']:.1f}%")
        print(f"   Размер: {stats['validation']['size']}")

        print(f"\n🔍 Сканер:")
        print(f"   Размер: {stats['scanner']['size']}/{stats['scanner']['max_size']}")

        print(f"\n📋 Маппинг FIGI:")
        print(f"   FIGI→Ticker: {stats['figi_mapping']['figi_to_ticker']}")
        print(f"   Ticker→FIGI: {stats['figi_mapping']['ticker_to_figi']}")

        print(f"\n⏸️ Временные блокировки: {stats['temp_skip']}")
        print(f"🚫 Черный список: {stats['blacklist']}")
        print("=" * 60 + "\n")