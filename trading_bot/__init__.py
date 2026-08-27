# trading_bot/__init__.py
"""Trading Bot Package"""

from .config import config

# ✅ ИМПОРТИРУЕМ НОВЫЕ ИМЕНА
from .logger import (
    get_logger,
    debug, info, success, warning, error, critical, exception,
    trade_open, trade_close, trade_signal,
    balance, capital, margin, drawdown,
    startup, shutdown, config as log_config,
    cache, api, protection, stop_loss, take_profit,
    sep, header, section,
    get_logger_stats,
    Colors, Emoji, TradingLogger,
)

# ✅ АЛИАСЫ ДЛЯ СТАРЫХ ИМЁН (совместимость)
trade = trade_open          # Для совместимости со старым кодом
trade_profit = trade_close  # Для совместимости
bomb = TradingLogger()      # Для совместимости

def create_bot():
    """Создаёт экземпляр бота"""
    from .bot import TradingBot
    return TradingBot()

__all__ = [
    'TradingBot',
    'create_bot',
    'config',
    'bomb',
    'get_logger',
    # Новые имена
    'debug', 'info', 'success', 'warning', 'error', 'critical', 'exception',
    'trade_open', 'trade_close', 'trade_signal',
    'balance', 'capital', 'margin', 'drawdown',
    'startup', 'shutdown', 'log_config', 'cache', 'api',
    'protection', 'stop_loss', 'take_profit',
    'sep', 'header', 'section',
    'get_logger_stats',
    'Colors', 'Emoji', 'TradingLogger',
    # Алиасы
    'trade', 'trade_profit',
]