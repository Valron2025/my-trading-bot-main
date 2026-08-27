# trading_bot/logger.py
# -*- coding: utf-8 -*-
"""Профессиональный логгер для торгового бота"""

import logging
import sys
import traceback
from pathlib import Path
from typing import Optional, Dict, Any, List
from datetime import datetime, timezone, timedelta
import logging.handlers
from colorama import Fore, Back, Style, init
import gzip
import shutil
import json
from contextlib import contextmanager

# Инициализация colorama для Windows
init(autoreset=True)

# ========== ЧАСОВОЙ ПОЯС ==========
MOSCOW_TZ = timezone(timedelta(hours=3))


# ========== ЦВЕТА ==========
class Colors:
    """Цвета для консоли"""
    RESET = Style.RESET_ALL
    
    # Основные цвета
    BLACK = Fore.BLACK
    RED = Fore.RED
    GREEN = Fore.GREEN
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    MAGENTA = Fore.MAGENTA
    CYAN = Fore.CYAN
    WHITE = Fore.WHITE
    
    # Яркие цвета
    BRIGHT_RED = Fore.LIGHTRED_EX
    BRIGHT_GREEN = Fore.LIGHTGREEN_EX
    BRIGHT_YELLOW = Fore.LIGHTYELLOW_EX
    BRIGHT_BLUE = Fore.LIGHTBLUE_EX
    BRIGHT_MAGENTA = Fore.LIGHTMAGENTA_EX
    BRIGHT_CYAN = Fore.LIGHTCYAN_EX
    BRIGHT_WHITE = Fore.LIGHTWHITE_EX
    
    # Стили
    BOLD = Style.BRIGHT
    DIM = Style.DIM
    NORMAL = Style.NORMAL
    
    # Фоны
    BG_RED = Back.RED
    BG_GREEN = Back.GREEN
    BG_YELLOW = Back.YELLOW
    BG_BLUE = Back.BLUE
    BG_MAGENTA = Back.MAGENTA
    BG_CYAN = Back.CYAN
    BG_WHITE = Back.WHITE


# ========== ЭМОДЗИ ==========
class Emoji:
    """Эмодзи для разных ситуаций"""
    # Статусы
    START = "🚀"
    STOP = "🛑"
    SUCCESS = "✅"
    ERROR = "❌"
    WARNING = "⚠️"
    INFO = "ℹ️"
    DEBUG = "🔍"
    CRITICAL = "🔥"
    
    # Финансы
    MONEY = "💰"
    PROFIT = "💵"
    LOSS = "💸"
    CHART = "📊"
    TRADE = "💹"
    
    # Действия
    BUY = "🟢"
    SELL = "🔴"
    HOLD = "🟡"
    UP = "📈"
    DOWN = "📉"
    NEUTRAL = "➡️"
    
    # Время
    CLOCK = "⏰"
    CALENDAR = "📅"
    TIME = "⏱️"
    
    # Система
    GEAR = "⚙️"
    SAVE = "💾"
    LOAD = "📂"
    CLEANUP = "🧹"
    LOCK = "🔒"
    KEY = "🔑"
    BELL = "🔔"
    STAR = "⭐"
    BOLT = "⚡"
    
    # Компоненты
    ROBOT = "🤖"
    BRAIN = "🧠"
    AI = "🧠"
    ML = "🤖"
    
    # Сети
    NETWORK = "🌐"
    DATABASE = "🗄️"
    FOLDER = "📁"
    FILE = "📄"
    
    # Защита
    SHIELD = "🛡️"
    TARGET = "🎯"
    STOP_SIGN = "🛑"
    
    # Другое
    FIRE = "🔥"
    STAR2 = "⭐"
    ROCKET = "🚀"


# ========== УРОВНИ ЛОГИРОВАНИЯ С ЦВЕТАМИ ==========
LEVEL_COLORS = {
    logging.DEBUG: Colors.DIM,
    logging.INFO: Colors.CYAN,
    logging.WARNING: Colors.YELLOW,
    logging.ERROR: Colors.RED,
    logging.CRITICAL: Colors.BRIGHT_RED + Colors.BOLD + Colors.BG_RED,
}

LEVEL_EMOJIS = {
    logging.DEBUG: Emoji.DEBUG,
    logging.INFO: Emoji.INFO,
    logging.WARNING: Emoji.WARNING,
    logging.ERROR: Emoji.ERROR,
    logging.CRITICAL: Emoji.CRITICAL,
}


# ========== СЖИМАЮЩИЙ ОБРАБОТЧИК ==========
class CompressedRotatingHandler(logging.handlers.RotatingFileHandler):
    """Обработчик с автоматическим сжатием старых логов"""
    
    def doRollover(self):
        """Перекатывает и сжимает старые логи"""
        if self.stream:
            self.stream.close()
            self.stream = None
        
        if self.backupCount > 0:
            # Удаляем самый старый файл, если он есть
            for i in range(self.backupCount - 1, 0, -1):
                sfn = f"{self.baseFilename}.{i}"
                if Path(sfn).exists():
                    Path(sfn).unlink()
            
            # Перемещаем и сжимаем логи
            for i in range(self.backupCount - 1, 0, -1):
                sfn = f"{self.baseFilename}.{i}"
                ofn = f"{self.baseFilename}.{i + 1}"
                if Path(sfn).exists():
                    Path(sfn).rename(ofn)
            
            # Сжимаем текущий лог
            dfn = f"{self.baseFilename}.1"
            if Path(dfn).exists():
                # Если уже есть сжатая версия, удаляем
                gzfn = f"{dfn}.gz"
                if Path(gzfn).exists():
                    Path(gzfn).unlink()
                
                # Сжимаем
                with open(dfn, 'rb') as f_in:
                    with gzip.open(gzfn, 'wb') as f_out:
                        shutil.copyfileobj(f_in, f_out)
                Path(dfn).unlink()
        
        if not self.delay:
            self.stream = self._open()


# ========== ОСНОВНОЙ ЛОГГЕР ==========
class TradingLogger:
    """Профессиональный логгер для торгового бота"""
    
    _instance = None
    _initialized = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        
        # Инициализация метрик
        self._metrics = {
            'total_trades': 0,
            'winning_trades': 0,
            'losing_trades': 0,
            'total_pnl': 0.0,
            'max_profit': 0.0,
            'max_loss': 0.0,
            'trades_by_symbol': {},
            'daily_pnl': {}
        }
        
        self._setup_logger()
        self._start_time = datetime.now(MOSCOW_TZ)
        self._last_daily_reset = self._start_time.date()
    
    def _setup_logger(self):
        """Настройка логгера"""
        # Создаём директорию для логов
        self.log_dir = Path("logs")
        self.log_dir.mkdir(exist_ok=True)
        
        # Основной логгер
        self.logger = logging.getLogger("TradingBot")
        self.logger.setLevel(logging.DEBUG)
        
        # Очищаем старые обработчики
        self.logger.handlers.clear()
        
        # Консольный обработчик (цветной)
        console = logging.StreamHandler(sys.stdout)
        console.setFormatter(self._ConsoleFormatter())
        console.setLevel(logging.INFO)
        self.logger.addHandler(console)
        
        # Файловый обработчик со сжатием (подробный)
        log_file = self.log_dir / "trading_bot.log"
        file_handler = CompressedRotatingHandler(
            filename=str(log_file),
            maxBytes=20 * 1024 * 1024,  # 20 MB
            backupCount=10,
            encoding='utf-8'
        )
        file_handler.setFormatter(self._FileFormatter())
        file_handler.setLevel(logging.DEBUG)
        self.logger.addHandler(file_handler)
        
        # Файл ошибок со сжатием
        error_file = self.log_dir / "errors.log"
        error_handler = CompressedRotatingHandler(
            filename=str(error_file),
            maxBytes=5 * 1024 * 1024,  # 5 MB
            backupCount=5,
            encoding='utf-8'
        )
        error_handler.setFormatter(self._FileFormatter())
        error_handler.setLevel(logging.ERROR)
        self.logger.addHandler(error_handler)
        
        # Лог успешных сделок
        trades_file = self.log_dir / "trades.log"
        trades_handler = logging.FileHandler(str(trades_file), encoding='utf-8')
        trades_handler.setFormatter(self._TradeFormatter())
        self._trades_handler = trades_handler
        self.logger.addHandler(trades_handler)
        
        # JSON лог для аналитики
        json_file = self.log_dir / "trades.json"
        json_handler = logging.FileHandler(str(json_file), encoding='utf-8')
        json_handler.setFormatter(self._JSONFormatter())
        json_handler.setLevel(logging.INFO)
        self._json_handler = json_handler
        self.logger.addHandler(json_handler)
        
        self._log_file = log_file
        self._error_file = error_file
        self._trades_file = trades_file
        self._json_file = json_file
        
        self._log_startup_info()
    
    def _log_startup_info(self):
        """Логирование информации о запуске"""
        self.logger.info(f"{Emoji.ROCKET} TradingBot Logger initialized")
        self.logger.info(f"   Log directory: {self.log_dir.absolute()}")
        self.logger.info(f"   Log file: {self._log_file.name}")
        self.logger.info(f"   Error file: {self._error_file.name}")
        self.logger.info(f"   Trades file: {self._trades_file.name}")
        self.logger.info(f"   JSON file: {self._json_file.name}")
    
    # ========== ФОРМАТТЕРЫ ==========
    
    class _ConsoleFormatter(logging.Formatter):
        """Форматтер для консоли с цветами"""
        
        def format(self, record):
            now = datetime.now(MOSCOW_TZ)
            time_str = now.strftime("%H:%M:%S")
            
            # Цвет уровня
            color = LEVEL_COLORS.get(record.levelno, Colors.WHITE)
            emoji = LEVEL_EMOJIS.get(record.levelno, "")
            
            # Имя компонента
            name = record.name.split('.')[-1][:15]
            if len(name) < 15:
                name = name.ljust(15)
            
            # Сообщение
            msg = record.getMessage()
            
            # Форматируем
            return f"{color}{time_str} | {name} | {emoji} {msg}{Colors.RESET}"
    
    class _FileFormatter(logging.Formatter):
        """Форматтер для файлов"""
        
        def format(self, record):
            now = datetime.now(MOSCOW_TZ)
            time_str = now.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
            
            name = record.name.split('.')[-1][:20]
            level = record.levelname[:7]
            msg = record.getMessage()
            
            # Добавляем traceback если есть
            if record.exc_info:
                tb = traceback.format_exc()
                return f"{time_str} | {name:<20} | {level} | {msg}\n{tb}"
            
            return f"{time_str} | {name:<20} | {level} | {msg}"
    
    class _TradeFormatter(logging.Formatter):
        """Форматтер для сделок (CSV-like)"""
        
        def format(self, record):
            now = datetime.now(MOSCOW_TZ)
            time_str = now.strftime("%Y-%m-%d %H:%M:%S")
            msg = record.getMessage()
            return f"{time_str} | {msg}"
    
    class _JSONFormatter(logging.Formatter):
        """Форматтер для JSON логов"""
        
        def format(self, record):
            try:
                # Если сообщение уже JSON, используем его
                msg = record.getMessage()
                if msg.startswith('{'):
                    return msg
                
                # Иначе создаем JSON объект
                data = {
                    'timestamp': datetime.now(MOSCOW_TZ).isoformat(),
                    'level': record.levelname,
                    'message': msg,
                    'component': record.name.split('.')[-1]
                }
                return json.dumps(data, ensure_ascii=False)
            except Exception:
                return json.dumps({'error': 'Failed to format JSON log', 'message': str(record.getMessage())})
    
    # ========== МЕТОДЫ ЛОГИРОВАНИЯ ==========
    
    def _log(self, level: int, msg: str, emoji: str = "", extra: dict = None):
        """Базовый метод логирования"""
        if emoji:
            msg = f"{emoji} {msg}"
        
        # Проверяем, есть ли extra и нужно ли логировать в JSON
        is_json = extra and extra.get('json', False)
        if is_json and hasattr(self, '_json_handler'):
            # Добавляем специальный маркер для JSON обработчика
            self.logger.log(level, msg, extra={'json_log': True})
        else:
            self.logger.log(level, msg, extra=extra)
    
    # ---- Основные уровни ----
    
    def debug(self, msg: str):
        self._log(logging.DEBUG, msg, Emoji.DEBUG)
    
    def info(self, msg: str):
        self._log(logging.INFO, msg)
    
    def success(self, msg: str):
        """Логирование успешного действия"""
        self._log(logging.INFO, msg, Emoji.SUCCESS)
    
    def warning(self, msg: str):
        self._log(logging.WARNING, msg, Emoji.WARNING)
    
    def error(self, msg: str, exc_info: bool = False):
        if exc_info:
            self.logger.error(f"{Emoji.ERROR} {msg}", exc_info=True)
        else:
            self._log(logging.ERROR, msg, Emoji.ERROR)
    
    def critical(self, msg: str):
        self._log(logging.CRITICAL, msg, Emoji.CRITICAL)
    
    def exception(self, msg: str):
        self.logger.exception(f"{Emoji.ERROR} {msg}")
    
    # ---- Торговые логи с метриками ----
    
    def trade_open(self, side: str, ticker: str, qty: int, price: float, reason: str = ""):
        """Открытие позиции"""
        emoji = Emoji.BUY if side == "LONG" else Emoji.SELL
        reason_str = f" ({reason})" if reason else ""
        
        # Обновляем метрики
        if ticker not in self._metrics['trades_by_symbol']:
            self._metrics['trades_by_symbol'][ticker] = 0
        self._metrics['trades_by_symbol'][ticker] += 1
        
        # Логируем
        msg = f"{emoji} {side} {qty} {ticker} @ {price:.2f}₽{reason_str}"
        self._log(logging.INFO, msg, extra={'trade': True})
        
        # JSON логирование
        self._log_trade_json({
            'event': 'trade_open',
            'side': side,
            'ticker': ticker,
            'qty': qty,
            'price': price,
            'reason': reason,
            'total_trades': self._metrics['total_trades']
        })
    
    def trade_close(self, ticker: str, pnl: float, pnl_pct: float, reason: str = ""):
        """Закрытие позиции"""
        emoji = Emoji.PROFIT if pnl > 0 else Emoji.LOSS
        reason_str = f" ({reason})" if reason else ""
        
        # Обновляем метрики
        self._metrics['total_trades'] += 1
        self._metrics['total_pnl'] += pnl
        
        # Обновляем дневной P&L
        today = datetime.now(MOSCOW_TZ).date()
        if today not in self._metrics['daily_pnl']:
            self._metrics['daily_pnl'][today] = 0.0
        self._metrics['daily_pnl'][today] += pnl
        
        if pnl > 0:
            self._metrics['winning_trades'] += 1
            self._metrics['max_profit'] = max(self._metrics['max_profit'], pnl)
        else:
            self._metrics['losing_trades'] += 1
            self._metrics['max_loss'] = min(self._metrics['max_loss'], pnl)
        
        # Логируем
        msg = f"{emoji} {ticker}: {pnl:+.2f}₽ ({pnl_pct:+.2f}%){reason_str}"
        self._log(logging.INFO, msg, extra={'trade': True})
        
        # JSON логирование
        self._log_trade_json({
            'event': 'trade_close',
            'ticker': ticker,
            'pnl': pnl,
            'pnl_pct': pnl_pct,
            'reason': reason,
            'total_pnl': self._metrics['total_pnl'],
            'win_rate': self.get_win_rate()
        })
    
    def _log_trade_json(self, data: dict):
        """Логирование сделки в JSON формате"""
        try:
            json_line = json.dumps(data, ensure_ascii=False)
            self.logger.info(json_line, extra={'json_log': True})
        except Exception as e:
            self.error(f"Failed to log JSON trade: {e}")
    
    def trade_signal(self, ticker: str, score: int, action: str, confidence: float):
        """Сигнал"""
        emoji = Emoji.TARGET
        self._log(logging.INFO, f"{emoji} {ticker}: {action} | score={score} | conf={confidence:.0f}%")
        
        # JSON логирование сигнала
        self._log_trade_json({
            'event': 'signal',
            'ticker': ticker,
            'score': score,
            'action': action,
            'confidence': confidence
        })
    
    # ---- Финансовые логи ----
    
    def balance(self, amount: float):
        self._log(logging.INFO, f"Баланс: {amount:,.2f}₽", Emoji.MONEY)
    
    def capital(self, total: float, available: float, used: float):
        self._log(logging.INFO, 
            f"Капитал: {total:,.0f}₽ | Доступно: {available:,.0f}₽ | Использовано: {used:,.0f}₽",
            Emoji.MONEY
        )
    
    def margin(self, rate: float, used: float, available: float):
        emoji = Emoji.CRITICAL if rate >= 85 else Emoji.WARNING if rate >= 70 else Emoji.INFO
        self._log(logging.INFO,
            f"Маржа: {rate:.1f}% | Использовано: {used:,.0f}₽ | Доступно: {available:,.0f}₽",
            emoji
        )
    
    def drawdown(self, current: float, max_dd: float):
        emoji = Emoji.WARNING if current > 10 else Emoji.INFO
        self._log(logging.INFO, f"Просадка: {current:.1f}% | Макс: {max_dd:.1f}%", emoji)
    
    # ---- Системные логи ----
    
    def startup(self, msg: str):
        self._log(logging.INFO, msg, Emoji.ROCKET)
    
    def shutdown(self, msg: str = "Бот остановлен"):
        self._log(logging.INFO, msg, Emoji.STOP)
    
    def config(self, key: str, value: any):
        self._log(logging.INFO, f"{key}: {value}", Emoji.GEAR)
    
    def cache(self, action: str, count: int):
        self._log(logging.INFO, f"{action}: {count} записей", Emoji.CLEANUP)
    
    def api(self, method: str, status: str, latency: float = 0):
        emoji = Emoji.SUCCESS if status == "OK" else Emoji.ERROR
        latency_str = f" ({latency*1000:.0f}ms)" if latency > 0 else ""
        self._log(logging.INFO, f"{method} {status}{latency_str}", emoji)
    
    # ---- Защитные механизмы ----
    
    def protection(self, rule: str, status: str, detail: str = ""):
        emoji = Emoji.SHIELD
        detail_str = f" ({detail})" if detail else ""
        self._log(logging.INFO, f"{rule}: {status}{detail_str}", emoji)
    
    def stop_loss(self, ticker: str, price: float, pnl: float):
        self._log(logging.WARNING, f"{ticker}: SL @ {price:.2f}₽ | P&L: {pnl:+.2f}₽", Emoji.STOP_SIGN)
    
    def take_profit(self, ticker: str, price: float, pnl: float):
        self._log(logging.INFO, f"{ticker}: TP @ {price:.2f}₽ | P&L: {pnl:+.2f}₽", Emoji.TARGET)
    
    # ---- Разделители ----
    
    def sep(self, char: str = "═", length: int = 70):
        self._log(logging.INFO, char * length)
    
    def header(self, title: str, char: str = "═", length: int = 70):
        self.sep(char, length)
        self._log(logging.INFO, f" {title} ".center(length))
        self.sep(char, length)
    
    def section(self, title: str):
        self._log(logging.INFO, f"─── {title} ───", Emoji.GEAR)
    
    # ========== СТАТИСТИКА И МЕТРИКИ ==========
    
    def get_win_rate(self) -> float:
        """Получить процент выигрышных сделок"""
        total = self._metrics['total_trades']
        if total == 0:
            return 0.0
        return (self._metrics['winning_trades'] / total) * 100
    
    def get_metrics(self) -> Dict[str, Any]:
        """Получить полную статистику"""
        total = self._metrics['total_trades']
        win_rate = self.get_win_rate()
        avg_profit = self._metrics['total_pnl'] / total if total > 0 else 0.0
        
        return {
            **self._metrics,
            'win_rate_pct': win_rate,
            'avg_profit': avg_profit,
            'avg_profit_per_trade': avg_profit,
            'total_trades': total,
            'profit_factor': self._calculate_profit_factor()
        }
    
    def _calculate_profit_factor(self) -> float:
        """Рассчитать фактор прибыли"""
        # Для простоты используем метрики
        if self._metrics['total_pnl'] >= 0:
            return float('inf')
        return 0.0
    
    def get_stats(self) -> Dict[str, Any]:
        """Статистика логгера"""
        return {
            'log_file_size_mb': self._log_file.stat().st_size / (1024 * 1024) if self._log_file.exists() else 0,
            'error_file_size_mb': self._error_file.stat().st_size / (1024 * 1024) if self._error_file.exists() else 0,
            'trades_file_size_mb': self._trades_file.stat().st_size / (1024 * 1024) if self._trades_file.exists() else 0,
            'json_file_size_mb': self._json_file.stat().st_size / (1024 * 1024) if self._json_file.exists() else 0,
            'handlers_count': len(self.logger.handlers),
            'level': logging.getLevelName(self.logger.level),
            'uptime_seconds': (datetime.now(MOSCOW_TZ) - self._start_time).total_seconds(),
            'start_time': self._start_time.isoformat(),
        }
    
    def get_log_content(self, lines: int = 50, tail: bool = True) -> str:
        """Получить содержимое лога с поддержкой tail"""
        try:
            with open(self._log_file, 'r', encoding='utf-8') as f:
                if tail:
                    # Эффективное чтение с конца
                    f.seek(0, 2)  # Перемещаемся в конец
                    pos = f.tell()
                    lines_found = 0
                    
                    while pos >= 0 and lines_found < lines:
                        f.seek(pos)
                        char = f.read(1)
                        if char == '\n':
                            lines_found += 1
                        pos -= 1
                    
                    return ''.join(f.readlines())
                else:
                    return f.read()
        except Exception as e:
            return f"❌ Не удалось прочитать лог: {e}"
    
    def get_daily_report(self) -> str:
        """Получить ежедневный отчет"""
        today = datetime.now(MOSCOW_TZ).date()
        report = []
        report.append("=" * 60)
        report.append(f"📊 ЕЖЕДНЕВНЫЙ ОТЧЕТ - {today.strftime('%d.%m.%Y')}")
        report.append("=" * 60)
        
        # Общая статистика
        total = self._metrics['total_trades']
        report.append(f"Всего сделок: {total}")
        report.append(f"Выигрышных: {self._metrics['winning_trades']}")
        report.append(f"Проигрышных: {self._metrics['losing_trades']}")
        report.append(f"Win Rate: {self.get_win_rate():.1f}%")
        report.append(f"Общий P&L: {self._metrics['total_pnl']:+.2f}₽")
        
        if self._metrics['max_profit'] > 0:
            report.append(f"Макс. прибыль: {self._metrics['max_profit']:.2f}₽")
        if self._metrics['max_loss'] < 0:
            report.append(f"Макс. убыток: {self._metrics['max_loss']:.2f}₽")
        
        # Сделки по тикерам
        if self._metrics['trades_by_symbol']:
            report.append("\n📈 По тикерам:")
            for symbol, count in sorted(
                self._metrics['trades_by_symbol'].items(),
                key=lambda x: x[1],
                reverse=True
            ):
                report.append(f"  {symbol}: {count} сделок")
        
        # Дневной P&L
        if self._metrics['daily_pnl']:
            report.append("\n📊 Дневной P&L:")
            today_pnl = self._metrics['daily_pnl'].get(today, 0)
            report.append(f"  Сегодня: {today_pnl:+.2f}₽")
            
            # Добавляем историю за последние 7 дней
            from datetime import timedelta
            report.append("  История (последние 7 дней):")
            for i in range(7, 0, -1):
                day = today - timedelta(days=i)
                if day in self._metrics['daily_pnl']:
                    pnl = self._metrics['daily_pnl'][day]
                    report.append(f"    {day.strftime('%d.%m')}: {pnl:+.2f}₽")
        
        report.append("=" * 60)
        return "\n".join(report)


# ========== КОНТЕКСТНЫЙ МЕНЕДЖЕР ==========
class log_section:
    """Контекстный менеджер для логирования блоков кода"""
    def __init__(self, name: str, logger: 'TradingLogger' = None):
        self.name = name
        self.logger = logger or _logger
        self.start_time = None
    
    def __enter__(self):
        self.start_time = datetime.now(MOSCOW_TZ)
        self.logger.section(f"⏱️ START: {self.name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = (datetime.now(MOSCOW_TZ) - self.start_time).total_seconds()
        if exc_type:
            self.logger.error(f"❌ {self.name} failed after {duration:.2f}s: {exc_val}")
        else:
            self.logger.success(f"✅ {self.name} completed in {duration:.2f}s")
        self.logger.sep()


# ========== СОЗДАЁМ ГЛОБАЛЬНЫЙ ЭКЗЕМПЛЯР ==========
_logger = TradingLogger()


# ========== ФУНКЦИИ ДЛЯ ПРЯМОГО ИМПОРТА ==========

def get_logger(name: str = "TradingBot") -> logging.Logger:
    """Получить логгер с именем"""
    return logging.getLogger(name)


# Основные функции
def debug(msg: str): 
    _logger.debug(msg)

def info(msg: str): 
    _logger.info(msg)

def success(msg: str): 
    """Логирование успешного действия"""
    _logger.success(msg)

def warning(msg: str): 
    _logger.warning(msg)

def error(msg: str, exc_info: bool = False): 
    _logger.error(msg, exc_info)

def critical(msg: str): 
    _logger.critical(msg)

def exception(msg: str): 
    _logger.exception(msg)

# Торговые
def trade_open(side: str, ticker: str, qty: int, price: float, reason: str = ""):
    _logger.trade_open(side, ticker, qty, price, reason)

def trade_close(ticker: str, pnl: float, pnl_pct: float, reason: str = ""):
    _logger.trade_close(ticker, pnl, pnl_pct, reason)

def trade_signal(ticker: str, score: int, action: str, confidence: float):
    _logger.trade_signal(ticker, score, action, confidence)

# Финансовые
def balance(amount: float): 
    _logger.balance(amount)

def capital(total: float, available: float, used: float): 
    _logger.capital(total, available, used)

def margin(rate: float, used: float, available: float): 
    _logger.margin(rate, used, available)

def drawdown(current: float, max_dd: float): 
    _logger.drawdown(current, max_dd)

# Системные
def startup(msg: str): 
    _logger.startup(msg)

def shutdown(msg: str = "Бот остановлен"): 
    _logger.shutdown(msg)

def config(key: str, value: any): 
    _logger.config(key, value)

def cache(action: str, count: int): 
    _logger.cache(action, count)

def api(method: str, status: str, latency: float = 0): 
    _logger.api(method, status, latency)

# Защита
def protection(rule: str, status: str, detail: str = ""): 
    _logger.protection(rule, status, detail)

def stop_loss(ticker: str, price: float, pnl: float): 
    _logger.stop_loss(ticker, price, pnl)

def take_profit(ticker: str, price: float, pnl: float): 
    _logger.take_profit(ticker, price, pnl)

# Разделители
def sep(char: str = "═", length: int = 70): 
    _logger.sep(char, length)

def header(title: str, char: str = "═", length: int = 70): 
    _logger.header(title, char, length)

def section(title: str): 
    _logger.section(title)

# Статистика
def get_logger_stats() -> Dict[str, Any]:
    return _logger.get_stats()

def get_metrics() -> Dict[str, Any]:
    return _logger.get_metrics()

def get_daily_report() -> str:
    return _logger.get_daily_report()


# ========== АЛИАСЫ ДЛЯ СОВМЕСТИМОСТИ ==========
def trade(ticker: str, direction: str, qty: int, price: float):
    """Алиас для trade_open (совместимость с бомб-логгером)"""
    _logger.trade_open(direction, ticker, qty, price)


def trade_profit(ticker: str, profit_pct: float, profit_amount: float):
    """Алиас для trade_close (совместимость с бомб-логгером)"""
    _logger.trade_close(ticker, profit_amount, profit_pct)


def margin_status(margin_rate: float, used_margin: float, available_margin: float):
    """Алиас для margin (совместимость)"""
    _logger.margin(margin_rate, used_margin, available_margin)


# Глобальный экземпляр bomb для совместимости
bomb = _logger
bomb_log = _logger


# ========== ДОБАВЛЯЕМ SUCCESS В LOGGING.LOGGER ==========
# Монки-патч для добавления метода success в стандартный логгер
if not hasattr(logging.Logger, 'success'):
    def success_method(self, message: str, *args, **kwargs):
        """Добавляем метод success в стандартный логгер"""
        self.log(logging.INFO, f"✅ {message}", *args, **kwargs)
    logging.Logger.success = success_method
    _logger.debug("✅ Logger.success добавлен через monkey-patch")


# ========== ЭКСПОРТ ==========
__all__ = [
    # Основные
    'get_logger',
    'debug', 'info', 'success', 'warning', 'error', 'critical', 'exception',
    
    # Торговые
    'trade_open', 'trade_close', 'trade_signal',
    
    # Финансовые
    'balance', 'capital', 'margin', 'drawdown',
    
    # Системные
    'startup', 'shutdown', 'config', 'cache', 'api',
    
    # Защита
    'protection', 'stop_loss', 'take_profit',
    
    # Разделители
    'sep', 'header', 'section',
    
    # Статистика
    'get_logger_stats', 'get_metrics', 'get_daily_report',
    
    # Классы
    'Colors', 'Emoji', 'TradingLogger', 'log_section',
    
    # Алиасы
    'trade', 'trade_profit', 'margin_status', 'bomb', 'bomb_log',
]

# ========== ИНИЦИАЛИЗАЦИЯ ==========
_logger.debug("✅ Logger initialized successfully")