# trading_bot/api/data_fetcher.py
"""Сервис для получения данных из API"""

from typing import List, Optional, Tuple, Dict, Any
from datetime import datetime, timedelta, timezone
import time

from trading_bot.api.api_gateway import APIGateway
from trading_bot.api.rate_limiter import RateLimiter
from trading_bot.logger import info, success, error, warning, debug

MOSCOW_TZ = timezone(timedelta(hours=3))


class DataFetcher:
    """Получение данных из T-Invest API"""

    def __init__(self, gateway: APIGateway, rate_limiter: RateLimiter):
        self.gateway = gateway
        self.rate_limiter = rate_limiter

        # Кэши
        self._ticker_cache = {}
        self._figi_to_ticker_cache = {}
        self._shares_cache = None
        self._shares_cache_time = 0
        self._shares_cache_ttl = 60
        self._balance_cache = None
        self._balance_cache_time = 0
        self._margin_cache = None
        self._margin_cache_time = 0
        self._margin_cache_ttl = 15
        self._margin_error_time = None
        self._candles_cache = {}
        self._candles_cache_time = {}
        self._candles_cache_ttl = 30
        self._max_cache_size = 100

    # ==================== ЦЕНЫ ====================

    def get_current_price(self, figi: str) -> Optional[float]:
        """Получение текущей цены"""
        self.rate_limiter.wait("price")
        return self.gateway.get_current_price(figi)

    # ==================== СВЕЧИ ====================

    def get_candles(self, figi: str, days: int = 5, interval_minutes: int = 5) -> List[Tuple[float, float]]:
        """Получение свечей с кэшированием"""
        cache_key = f"{figi}_{days}_{interval_minutes}"

        # Проверяем кэш
        now = time.time()
        if cache_key in self._candles_cache:
            cache_time = self._candles_cache_time.get(cache_key, 0)
            if (now - cache_time) < self._candles_cache_ttl:
                return self._candles_cache[cache_key].copy()

        # Очистка старого кэша
        if len(self._candles_cache) > self._max_cache_size:
            keys_to_remove = list(self._candles_cache.keys())[:self._max_cache_size // 2]
            for key in keys_to_remove:
                del self._candles_cache[key]
                if key in self._candles_cache_time:
                    del self._candles_cache_time[key]

        # Получаем свечи через API
        self.rate_limiter.wait("candles")

        end_time = datetime.now(MOSCOW_TZ)
        start_time = end_time - timedelta(days=days)

        candles = self.gateway.get_candles(figi, start_time, end_time, interval_minutes)

        result = [(c['close'], c['volume']) for c in candles]

        # Сохраняем в кэш
        self._candles_cache[cache_key] = result.copy()
        self._candles_cache_time[cache_key] = now

        return result

    def get_candles_fast(self, figi: str, interval_seconds: int = 5, days: int = 1) -> List[Tuple[float, float]]:
        """Получение быстрых свечей (секундные интервалы)"""
        # Ограничиваем дни для быстрых свечей
        days = min(days, 1)

        self.rate_limiter.wait("candles")

        end_time = datetime.now(MOSCOW_TZ)
        start_time = end_time - timedelta(days=days)

        # Для секундных интервалов используем стандартный метод
        # с интервалом 1 минута
        candles = self.gateway.get_candles(figi, start_time, end_time, 1)

        return [(c['close'], c['volume']) for c in candles]

    # ==================== СПИСКИ ====================

    def get_all_shares(self, limit: int = 1000) -> List[Dict[str, Any]]:
        """Получение всех акций с кэшированием"""
        now = time.time()
        if self._shares_cache is not None:
            if (now - self._shares_cache_time) < self._shares_cache_ttl:
                return self._shares_cache[:limit] if limit else self._shares_cache

        self.rate_limiter.wait("shares")

        result = self.gateway.get_all_shares(limit)

        # Сохраняем в кэш
        self._shares_cache = result
        self._shares_cache_time = now

        info(f"📊 Загружено {len(result)} акций")
        return result

    # ==================== ПОЗИЦИИ ====================

    def get_positions(self) -> List[Dict[str, Any]]:
        """Получение позиций"""
        self.rate_limiter.wait("margin")
        return self.gateway.get_positions()

    # ==================== ТОРГОВЫЙ СТАТУС ====================

    def get_trading_status(self, figi: str) -> dict:
        """Получение торгового статуса"""
        self.rate_limiter.wait("trading_status")

        try:
            status = self.gateway.get_trading_status(figi)
            return {
                'status': status.get('status', 'UNKNOWN'),
                'api_trade_available': status.get('api_trade_available', False),
                'market_order_available': status.get('market_order_available', False),
                'limit_order_available': status.get('limit_order_available', False),
                'blocked': not status.get('api_trade_available', False),
                'trading_status': status.get('trading_status', 0),
                'reason': 'OK' if status.get('api_trade_available') else 'API торговля недоступна'
            }
        except Exception as e:
            debug(f"Ошибка получения торгового статуса для {figi}: {e}")
            return {
                'status': 'ERROR',
                'api_trade_available': False,
                'market_order_available': False,
                'limit_order_available': False,
                'blocked': True,
                'trading_status': 0,
                'reason': str(e)
            }

    # ==================== БАЛАНС И МАРЖА ====================

    def get_available_funds(self) -> Tuple[float, float, float]:
        """Получение доступных средств"""
        now = time.time()
        if self._balance_cache is not None:
            if now - self._balance_cache_time < 5:
                return self._balance_cache

        self.rate_limiter.wait("margin")

        try:
            margin = self.gateway.get_margin_attributes()
            total = margin.get('liquid_portfolio', 0)
            starting = margin.get('starting_margin', 0)
            free = max(0.0, total - starting)

            result = (free, total, 0.0)
            self._balance_cache = result
            self._balance_cache_time = now
            return result

        except Exception:
            if self._balance_cache is not None:
                return self._balance_cache

            error("❌ НЕ УДАЛОСЬ ПОЛУЧИТЬ БАЛАНС!")
            return (0.0, 0.0, 0.0)

    def get_margin_info(self) -> Dict[str, float]:
        """Получение информации о марже с кэшированием"""
        now = time.time()

        # Проверяем ошибки
        if self._margin_error_time is not None:
            if now - self._margin_error_time < 30:
                if self._margin_cache is not None:
                    debug(f"📦 Используем кэш маржи (ошибка {now - self._margin_error_time:.0f}с назад)")
                    return self._margin_cache.copy()

        # Проверяем кэш
        if self._margin_cache is not None:
            if (now - self._margin_cache_time) < self._margin_cache_ttl:
                return self._margin_cache.copy()

        self.rate_limiter.wait("margin")

        try:
            margin = self.gateway.get_margin_attributes()

            result = {
                'liquid_portfolio': margin.get('liquid_portfolio', 0),
                'starting_margin': margin.get('starting_margin', 0),
                'minimal_margin': margin.get('minimal_margin', 0),
                'available_margin': max(0.0, margin.get('liquid_portfolio', 0) - margin.get('starting_margin', 0)),
                'used_margin': margin.get('starting_margin', 0),
                'margin_rate': (margin.get('starting_margin', 0) / margin.get('liquid_portfolio', 1) * 100)
                if margin.get('liquid_portfolio', 0) > 0 else 0
            }

            self._margin_cache = result.copy()
            self._margin_cache_time = now
            self._margin_error_time = None

            return result

        except Exception as e:
            error_msg = str(e)
            if "RESOURCE_EXHAUSTED" in error_msg:
                warning(f"⏳ API перегружен (RESOURCE_EXHAUSTED), используем кэш")
                self._margin_error_time = time.time()
                if self._margin_cache is not None:
                    return self._margin_cache.copy()
            else:
                debug(f"Ошибка получения маржи: {e}")

        return {}

    def check_margin_trading_allowed(self) -> Tuple[bool, str]:
        """Проверка доступности маржинальной торговли"""
        try:
            margin = self.get_margin_info()
            if margin:
                return True, "OK"
            return False, "Маржинальная торговля не включена"
        except Exception as e:
            error_msg = str(e)
            if "50002" in error_msg:
                return False, "Маржинальная торговля не включена. Включите в настройках счёта"
            if "50020" in error_msg:
                return False, "Маржинальная торговля требует статуса квалифицированного инвестора"
            return False, f"Ошибка: {error_msg[:50]}"

    # ==================== МАКСИМАЛЬНОЕ КОЛИЧЕСТВО ====================

    def get_max_lots(self, figi: str, direction: str, price: float = None) -> int:
        """Получение максимального количества лотов"""
        try:
            self.rate_limiter.wait("order")

            max_lots = self.gateway.get_max_lots(figi, price)

            if direction == "BUY":
                return max_lots.get('buy_max_lots', 0)
            else:
                return max_lots.get('sell_max_lots', 0)

        except Exception as e:
            ticker = self.get_ticker_by_figi(figi) or figi[:8]
            warning(f"⚠️ Ошибка получения max lots для {ticker}: {e}")
            return 0

    # ==================== ТИКЕРЫ И FIGI ====================

    def get_ticker_by_figi(self, figi: str) -> Optional[str]:
        """Получение тикера по FIGI"""
        if figi in self._figi_to_ticker_cache:
            return self._figi_to_ticker_cache[figi]

        # Ищем в кэше акций
        all_shares = self.get_all_shares(limit=500)
        for stock in all_shares:
            if stock.get('figi') == figi:
                ticker = stock.get('ticker')
                if ticker:
                    self._figi_to_ticker_cache[figi] = ticker
                    self._ticker_cache[ticker] = figi
                    return ticker

        return None

    def get_figi_by_ticker(self, ticker: str) -> Optional[str]:
        """Получение FIGI по тикеру"""
        ticker_upper = ticker.upper()

        if ticker_upper in self._ticker_cache:
            return self._ticker_cache[ticker_upper]

        all_shares = self.get_all_shares(limit=500)
        for stock in all_shares:
            if stock.get('ticker') == ticker_upper:
                figi = stock.get('figi')
                if figi:
                    self._ticker_cache[ticker_upper] = figi
                    self._figi_to_ticker_cache[figi] = ticker_upper
                    return figi

        return None

    # ==================== ПРОВЕРКИ ====================

    def is_instrument_tradable(self, figi: str) -> Tuple[bool, str]:
        """Проверка, доступен ли инструмент для торговли"""
        try:
            status = self.get_trading_status(figi)

            if not status:
                return False, "Не удалось получить статус"

            if not status.get('api_trade_available', False):
                return False, "API торговля недоступна"

            trading_status = status.get('trading_status', 0)

            # Разрешенные статусы: NORMAL_TRADING (5), DEALER_NORMAL_TRADING (14), CLOSING_AUCTION (13)
            if trading_status not in [5, 13, 14]:
                return False, f"Торги приостановлены (статус {trading_status})"

            return True, "OK"

        except Exception as e:
            return False, str(e)[:50]

    def can_place_stop_orders(self, figi: str) -> Tuple[bool, str]:
        """Проверка, можно ли разместить стоп-приказ"""
        try:
            status = self.get_trading_status(figi)
            if not status:
                return False, "Не удалось получить статус торгов"

            if not status.get('api_trade_available', False):
                return False, "API торговля недоступна"

            if not status.get('market_order_available', False):
                return False, "Рыночные заявки недоступны для стоп-приказов"

            margin_info = self.get_margin_info()
            if margin_info and margin_info.get('margin_rate', 0) > 90:
                return False, f"Высокая маржа ({margin_info.get('margin_rate', 0):.1f}%)"

            available, total, _ = self.get_available_funds()
            if available < 100:
                return False, f"Недостаточно средств ({available:.2f}₽)"

            return True, "OK"

        except Exception as e:
            return False, f"Ошибка: {str(e)[:50]}"

    # ==================== ОПЕРАЦИИ ====================

    def get_operations_by_cursor(self, from_date=None, to_date=None, cursor=None, limit=100):
        """Получение операций с курсором"""
        from datetime import datetime, timedelta

        if from_date is None:
            from_date = datetime.now() - timedelta(days=30)
        if to_date is None:
            to_date = datetime.now()

        return self.gateway.get_operations_by_cursor(from_date, to_date, cursor, limit)

    # ==================== ОЧИСТКА КЭША ====================

    def clear_cache(self):
        """Очистка всех кэшей"""
        self._candles_cache.clear()
        self._candles_cache_time.clear()
        self._ticker_cache.clear()
        self._figi_to_ticker_cache.clear()
        self._shares_cache = None
        self._balance_cache = None
        self._margin_cache = None