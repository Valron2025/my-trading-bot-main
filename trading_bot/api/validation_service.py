# trading_bot/api/validation_service.py
"""Сервис для валидации заявок"""

from typing import Tuple, Dict, Any, Optional

from trading_bot.api.api_gateway import APIGateway
from trading_bot.api.price_rounder import PriceRounder
from trading_bot.logger import info, warning


class ValidationService:
    """Валидация заявок перед отправкой"""

    def __init__(self, gateway: APIGateway, price_rounder: PriceRounder):
        self.gateway = gateway
        self.price_rounder = price_rounder

    def validate_order(
            self,
            figi: str,
            quantity: int,
            direction: str,
            price: Optional[float] = None
    ) -> Tuple[bool, str, Dict]:
        """
        Валидация заявки перед отправкой

        Args:
            figi: FIGI инструмента
            quantity: Количество
            direction: "BUY" или "SELL"
            price: Цена (опционально)

        Returns:
            Tuple[bool, str, Dict]: (валидна, причина, дополнительная информация)
        """
        additional_info = {}

        # 1. Проверка количества
        if quantity <= 0:
            return False, f"Количество {quantity} <= 0", additional_info

        # 2. Проверка максимального количества
        max_lots = self.gateway.get_max_lots(figi, price)
        buy_max = max_lots.get('buy_max_lots', 0)
        sell_max = max_lots.get('sell_max_lots', 0)

        max_allowed = buy_max if direction == "BUY" else sell_max

        if max_allowed > 0 and quantity > max_allowed:
            return False, f"Превышен лимит: {quantity} > {max_allowed} лотов", additional_info

        additional_info['max_lots'] = max_allowed

        # 3. Проверка цены (для лимитных заявок)
        if price is not None:
            if price <= 0:
                return False, f"Цена {price} <= 0", additional_info

            # Проверка кратности шагу
            step = self.price_rounder.get_min_price_increment(figi)
            if step > 0:
                remainder = price % step
                if remainder > 0.0001:
                    suggested = self.price_rounder.round_price(figi, price)
                    return False, f"Цена не кратна шагу {step}, предлагается {suggested:.4f}", additional_info

        # 4. Проверка торгового статуса
        status = self.gateway.get_trading_status(figi)
        if not status.get('api_trade_available', False):
            return False, "API торговля недоступна", additional_info

        # 5. Проверка доступности операций
        if direction == "BUY":
            # Для покупки проверяем, доступны ли рыночные или лимитные заявки
            if not status.get('market_order_available', False) and not status.get('limit_order_available', False):
                return False, "Покупка недоступна (нет рыночных и лимитных заявок)", additional_info
        else:  # SELL
            # Для продажи проверяем, есть ли позиция для закрытия
            if not self._has_position(figi):
                # Если нет позиции, проверяем маржинальную торговлю
                margin_allowed, reason = self._check_margin_trading()
                if not margin_allowed:
                    return False, f"Маржинальная торговля недоступна: {reason}", additional_info

        info(f"✅ Заявка прошла валидацию")
        return True, "OK", additional_info

    def _has_position(self, figi: str) -> bool:
        """Проверка наличия позиции по инструменту"""
        try:
            positions = self.gateway.get_positions()
            for pos in positions:
                if pos.get('figi') == figi and pos.get('quantity', 0) > 0:
                    return True
            return False
        except Exception:
            return False

    def _check_margin_trading(self) -> Tuple[bool, str]:
        """Проверка доступности маржинальной торговли"""
        try:
            margin = self.gateway.get_margin_attributes()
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