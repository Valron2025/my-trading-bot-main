# trading_bot/utils/time_utils.py

"""Утилиты для работы со временем и торговыми сессиями.
Официальное расписание Московской биржи 2026
"""

import os
from datetime import datetime, time as dt_time, timedelta, timezone
from typing import Optional, Tuple, Dict, Any, List
import holidays

from trading_bot.cache import TTLCache
from trading_bot.logger import info, warning, debug, error

# ========== КЭШ ==========
_trading_time_cache = TTLCache(default_ttl=30, max_size=100, name="trading_time_cache")

# Часовой пояс МСК (UTC+3)
MOSCOW_TZ = timezone(timedelta(hours=3))

# ========================================================================
# ⭐ ОФИЦИАЛЬНОЕ РАСПИСАНИЕ МОСКОВСКОЙ БИРЖИ 2026
# ========================================================================

# Технический перерыв (4:00-6:50)
TECH_BREAK_START = dt_time(4, 0)
TECH_BREAK_END = dt_time(6, 50)

# Аукцион открытия (6:50-7:00)
AUCTION_OPEN_START = dt_time(6, 50)
AUCTION_OPEN_END = dt_time(7, 0)

# Утренняя сессия (7:00-9:50)
MORNING_START = dt_time(7, 0)
MORNING_END = dt_time(9, 50)

# Основная сессия (9:50-18:40)
MAIN_START = dt_time(9, 50)
MAIN_END = dt_time(18, 40)

# Аукцион закрытия (18:40-18:50)
AUCTION_CLOSE_START = dt_time(18, 40)
AUCTION_CLOSE_END = dt_time(18, 50)

# Вечерняя сессия (19:05-23:50)
EVENING_START = dt_time(19, 5)
EVENING_END = dt_time(23, 50)

# Сбор заявок (23:50-0:00)
COLLECT_ORDERS_START = dt_time(23, 50)
COLLECT_ORDERS_END = dt_time(0, 0)

# ДСВД (выходные) — Суббота и Воскресенье
DSVD_AUCTION_START = dt_time(9, 50)
DSVD_AUCTION_END = dt_time(10, 0)
DSVD_START = dt_time(10, 0)
DSVD_END = dt_time(18, 59)

# ========== КЭШ ДЛЯ ПРАЗДНИКОВ ==========
_holidays_cache: Dict[int, set] = {}
_HOLIDAYS_CACHE_TTL = 86400  # 24 часа
_holidays_cache_time: Dict[int, datetime] = {}


# ========== ОСНОВНЫЕ ФУНКЦИИ ==========

def get_moscow_time() -> datetime:
    """Получение текущего московского времени (UTC+3)."""
    return datetime.now(MOSCOW_TZ)


def ensure_moscow_tz(dt: datetime) -> datetime:
    """Приводит datetime к московской временной зоне."""
    if dt.tzinfo is None:
        return dt.replace(tzinfo=MOSCOW_TZ)
    return dt.astimezone(MOSCOW_TZ)


def get_moscow_time_iso() -> str:
    """Получение московского времени в ISO формате."""
    return get_moscow_time().isoformat()


def format_time_for_log(dt: datetime = None) -> str:
    """Форматирование времени для логов."""
    if dt is None:
        dt = get_moscow_time()
    return dt.strftime("%H:%M:%S")


def format_time_short(dt: datetime = None) -> str:
    """Форматирование времени в коротком формате (ЧЧ:ММ:СС)."""
    if dt is None:
        dt = get_moscow_time()
    return dt.strftime("%H:%M:%S")


# ========== ПРАЗДНИКИ ==========

def get_russian_holidays(year: int) -> set:
    """Получение списка российских праздников."""
    if year in _holidays_cache:
        cache_time = _holidays_cache_time.get(year)
        if cache_time and (datetime.now() - cache_time).total_seconds() < _HOLIDAYS_CACHE_TTL:
            return _holidays_cache[year]

    try:
        ru_holidays = holidays.Russia(years=year)
        holidays_set = set(ru_holidays.keys())
        _holidays_cache[year] = holidays_set
        _holidays_cache_time[year] = datetime.now()
        return holidays_set
    except ImportError:
        return _get_static_holidays(year)


def _get_static_holidays(year: int) -> set:
    """Статический список праздников (запасной вариант)."""
    fixed_holidays = [
        (1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8),
        (2, 23), (3, 8), (5, 1), (5, 9), (6, 12), (11, 4),
    ]
    holidays_set = set()
    for month, day in fixed_holidays:
        try:
            holidays_set.add(datetime(year, month, day).date())
        except ValueError:
            pass
    return holidays_set


def is_holiday_date(dt: datetime = None) -> bool:
    """Проверка, является ли дата праздничным днём."""
    if dt is None:
        dt = get_moscow_time()
    holidays_set = get_russian_holidays(dt.year)
    return dt.date() in holidays_set


def is_holiday(dt: datetime = None) -> bool:
    """Алиас для is_holiday_date."""
    return is_holiday_date(dt)


# ========== ПРОВЕРКИ СЕССИЙ ==========

def is_technical_break() -> bool:
    """Технический перерыв (4:00-6:50)."""
    now = get_moscow_time().time()
    return TECH_BREAK_START <= now <= TECH_BREAK_END


def is_auction_open() -> bool:
    """Аукцион открытия (6:50-7:00)."""
    now = get_moscow_time().time()
    return AUCTION_OPEN_START <= now <= AUCTION_OPEN_END


def is_morning_session() -> bool:
    """Утренняя сессия (7:00-9:50)."""
    now = get_moscow_time().time()
    return MORNING_START <= now <= MORNING_END


def is_main_session() -> bool:
    """Основная сессия (9:50-18:40)."""
    now = get_moscow_time().time()
    return MAIN_START <= now <= MAIN_END


def is_auction_close() -> bool:
    """Аукцион закрытия (18:40-18:50)."""
    now = get_moscow_time().time()
    return AUCTION_CLOSE_START <= now <= AUCTION_CLOSE_END


def is_evening_session() -> bool:
    """Вечерняя сессия (19:05-23:50)."""
    now = get_moscow_time().time()
    return EVENING_START <= now <= EVENING_END


def is_collect_orders() -> bool:
    """Сбор заявок (23:50-0:00)."""
    now = get_moscow_time().time()
    return now >= COLLECT_ORDERS_START or now < COLLECT_ORDERS_END


def is_weekend() -> bool:
    """Проверка, является ли сегодня выходной день."""
    return get_moscow_time().weekday() >= 5


def is_dsvd_auction() -> bool:
    """ДСВД аукцион открытия (9:50-10:00)."""
    now = get_moscow_time().time()
    return DSVD_AUCTION_START <= now <= DSVD_AUCTION_END


def is_dsvd_trading_time() -> bool:
    """ДСВД сессия (10:00-18:59). Только в выходные."""
    now = get_moscow_time()
    current_time = now.time()
    weekday = now.weekday()

    if weekday not in (5, 6):
        return False
    if is_holiday_date(now):
        return False
    return DSVD_START <= current_time <= DSVD_END


def is_dsvd_order_execution() -> bool:
    """ДСВД исполнение заявок (10:00-18:59)."""
    return is_dsvd_trading_time()


# ========================================================================
# ⭐ ГЛАВНАЯ ФУНКЦИЯ — ПО ОФИЦИАЛЬНОМУ РАСПИСАНИЮ МОСБИРЖИ
# ========================================================================

def is_trading_time() -> bool:
    """
    Проверка, можно ли торговать сейчас.
    ПО ОФИЦИАЛЬНОМУ РАСПИСАНИЮ МОСБИРЖИ 2026.
    
    Расписание (МСК):
    - Технический перерыв: 4:00-6:50 ❌
    - Аукцион открытия: 6:50-7:00 ✅ (заявки принимаются, но не исполняются)
    - Утренняя сессия: 7:00-9:50 ✅
    - Основная сессия: 9:50-18:40 ✅
    - Аукцион закрытия: 18:40-18:50 ✅ (заявки принимаются)
    - Вечерняя сессия: 19:05-23:50 ✅
    - Сбор заявок: 23:50-0:00 ❌
    - Технический перерыв: 0:00-4:00 ❌ (заявки принимаются, но не исполняются)
    - ДСВД (выходные): 10:00-18:59 ✅
    """
    now = get_moscow_time()
    current_time = now.time()
    weekday = now.weekday()
    is_weekend_day = weekday >= 5

    # ========== 1. ПРИНУДИТЕЛЬНЫЙ РЕЖИМ (только для тестов!) ==========
    if os.getenv("FORCE_TRADING_ENABLED", "false").lower() == "true":
        return True

    if os.getenv("IGNORE_TRADING_HOURS", "false").lower() == "true":
        return True

    # ========== 2. ПРАЗДНИКИ ==========
    if is_holiday_date(now):
        return False

    # ========== 3. СБОР ЗАЯВОК (23:50-0:00) ==========
    if is_collect_orders():
        return False

    # ========== 4. ТЕХНИЧЕСКИЙ ПЕРЕРЫВ (4:00-6:50) ==========
    if is_technical_break():
        return False

    # ========== 5. ВЫХОДНЫЕ (ДСВД) ==========
    if is_weekend_day:
        # ДСВД аукцион (9:50-10:00) — заявки принимаются
        if is_dsvd_auction():
            return True
        # ДСВД сессия (10:00-18:59)
        if is_dsvd_trading_time():
            return True
        # ❌ ВСЁ ОСТАЛЬНОЕ ЗАПРЕЩЕНО!
        return False

    # ========== 6. БУДНИ ==========
    # Аукцион открытия (6:50-7:00)
    if is_auction_open():
        return True
    # Утренняя сессия (7:00-9:50)
    if is_morning_session():
        return True
    # Основная сессия (9:50-18:40)
    if is_main_session():
        return True
    # Аукцион закрытия (18:40-18:50)
    if is_auction_close():
        return True
    # Вечерняя сессия (19:05-23:50)
    if is_evening_session():
        return True

    return False


# ========================================================================
# ⭐ ИСПОЛНЕНИЕ ЗАЯВОК
# ========================================================================

def is_order_execution_time() -> bool:
    """
    Проверка, можно ли ИСПОЛНИТЬ заявку сейчас.
    Отличается от is_trading_time() тем, что во время аукционов
    заявки принимаются, но НЕ ИСПОЛНЯЮТСЯ.
    """
    now = get_moscow_time()
    current_time = now.time()
    weekday = now.weekday()
    is_weekend_day = weekday >= 5

    if is_holiday_date(now):
        return False

    if is_technical_break():
        return False

    if is_collect_orders():
        return False

    # Выходные — исполнение только в ДСВД сессии (10:00-18:59)
    if is_weekend_day:
        return is_dsvd_trading_time()

    # В будни исполнение только в сессиях (НЕ в аукционах!)
    return (
        is_morning_session() or
        is_main_session() or
        is_evening_session()
    )


# ========================================================================
# ⭐ ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ========================================================================

def is_exchange_time() -> bool:
    """Проверка биржевого времени (только основные сессии, без OTC)."""
    now = get_moscow_time()
    current_time = now.time()

    if is_holiday_date(now):
        return False

    if is_weekend():
        return DSVD_START <= current_time <= DSVD_END

    return (
        is_morning_session() or
        is_main_session() or
        is_evening_session()
    )


def get_current_session_name() -> str:
    """Получение названия текущей сессии (короткое)."""
    if is_weekend():
        if is_dsvd_trading_time():
            return "dsvd"
        elif is_dsvd_auction():
            return "dsvd_auction"
        return "closed"
    
    if is_auction_open():
        return "auction_open"
    elif is_morning_session():
        return "morning"
    elif is_main_session():
        return "main"
    elif is_auction_close():
        return "auction_close"
    elif is_evening_session():
        return "evening"
    elif is_technical_break():
        return "technical_break"
    elif is_collect_orders():
        return "collect_orders"
    else:
        return "closed"


def get_priority_session() -> str:
    """Получение названия сессии с учетом приоритетов."""
    if os.getenv("FORCE_TRADING_ENABLED", "false").lower() == "true":
        return "FORCE (принудительный режим)"

    if os.getenv("IGNORE_TRADING_HOURS", "false").lower() == "true":
        return "IGNORE (игнорирование часов)"

    if is_dsvd_trading_time():
        return "ДСВД (выходные)"
    elif is_main_session():
        return "ОС (основная)"
    elif is_evening_session():
        return "ВДС (вечерняя)"
    elif is_morning_session():
        return "УДС (утренняя)"
    elif is_auction_open():
        return "Аукцион открытия"
    elif is_auction_close():
        return "Аукцион закрытия"
    elif is_dsvd_auction():
        return "ДСВД аукцион"
    else:
        return "Закрыто"


def get_session_time_remaining() -> int:
    """Количество минут до конца текущей сессии."""
    now = get_moscow_time()
    current_time = now.time()

    session_ends = {
        "dsvd": DSVD_END,
        "main": MAIN_END,
        "evening": EVENING_END,
        "morning": MORNING_END,
        "auction_open": AUCTION_OPEN_END,
        "auction_close": AUCTION_CLOSE_END,
        "dsvd_auction": DSVD_AUCTION_END,
    }

    session = get_current_session_name()
    if session in session_ends:
        end_time = now.replace(
            hour=session_ends[session].hour,
            minute=session_ends[session].minute,
            second=0,
            microsecond=0
        )
        return max(0, int((end_time - now).total_seconds() / 60))

    return 0


def get_next_trading_start() -> Optional[datetime]:
    """Получение следующего времени начала торгов."""
    now = get_moscow_time()
    current_time = now.time()
    tomorrow = now + timedelta(days=1)

    # Если сейчас можно торговать
    if is_trading_time():
        return now

    # Если сегодня праздник — ищем следующий рабочий день
    if is_holiday_date(now):
        check_date = now + timedelta(days=1)
        while is_holiday_date(check_date):
            check_date += timedelta(days=1)
        return check_date.replace(hour=MORNING_START.hour, minute=MORNING_START.minute)

    # Если сегодня выходной — ищем понедельник
    if is_weekend():
        days_until_monday = (7 - now.weekday()) % 7
        if days_until_monday == 0:
            days_until_monday = 7
        monday = now + timedelta(days=days_until_monday)
        return monday.replace(hour=MORNING_START.hour, minute=MORNING_START.minute)

    # Будни
    if current_time < MORNING_START:
        return now.replace(hour=MORNING_START.hour, minute=MORNING_START.minute)

    if current_time < MAIN_START:
        return now.replace(hour=MAIN_START.hour, minute=MAIN_START.minute)

    if current_time <= MAIN_END:
        return now.replace(hour=EVENING_START.hour, minute=EVENING_START.minute)

    if current_time <= EVENING_END:
        if is_holiday_date(tomorrow) or is_weekend():
            return get_next_trading_start()
        return tomorrow.replace(hour=MORNING_START.hour, minute=MORNING_START.minute)

    # После вечерней сессии — завтра утром
    if is_holiday_date(tomorrow) or is_weekend():
        return get_next_trading_start()
    return tomorrow.replace(hour=MORNING_START.hour, minute=MORNING_START.minute)


def seconds_until_trading() -> int:
    """Количество секунд до начала торгов."""
    next_time = get_next_trading_start()
    if next_time is None:
        return 0
    delta = next_time - get_moscow_time()
    return max(0, int(delta.total_seconds()))


def get_trading_status_message() -> str:
    """Получение текстового сообщения о статусе торгов."""
    if is_holiday_date():
        return "🎄 Праздничный день — торговля закрыта"

    if is_technical_break():
        return "⏸️ Технический перерыв (4:00-6:50)"

    if is_collect_orders():
        return "⏸️ Сбор заявок (23:50-0:00)"

    session = get_current_session_name()

    if session == "closed":
        next_start = get_next_trading_start()
        if next_start:
            wait_seconds = seconds_until_trading()
            wait_minutes = wait_seconds // 60
            hours = wait_minutes // 60
            minutes = wait_minutes % 60
            if hours > 0:
                return f"⏸️ Торговля закрыта. Открытие через {hours}ч {minutes}мин"
            return f"⏸️ Торговля закрыта. Открытие через {minutes}мин"
        return "⏸️ Торговля закрыта"

    elif session == "auction_open":
        remaining = get_session_time_remaining()
        return f"📊 Аукцион открытия. До конца {remaining} мин"

    elif session == "morning":
        remaining = get_session_time_remaining()
        return f"🌅 Утренняя сессия. До конца {remaining} мин"

    elif session == "main":
        remaining = get_session_time_remaining()
        return f"🏛️ Основная сессия. До конца {remaining} мин"

    elif session == "auction_close":
        remaining = get_session_time_remaining()
        return f"📊 Аукцион закрытия. До конца {remaining} мин"

    elif session == "evening":
        remaining = get_session_time_remaining()
        return f"🌙 Вечерняя сессия. До конца {remaining} мин"

    elif session == "dsvd_auction":
        remaining = get_session_time_remaining()
        return f"📊 ДСВД аукцион. До конца {remaining} мин"

    elif session == "dsvd":
        remaining = get_session_time_remaining()
        return f"📊 ДСВД (выходные). До конца {remaining} мин"

    return "❓ Статус неизвестен"


def get_trading_status() -> Dict[str, Any]:
    """Получение полного статуса торгового дня."""
    now = get_moscow_time()
    weekday = now.weekday()

    return {
        "timestamp": now.isoformat(),
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M:%S"),
        "weekday": weekday,
        "weekday_name": ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"][weekday],
        "is_weekend": is_weekend(),
        "is_holiday": is_holiday_date(now),
        "is_trading": is_trading_time(),
        "is_order_execution": is_order_execution_time(),
        "is_exchange_time": is_exchange_time(),
        "session_name": get_current_session_name(),
        "session_priority": get_priority_session(),
        "minutes_remaining": get_session_time_remaining(),
        "seconds_until_next": seconds_until_trading(),
        "next_session": get_next_trading_start(),
        "message": get_trading_status_message(),
        "sessions": {
            "technical_break": f"{TECH_BREAK_START.strftime('%H:%M')}-{TECH_BREAK_END.strftime('%H:%M')}",
            "auction_open": f"{AUCTION_OPEN_START.strftime('%H:%M')}-{AUCTION_OPEN_END.strftime('%H:%M')}",
            "morning": f"{MORNING_START.strftime('%H:%M')}-{MORNING_END.strftime('%H:%M')}",
            "main": f"{MAIN_START.strftime('%H:%M')}-{MAIN_END.strftime('%H:%M')}",
            "auction_close": f"{AUCTION_CLOSE_START.strftime('%H:%M')}-{AUCTION_CLOSE_END.strftime('%H:%M')}",
            "evening": f"{EVENING_START.strftime('%H:%M')}-{EVENING_END.strftime('%H:%M')}",
            "collect_orders": f"{COLLECT_ORDERS_START.strftime('%H:%M')}-{COLLECT_ORDERS_END.strftime('%H:%M')}",
            "dsvd_auction": f"{DSVD_AUCTION_START.strftime('%H:%M')}-{DSVD_AUCTION_END.strftime('%H:%M')}",
            "dsvd": f"{DSVD_START.strftime('%H:%M')}-{DSVD_END.strftime('%H:%M')}",
        }
    }


def is_trading_time_for_ticker(ticker: str, figi: str = None) -> Tuple[bool, str]:
    """
    Проверить, можно ли торговать тикером в текущее время.
    
    ✅ Проверяет по расписанию Мосбиржи
    ✅ Проверяет торговый статус через API (если есть figi)
    """
    if not ticker:
        return False, "пустой тикер"

    if os.getenv("FORCE_TRADING_ENABLED", "false").lower() == "true":
        return True, "принудительный режим"

    # ========== 1. ПРОВЕРКА ПО РАСПИСАНИЮ ==========
    if not is_trading_time():
        return False, "торги закрыты по расписанию"

    # ========== 2. ПРОВЕРКА ПО API (ЕСЛИ ЕСТЬ FIGI) ==========
    if figi:
        try:
            from trading_bot.api.tbank_client import tbank
            status = tbank.get_trading_status(figi)
            
            if not status:
                return True, "не удалось получить статус, доверяем расписанию"
            
            if not status.get('api_trade_available', False):
                return False, f"API торговля недоступна (статус {status.get('status', 'unknown')})"
            
            # ✅ Проверка DEALER_NORMAL_TRADING (14) и других статусов
            trading_status = status.get('trading_status', 0)
            if trading_status in [1, 2, 3, 4]:  # Закрыто
                return False, f"торги приостановлены (статус {trading_status})"
            
            return True, get_current_session_name()
            
        except Exception as e:
            debug(f"Ошибка проверки статуса для {ticker}: {e}")
            return True, "ошибка API, доверяем расписанию"

    return True, get_current_session_name()


# ========== ЭКСПОРТ ==========
__all__ = [
    'get_moscow_time',
    'ensure_moscow_tz',
    'get_moscow_time_iso',
    'format_time_for_log',
    'format_time_short',
    'is_trading_time',
    'is_order_execution_time',
    'is_exchange_time',
    'is_holiday',
    'is_holiday_date',
    'is_weekend',
    'is_technical_break',
    'is_auction_open',
    'is_morning_session',
    'is_main_session',
    'is_auction_close',
    'is_evening_session',
    'is_collect_orders',
    'is_dsvd_auction',
    'is_dsvd_trading_time',
    'is_dsvd_order_execution',
    'get_current_session_name',
    'get_priority_session',
    'get_session_time_remaining',
    'get_next_trading_start',
    'seconds_until_trading',
    'get_trading_status_message',
    'get_trading_status',
    'is_trading_time_for_ticker',
]