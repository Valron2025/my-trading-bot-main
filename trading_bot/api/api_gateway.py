# trading_bot/api/api_gateway.py
"""Сырой клиент к T-Invest API (только вызовы)"""

from contextlib import contextmanager
from typing import Optional, List, Dict, Any
from decimal import Decimal
from datetime import datetime

from t_tech.invest import (
    Client,
    CandleInterval,
    OrderType,
    OrderDirection,
    StopOrderType,
    StopOrderExpirationType,
)
from t_tech.invest.utils import quotation_to_decimal, decimal_to_quotation
from t_tech.invest.services import Services
from t_tech.invest.schemas import CurrencyTransferRequest, PayInRequest

from trading_bot.config import config


class APIGateway:
    """
    Сырой клиент к T-Invest API.
    Только прямые вызовы API, без бизнес-логики.
    """

    def __init__(self, token: Optional[str] = None):
        self.token = token or config.tbank_token
        if not self.token:
            import os
            self.token = os.getenv("TBANK_TOKEN")

        self._account_id: Optional[str] = None
        self._services_cache = None  # Кэш для сервисов

    def _get_services(self, client: Client) -> Services:
        """Получение сервисов из клиента"""
        if self._services_cache is None:
            # Используем self.token, а не client.token
            self._services_cache = Services(client._channel, self.token)
        return self._services_cache

    @property
    def account_id(self) -> str:
        """Получение ID счета"""
        if self._account_id is None:
            import os
            from dotenv import load_dotenv
            load_dotenv()

            env_account_id = os.getenv("TBANK_ACCOUNT_ID")
            if env_account_id:
                self._account_id = env_account_id
                return self._account_id

            with Client(self.token) as client:
                services = self._get_services(client)
                accounts = services.users.get_accounts()
                if not accounts.accounts:
                    raise Exception("Нет доступных брокерских счетов")
                self._account_id = accounts.accounts[0].id

        return self._account_id

    @contextmanager
    def client(self):
        """Контекстный менеджер для клиента"""
        client = None
        try:
            client = Client(self.token)
            # Создаем сервисы один раз
            services = self._get_services(client)
            yield client, services
        finally:
            if client:
                try:
                    if hasattr(client, 'close'):
                        client.close()
                except Exception:
                    pass

    # ==================== ЗАЯВКИ ====================

    def post_order(
            self,
            figi: str,
            quantity: int,
            direction: str,
            price: Optional[float] = None,
            order_type: str = "MARKET",
            confirm_margin: bool = False
    ) -> Optional[Dict[str, Any]]:
        """Отправка заявки (сырой вызов)"""
        dir_map = {
            "BUY": OrderDirection.ORDER_DIRECTION_BUY,
            "SELL": OrderDirection.ORDER_DIRECTION_SELL
        }

        order_type_map = {
            "MARKET": OrderType.ORDER_TYPE_MARKET,
            "LIMIT": OrderType.ORDER_TYPE_LIMIT,
        }

        with self.client() as (client, services):
            kwargs = {
                "figi": figi,
                "quantity": quantity,
                "direction": dir_map[direction],
                "account_id": self.account_id,
                "order_type": order_type_map[order_type],
                "order_id": "",
                "confirm_margin_trade": confirm_margin
            }

            if price is not None and order_type == "LIMIT":
                kwargs["price"] = decimal_to_quotation(Decimal(str(price)))

            order = services.orders.post_order(**kwargs)

            if order and order.order_id:
                return {
                    'order_id': order.order_id,
                    'executed_lots': getattr(order, 'executed_lots', 0),  # ← безопасное получение
                    'lots_requested': getattr(order, 'lots_requested', 0),
                }
            return None

    def cancel_order(self, order_id: str) -> bool:
        """Отмена заявки"""
        with self.client() as (client, services):
            services.orders.cancel_order(
                account_id=self.account_id,
                order_id=order_id
            )
            return True

    def get_orders(self) -> List[Dict[str, Any]]:
        """Получение активных заявок"""
        with self.client() as (client, services):
            orders = services.orders.get_orders(account_id=self.account_id)
            result = []
            for order in orders.orders:
                result.append({
                    'order_id': order.order_id,
                    'figi': order.figi,
                    'direction': "BUY" if order.direction == 1 else "SELL",
                    'price': float(quotation_to_decimal(order.price)) if order.price else 0,
                    'quantity': order.lots_requested,
                    'executed_quantity': order.executed_lots,
                    'status': str(order.order_state),
                })
            return result

    # ==================== СТОП-ПРИКАЗЫ ====================

    def post_stop_order(
            self,
            figi: str,
            quantity: int,
            stop_price: float,
            direction: str,
            confirm_margin: bool = True
    ) -> Optional[Dict[str, Any]]:
        """Установка стоп-приказа"""
        dir_map = {
            "BUY": OrderDirection.ORDER_DIRECTION_BUY,
            "SELL": OrderDirection.ORDER_DIRECTION_SELL
        }

        with self.client() as (client, services):
            order = services.stop_orders.post_stop_order(
                figi=figi,
                quantity=quantity,
                price=None,
                stop_price=decimal_to_quotation(Decimal(str(stop_price))),
                direction=dir_map[direction],
                account_id=self.account_id,
                stop_order_type=2,  # STOP_MARKET
                expiration_type=StopOrderExpirationType.STOP_ORDER_EXPIRATION_TYPE_GOOD_TILL_CANCEL,
                order_id="",
                confirm_margin_trade=confirm_margin
            )

            if order and order.stop_order_id:
                return {
                    'stop_order_id': order.stop_order_id,
                }
            return None

    def cancel_stop_order(self, stop_order_id: str) -> bool:
        """Отмена стоп-приказа"""
        with self.client() as (client, services):
            services.stop_orders.cancel_stop_order(
                account_id=self.account_id,
                stop_order_id=stop_order_id
            )
            return True

    def get_stop_orders(self) -> List[Dict[str, Any]]:
        """Получение активных стоп-приказов"""
        with self.client() as (client, services):
            orders = services.stop_orders.get_stop_orders(account_id=self.account_id)
            result = []
            for order in orders.stop_orders:
                result.append({
                    'stop_order_id': order.stop_order_id,
                    'figi': order.figi,
                    'direction': order.direction,
                    'stop_price': float(quotation_to_decimal(order.stop_price)) if order.stop_price else 0,
                })
            return result

    # ==================== ДАННЫЕ ====================

    def get_candles(
            self,
            figi: str,
            from_date,
            to_date,
            interval: int = 5
    ) -> List[Dict[str, Any]]:
        """Получение свечей"""
        interval_map = {
            1: CandleInterval.CANDLE_INTERVAL_1_MIN,
            5: CandleInterval.CANDLE_INTERVAL_5_MIN,
            15: CandleInterval.CANDLE_INTERVAL_15_MIN,
            60: CandleInterval.CANDLE_INTERVAL_HOUR,
            1440: CandleInterval.CANDLE_INTERVAL_DAY,
        }

        with self.client() as (client, services):
            candles = services.market_data.get_candles(
                instrument_id=figi,
                from_=from_date,
                to=to_date,
                interval=interval_map.get(interval, CandleInterval.CANDLE_INTERVAL_5_MIN)
            )

            return [{
                'open': float(quotation_to_decimal(c.open)),
                'high': float(quotation_to_decimal(c.high)),
                'low': float(quotation_to_decimal(c.low)),
                'close': float(quotation_to_decimal(c.close)),
                'volume': float(c.volume),
                'time': c.time,
            } for c in candles.candles]

    def get_current_price(self, figi: str) -> Optional[float]:
        """Получение текущей цены"""
        with self.client() as (client, services):
            try:
                last_prices = services.market_data.get_last_prices(figi=[figi])
                if last_prices and last_prices.last_prices:
                    return float(quotation_to_decimal(last_prices.last_prices[0].price))
            except Exception:
                pass
            return None

    def get_trading_status(self, figi: str) -> Dict[str, Any]:
        """Получение торгового статуса"""
        with self.client() as (client, services):
            status = services.market_data.get_trading_status(instrument_id=figi)
            return {
                'status': str(status.trading_status) if hasattr(status, 'trading_status') else 'UNKNOWN',
                'api_trade_available': status.api_trade_available_flag,
                'market_order_available': status.market_order_available_flag,
                'limit_order_available': status.limit_order_available_flag,
                'trading_status': status.trading_status if hasattr(status, 'trading_status') else 0,
            }

    def get_margin_attributes(self) -> Dict[str, float]:
        """Получение маржинальных атрибутов"""
        with self.client() as (client, services):
            margin = services.users.get_margin_attributes(account_id=self.account_id)
            return {
                'liquid_portfolio': float(quotation_to_decimal(margin.liquid_portfolio)),
                'starting_margin': float(quotation_to_decimal(margin.starting_margin)),
                'minimal_margin': float(quotation_to_decimal(margin.minimal_margin)),
            }

    def get_positions(self) -> List[Dict[str, Any]]:
        """Получение позиций"""
        with self.client() as (client, services):
            portfolio = services.operations.get_portfolio(account_id=self.account_id)
            positions = []
            for pos in portfolio.positions:
                if pos.figi != "RUB000UTSTOM" and pos.quantity.units != 0:
                    positions.append({
                        'figi': pos.figi,
                        'quantity': pos.quantity.units,
                        'avg_price': float(quotation_to_decimal(pos.average_position_price)),
                    })
            return positions

    def get_all_shares(self, limit: int = 1000) -> List[Dict[str, Any]]:
        """Получение всех акций"""
        with self.client() as (client, services):
            response = services.instruments.shares()
            result = []
            for stock in response.instruments:
                if stock.currency == "rub":
                    result.append({
                        'figi': stock.figi,
                        'ticker': stock.ticker,
                        'name': stock.name,
                        'lot': stock.lot,
                        'currency': stock.currency,
                        'api_trade_available': stock.api_trade_available_flag,
                    })
                    if len(result) >= limit:
                        break
            return result

    def get_instrument_by_figi(self, figi: str) -> Optional[Dict[str, Any]]:
        """Получение информации об инструменте по FIGI"""
        with self.client() as (client, services):
            try:
                response = services.instruments.share_by(figi=figi)
                if response and hasattr(response, 'instrument'):
                    inst = response.instrument
                    return {
                        'figi': inst.figi,
                        'ticker': inst.ticker,
                        'name': inst.name,
                        'lot': inst.lot,
                        'currency': inst.currency,
                        'min_price_increment': float(inst.min_price_increment) if hasattr(inst,
                                                                                          'min_price_increment') else 0.01,
                    }
            except Exception:
                pass
            return None

    def get_max_lots(self, figi: str, price: Optional[float] = None) -> Dict[str, int]:
        """Получение максимального количества лотов"""
        with self.client() as (client, services):
            kwargs = {
                "account_id": self.account_id,
                "instrument_id": figi,
            }
            if price is not None:
                kwargs["price"] = decimal_to_quotation(Decimal(str(price)))

            response = services.orders.get_max_lots(**kwargs)
            return {
                'buy_max_lots': response.buy_limits.buy_max_lots if hasattr(response, 'buy_limits') else 0,
                'sell_max_lots': response.sell_limits.sell_max_lots if hasattr(response, 'sell_limits') else 0,
            }

    def get_order_price(
            self,
            figi: str,
            direction: str,
            quantity: int,
            price: float
    ) -> Dict[str, Any]:
        """Расчет стоимости заявки"""
        dir_map = {
            "BUY": OrderDirection.ORDER_DIRECTION_BUY,
            "SELL": OrderDirection.ORDER_DIRECTION_SELL
        }

        with self.client() as (client, services):
            response = services.orders.get_order_price(
                account_id=self.account_id,
                instrument_id=figi,
                direction=dir_map[direction],
                quantity=quantity,
                price=decimal_to_quotation(Decimal(str(price)))
            )
            return {
                'total_amount': float(quotation_to_decimal(response.total_order_amount)),
                'initial_amount': float(quotation_to_decimal(response.initial_order_amount)),
                'commission': float(quotation_to_decimal(response.executed_commission)),
                'lots_requested': response.lots_requested,
            }

    # ==================== ПОЛЬЗОВАТЕЛЬ ====================

    def get_user_info(self) -> Dict[str, Any]:
        """Информация о пользователе"""
        with self.client() as (client, services):
            info = services.users.get_info()
            return {
                'qual_status': info.qual_status if hasattr(info, 'qual_status') else False,
                'tariff': info.tariff if hasattr(info, 'tariff') else 'unknown',
            }