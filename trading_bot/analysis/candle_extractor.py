from trading_bot.logger import get_logger

# trading_bot/analysis/candle_extractor.py
from typing import Any

from .candle_parsers import candle_parser_factory

# ✅ ИСПРАВЛЕНО


# log = get_logger(__name__)


class CandleExtractor:
    """Извлекает OHLC данные из свечей разных форматов."""

    @staticmethod
    def extract(
        candles: list[Any], prices: list[float]
    ) -> tuple[list[float], list[float], list[float], list[float]]:
        """Извлекает high, low, close, open из свечей."""
        if not candles:
            return prices, prices, prices, prices

        high, low, close, opens = [], [], [], []

        for i, candle in enumerate(candles):
            h, l, c, o = candle_parser_factory.parse_candle(candle, prices, i)
            high.append(h)
            low.append(l)
            close.append(c)
            opens.append(o)

        return high, low, close, opens

    @staticmethod
    def extract_closes(candles: list[Any]) -> list[float]:
        """Извлекает только цены закрытия."""
        closes = []
        for c in candles[-30:]:
            try:
                if isinstance(c, (list, tuple)):
                    closes.append(c[0] if len(c) > 0 else 0)
                elif isinstance(c, dict):
                    closes.append(c.get("close", 0))
                elif hasattr(c, "close"):
                    closes.append(c.close)
                else:
                    closes.append(0)
            except Exception:
                closes.append(0)
        return closes

    @staticmethod
    def extract_prices(candles: list[Any]) -> list[float]:
        """Извлекает цены из свечей (универсальный метод)."""
        prices = []
        for c in candles:
            try:
                if isinstance(c, (list, tuple)):
                    prices.append(c[0] if len(c) > 0 else 0)
                elif isinstance(c, dict):
                    prices.append(c.get("close", 0))
                elif hasattr(c, "close"):
                    prices.append(c.close)
                else:
                    prices.append(0)
            except Exception:
                prices.append(0)
        return prices


# Глобальный экземпляр
candle_extractor = CandleExtractor()
