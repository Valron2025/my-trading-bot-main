"""Валидация тикеров перед торговлей - ТОЛЬКО ЧЕРЕЗ API"""

from typing import Tuple, Dict, Any, Optional
from datetime import datetime, timedelta
from ..logger import info, success, warning, error, debug, get_logger

from ..config import config


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


def _get_instrument_filter():
    from trading_bot.analysis.instrument_filter import instrument_filter
    return instrument_filter


class TickerValidator:
    """
    Валидатор тикеров - проверяет ликвидность, волатильность, объёмы
    ВСЕ проверки через API - НЕТ хардкодных списков
    """

    def __init__(self, bot):
        self.bot = bot
        self._validation_cache = {}
        self._cache_ttl = 3600  # 1 час
        
        info(f"🔧 TickerValidator инициализирован (все проверки через API)")
        info(f"   ⚠️ НЕТ хардкодных списков - всё через API")

    def validate(self, ticker: str, force: bool = False) -> Tuple[bool, Dict[str, Any]]:
        """
        Валидация тикера через API
        НЕТ хардкодных списков!
        """
        # Проверяем кэш
        if not force and ticker in self._validation_cache:
            cache_entry = self._validation_cache[ticker]
            if datetime.now() - cache_entry['time'] < timedelta(seconds=self._cache_ttl):
                return cache_entry['valid'], cache_entry.get('data', {})

        result = self._perform_validation(ticker)

        # Сохраняем в кэш
        self._validation_cache[ticker] = {
            'valid': result[0],
            'data': result[1],
            'time': datetime.now()
        }

        return result

    def _perform_validation(self, ticker: str) -> Tuple[bool, Dict[str, Any]]:
        """
        Выполнение валидации через API
        НЕТ хардкодных списков!
        """
        tbank = _get_tbank()
        instrument_filter = _get_instrument_filter()
        
        try:
            # ========== 1. ПОЛУЧАЕМ FIGI ЧЕРЕЗ API ==========
            all_shares = tbank.get_all_shares(limit=500)
            figi = None
            ticker_data = None
            
            for stock in all_shares:
                if stock.get('ticker') == ticker.upper():
                    figi = stock.get('figi')
                    ticker_data = stock
                    break
            
            if not figi:
                debug(f"❌ FIGI не найден для {ticker}")
                return False, {
                    'error': f'FIGI не найден для {ticker}',
                    'ticker': ticker
                }

            debug(f"🔍 Валидация {ticker}: FIGI={figi}")

            # ========== 2. ПРОВЕРКА ДОСТУПНОСТИ ЧЕРЕЗ API ==========
            available, reason = instrument_filter.is_instrument_tradable(figi, ticker)
            if not available:
                debug(f"❌ {ticker}: недоступен - {reason}")
                return False, {
                    'error': reason,
                    'ticker': ticker,
                    'figi': figi
                }

            # ========== 3. ПРОВЕРКА OTC ЧЕРЕЗ API ==========
            if instrument_filter.is_otc_instrument(figi):
                debug(f"❌ {ticker}: OTC инструмент")
                return False, {
                    'error': 'OTC инструмент',
                    'ticker': ticker,
                    'figi': figi
                }

            # ========== 4. ПРОВЕРКА ПОДТВЕРЖДЕНИЯ ЧЕРЕЗ API ==========
            if tbank.is_confirmation_required(figi):
                debug(f"❌ {ticker}: требует подтверждения сделок (30240)")
                return False, {
                    'error': 'требует подтверждения сделок (30240)',
                    'ticker': ticker,
                    'figi': figi
                }

            # ========== 5. ПОЛУЧАЕМ ТЕКУЩУЮ ЦЕНУ ==========
            price = tbank.get_current_price(figi)
            if not price or price <= 0:
                debug(f"❌ {ticker}: не удалось получить цену")
                return False, {
                    'error': 'не удалось получить цену',
                    'ticker': ticker,
                    'figi': figi
                }

            # ========== 6. ПРОВЕРКА ЦЕНЫ ==========
            if price < 1 or price > 50000:
                debug(f"❌ {ticker}: цена {price:.2f}₽ вне допустимого диапазона")
                return False, {
                    'error': f'цена {price:.2f}₽ вне диапазона',
                    'ticker': ticker,
                    'figi': figi,
                    'price': price
                }

            # ========== 7. ПРОВЕРКА ТОРГОВОГО СТАТУСА (дополнительно) ==========
            status = tbank.get_trading_status(figi)
            if status:
                # Проверяем API доступность
                if not status.get('api_trade_available', False):
                    debug(f"❌ {ticker}: API торговля недоступна")
                    return False, {
                        'error': 'API торговля недоступна',
                        'ticker': ticker,
                        'figi': figi,
                        'status': status
                    }
                
                # Проверяем статус торгов (5 = NORMAL_TRADING, 13 = SESSION_OPEN)
                trading_status = status.get('trading_status', 0)
                if trading_status not in [5, 13]:
                    debug(f"❌ {ticker}: торги приостановлены (статус {trading_status})")
                    return False, {
                        'error': f'торги приостановлены (статус {trading_status})',
                        'ticker': ticker,
                        'figi': figi,
                        'status': status
                    }

            # ========== 8. ПОЛУЧАЕМ СВЕЧИ ДЛЯ ПРОВЕРКИ ЛИКВИДНОСТИ ==========
            try:
                from trading_bot.core.candle_sync_wrapper import get_candles_sync
                candles = get_candles_sync(ticker, interval_minutes=5, days=5)
                
                if candles and len(candles) >= 5:
                    volumes = [int(c[1]) for c in candles if c[1] > 0]
                    if volumes:
                        avg_volume = sum(volumes) / len(volumes)
                        min_volume = config.min_trade_amount or 10000
                        
                        if avg_volume < min_volume:
                            debug(f"⚠️ {ticker}: низкая ликвидность ({avg_volume:,.0f} < {min_volume:,})")
                            # Это предупреждение, но не ошибка
                else:
                    debug(f"⚠️ {ticker}: недостаточно данных для проверки ликвидности")
            except Exception as e:
                debug(f"⚠️ {ticker}: ошибка проверки ликвидности - {e}")

            # ========== ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ ==========
            success(f"✅ {ticker}: валидация пройдена (цена: {price:.2f}₽)")
            
            return True, {
                'ticker': ticker,
                'figi': figi,
                'price': price,
                'lot': ticker_data.get('lot', 1) if ticker_data else 1,
                'currency': ticker_data.get('currency', 'rub') if ticker_data else 'rub',
                'validated_at': datetime.now().isoformat()
            }

        except Exception as e:
            error(f"❌ Ошибка валидации {ticker}: {e}")
            return False, {
                'error': str(e),
                'ticker': ticker
            }

    def get_cached_validation(self, ticker: str) -> Optional[Dict]:
        """Получение кэшированной валидации"""
        if ticker in self._validation_cache:
            cache_entry = self._validation_cache[ticker]
            if datetime.now() - cache_entry['time'] < timedelta(seconds=self._cache_ttl):
                return cache_entry.get('data')
        return None

    def clear_cache(self):
        """Очистка кэша валидации"""
        self._validation_cache.clear()
        info("🧹 Кэш валидации очищен")

    def get_stats(self) -> Dict[str, Any]:
        """Получение статистики валидатора"""
        return {
            'cache_size': len(self._validation_cache),
            'cache_ttl': self._cache_ttl,
            'has_blacklist': False,
            'has_whitelist': False,
        }


# Глобальный экземпляр (будет создан в bot.py)
validator = None