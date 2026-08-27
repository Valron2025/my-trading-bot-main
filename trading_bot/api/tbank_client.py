# trading_bot/api/tbank_client.py
"""Клиент для работы с T-Bank API (фасад)"""

from typing import List, Optional, Tuple, Dict, Any
from datetime import datetime, timedelta, timezone

from trading_bot.api.api_gateway import APIGateway
from trading_bot.api.price_rounder import PriceRounder
from trading_bot.api.rate_limiter import RateLimiter
from trading_bot.api.order_executor import OrderExecutor
from trading_bot.api.data_fetcher import DataFetcher
from trading_bot.api.validation_service import ValidationService
from trading_bot.api.order_emulator import OrderEmulator

from trading_bot.logger import debug

MOSCOW_TZ = timezone(timedelta(hours=3))


class TBankClient:
    """
    Клиент для работы с T-Bank API (фасад)

    Делегирует задачи специализированным сервисам:
    - APIGateway: сырые вызовы API
    - PriceRounder: округление цен
    - RateLimiter: rate limiting
    - OrderExecutor: отправка заявок
    - DataFetcher: получение данных
    - ValidationService: валидация
    - OrderEmulator: эмуляция для 30240
    """

    def __init__(self):
        # Инициализация сервисов
        self.gateway = APIGateway()
        self.rate_limiter = RateLimiter()
        self.price_rounder = PriceRounder(self.gateway)
        self.data_fetcher = DataFetcher(self.gateway, self.rate_limiter)
        self.validation_service = ValidationService(self.gateway, self.price_rounder)
        self.order_emulator = OrderEmulator()
        self.order_executor = OrderExecutor(
            gateway=self.gateway,
            rate_limiter=self.rate_limiter,
            price_rounder=self.price_rounder,
            validation_service=self.validation_service,
            order_emulator=self.order_emulator,
            data_fetcher=self.data_fetcher,
        )

        # Кэши для обратной совместимости
        self._ticker_cache = {}
        self._figi_to_ticker_cache = {}

    # ==================== СВОЙСТВА ====================

    @property
    def account_id(self) -> str:
        return self.gateway.account_id
    
    def get_lot(self, figi: str) -> int:
        """Получение лота для инструмента"""
        try:
            all_shares = self.get_all_shares(limit=500)
            for stock in all_shares:
                if stock.get('figi') == figi:
                    return stock.get('lot', 1)
        except Exception:
            pass
        return 1

    # ==================== ТОРГОВЫЕ МЕТОДЫ ====================

    def buy(self, figi: str, quantity: int, use_market: bool = None, is_close: bool = False) -> bool:
        """Покупка с параметром is_close"""
        return self.order_executor.buy(figi, quantity, use_market, is_close)


    def sell(self, figi: str, quantity: int, use_market: bool = None, is_close: bool = False) -> bool:
        """Продажа с параметром is_close"""
        return self.order_executor.sell(figi, quantity, use_market, is_close)

    def sell_short(self, figi: str, quantity: int) -> bool:
        return self.order_executor.sell_short(figi, quantity)

    def place_limit_order(self, figi: str, quantity: int, direction: str, target_price: float) -> bool:
        return self.order_executor.place_limit_order(figi, quantity, direction, target_price)

    def place_pending_order(self, figi: str, quantity: int, direction: str, target_price: float,
                            expiry_hours: int = 24) -> bool:
        return self.order_executor.place_pending_order(figi, quantity, direction, target_price, expiry_hours)

    def cancel_order(self, order_id: str) -> bool:
        return self.gateway.cancel_order(order_id)

    def get_active_orders(self) -> List[Dict[str, Any]]:
        orders = self.gateway.get_orders()
        # Добавляем тикеры для обратной совместимости
        for order in orders:
            order['ticker'] = self._get_ticker_by_figi(order.get('figi')) or order.get('figi', '')[:8]
        return orders

    # ==================== СТОП-ПРИКАЗЫ ====================

    def place_stop_loss_order(self, figi: str, quantity: int, stop_price: float, side: str) -> bool:
        return self.order_executor.place_stop_loss_order(figi, quantity, stop_price, side)

    def place_take_profit_order(self, figi: str, quantity: int, take_profit_price: float, side: str) -> bool:
        return self.order_executor.place_take_profit_order(figi, quantity, take_profit_price, side)

    def get_stop_orders(self) -> List[Dict[str, Any]]:
        return self.gateway.get_stop_orders()

    def cancel_stop_order(self, stop_order_id: str) -> bool:
        return self.gateway.cancel_stop_order(stop_order_id)

    # ==================== ДАННЫЕ ====================

    def get_current_price(self, figi: str) -> Optional[float]:
        return self.data_fetcher.get_current_price(figi)

    def get_candles(self, figi: str, days: int = 5, interval_minutes: int = 5) -> List[Tuple[float, float]]:
        return self.data_fetcher.get_candles(figi, days, interval_minutes)

    def get_candles_fast(self, figi: str, interval_seconds: int = 5, days: int = 1) -> List[Tuple[float, float]]:
        return self.data_fetcher.get_candles_fast(figi, interval_seconds, days)

    def get_all_shares(self, limit: int = 1000) -> List[Dict[str, Any]]:
        return self.data_fetcher.get_all_shares(limit)

    def get_positions(self) -> List[Dict[str, Any]]:
        return self.data_fetcher.get_positions()

    def get_trading_status(self, figi: str) -> dict:
        return self.data_fetcher.get_trading_status(figi)

    def get_available_funds(self) -> Tuple[float, float, float]:
        return self.data_fetcher.get_available_funds()

    def get_margin_info(self) -> Dict[str, float]:
        return self.data_fetcher.get_margin_info()

    def get_max_lots(self, figi: str, direction: str, price: float = None) -> int:
        return self.data_fetcher.get_max_lots(figi, direction, price)

    def get_order_price(self, figi: str, direction: str, quantity: int, price: float) -> Dict[str, Any]:
        return self.gateway.get_order_price(figi, direction, quantity, price)

    # ==================== ВАЛИДАЦИЯ ====================

    def validate_order_before_send(self, figi: str, quantity: int, direction: str, price: float = None) -> Tuple[bool, str, Dict]:
        return self.validation_service.validate_order(figi, quantity, direction, price)

    def is_instrument_tradable(self, figi: str) -> Tuple[bool, str]:
        return self.data_fetcher.is_instrument_tradable(figi)

    def can_place_stop_orders(self, figi: str) -> Tuple[bool, str]:
        return self.data_fetcher.can_place_stop_orders(figi)

    # ==================== ВСПОМОГАТЕЛЬНЫЕ ====================

    def _get_ticker_by_figi(self, figi: str) -> Optional[str]:
        """Получение тикера по FIGI (с кэшированием)"""
        if figi in self._figi_to_ticker_cache:
            return self._figi_to_ticker_cache[figi]

        # Пробуем через data_fetcher
        ticker = self.data_fetcher.get_ticker_by_figi(figi)
        if ticker:
            self._figi_to_ticker_cache[figi] = ticker
            self._ticker_cache[ticker] = figi
            return ticker

        return None

    def _get_figi_by_ticker(self, ticker: str) -> Optional[str]:
        """Получение FIGI по тикеру (с кэшированием)"""
        ticker_upper = ticker.upper()
        if ticker_upper in self._ticker_cache:
            return self._ticker_cache[ticker_upper]

        figi = self.data_fetcher.get_figi_by_ticker(ticker_upper)
        if figi:
            self._ticker_cache[ticker_upper] = figi
            self._figi_to_ticker_cache[figi] = ticker_upper
            return figi

        return None

    def is_confirmation_required(self, figi: str) -> bool:
        """Проверка, требует ли инструмент подтверждения"""
        return self.order_executor.is_confirmation_required(figi)

    def get_recommended_order_type(self, figi: str, score: int = 0) -> Tuple[str, str]:
        return self.order_executor.get_recommended_order_type(figi, score)

    # ==================== ЭМУЛЯЦИЯ ====================

    def emulate_order(self, figi: str, quantity: int, direction: str, price: float) -> bool:
        return self.order_emulator.emulate(figi, quantity, direction, price)

    # ==================== ПОЛЬЗОВАТЕЛЬ ====================

    def get_user_info(self) -> Tuple[bool, str]:
        info = self.gateway.get_user_info()
        return info.get('qual_status', False), info.get('tariff', 'unknown')

    def check_qual_status(self) -> Tuple[bool, str]:
        return self.get_user_info()

    def get_user_tariff(self) -> Tuple[str, float]:
        _, tariff = self.get_user_info()
        if "trader" in tariff.lower():
            return "Трейдер", 0.0005
        elif "premium" in tariff.lower():
            return "Premium", 0.0004
        else:
            return "Стандарт", 0.003

    def check_margin_trading_allowed(self) -> Tuple[bool, str]:
        return self.data_fetcher.check_margin_trading_allowed()

    # ==================== ДОПОЛНИТЕЛЬНЫЕ МЕТОДЫ ====================

    def get_timeout_stats(self) -> Dict[str, Any]:
        return {
            'rate_limiter': self.rate_limiter.get_stats(),
            'cache_sizes': {
                'tickers': len(self._ticker_cache),
                'figi_to_ticker': len(self._figi_to_ticker_cache),
            }
        }

    def get_operations_by_cursor(self, from_date=None, to_date=None, cursor=None, limit=100):
        return self.data_fetcher.get_operations_by_cursor(from_date, to_date, cursor, limit)

    def supports_stop_orders(self, figi: str) -> bool:
        """
        Проверка, поддерживает ли инструмент стоп-приказы

        Args:
            figi: FIGI инструмента

        Returns:
            bool: True если поддерживает
        """
        try:
            # Проверяем доступность рынка
            can_trade, reason = self.is_instrument_tradable(figi)
            if not can_trade:
                return False

            # Проверяем статус торгов
            status = self.get_trading_status(figi)
            if not status:
                return False

            # Для стоп-приказов нужны рыночные или лимитные заявки
            market_available = status.get('market_order_available', False)
            limit_available = status.get('limit_order_available', False)

            return market_available or limit_available

        except Exception as e:
            debug(f"Ошибка проверки поддержки стоп-приказов для {figi}: {e}")
            return False

    def is_tradable_automatically(self, figi: str) -> Tuple[bool, str]:
        """
        Проверка, можно ли торговать инструментом автоматически

        Returns:
            (can_trade, reason)
        """
        try:
            status = self.get_trading_status(figi)
            if not status:
                return False, "Не удалось получить статус"

            if not status.get('api_trade_available', False):
                return False, "API торговля недоступна"

            trading_status = status.get('trading_status', 0)

            # Разрешенные статусы
            allowed_statuses = [5, 13, 14]  # NORMAL_TRADING, CLOSING_AUCTION, DEALER_NORMAL_TRADING
            if trading_status not in allowed_statuses:
                return False, f"Торги приостановлены (статус {trading_status})"

            return True, "OK"

        except Exception as e:
            return False, str(e)[:50]


# Единый экземпляр (для обратной совместимости)
tbank = TBankClient()