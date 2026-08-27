# trading_bot/analysis/instrument_filter.py
"""Фильтрация низколиквидных и OTC инструментов - ТОЛЬКО ЧЕРЕЗ API"""

import os
from typing import Dict, Any, Tuple, List, Optional
from datetime import datetime, timedelta, timezone

from trading_bot.logger import info, warning, debug, error
from trading_bot.config import config

MOSCOW_TZ = timezone(timedelta(hours=3))


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


class InstrumentFilter:
    """
    Фильтр для исключения низколиквидных и OTC инструментов
    ВСЕ проверки через API - НИКАКИХ хардкодных списков
    """

    def __init__(self):
        # Кеши
        self._tradable_cache: Dict[str, Tuple[bool, str]] = {}
        self._tradable_cache_time: Dict[str, datetime] = {}
        self._otc_cache: Dict[str, bool] = {}
        self._otc_cache_time: Dict[str, datetime] = {}
        self._confirmation_cache: Dict[str, bool] = {}
        self._confirmation_cache_time: Dict[str, datetime] = {}
        self._figi_cache: Dict[str, str] = {}  # ticker -> figi
        self._figi_cache_time: Dict[str, datetime] = {}
        self.cache_ttl = 300  # 5 минут

        # Базовые пороги
        self.min_avg_volume = int(os.getenv('MIN_AVG_VOLUME', '10000'))
        self.min_volume_ratio = float(os.getenv('MIN_VOLUME_RATIO', '0.2'))
        self.max_spread_pct = float(os.getenv('MAX_SPREAD_PCT', '1.0'))
        self.min_daily_candles = 3 if getattr(config, 'is_otc_mode', False) else 5
        self.min_share_price = float(os.getenv('MIN_SHARE_PRICE', '1'))
        self.max_share_price = float(os.getenv('MAX_SHARE_PRICE', '2000'))

        # OTC пороги
        self.otc_min_avg_volume = int(os.getenv('OTC_MIN_AVG_VOLUME', '500'))  # было 3000
        self.otc_min_volume_ratio = float(os.getenv('OTC_MIN_VOLUME_RATIO', '0.05'))  # было 0.1
        self.otc_min_trade_amount = int(os.getenv('OTC_MIN_TRADE_AMOUNT', '50'))  # было 150

        # Биржевые пороги
        self.exchange_min_avg_volume = self.min_avg_volume
        self.exchange_min_volume_ratio = self.min_volume_ratio
        self.exchange_min_trade_amount = config.min_trade_amount

        info(f"🔧 InstrumentFilter инициализирован (все проверки через API)")
        info(f"   📊 Биржевой режим: мин.объём={self.exchange_min_avg_volume:,}")
        info(f"   🌙 OTC режим: мин.объём={self.otc_min_avg_volume:,}")
        info(f"   ⚠️ НЕТ хардкодных чёрных/белых списков - всё через API")

    def update_for_otc_mode(self, is_otc: bool):
        """Обновление параметров в зависимости от режима торгов"""
        if is_otc:
            self.min_avg_volume = self.otc_min_avg_volume
            self.min_volume_ratio = self.otc_min_volume_ratio
            config.min_trade_amount = self.otc_min_trade_amount
        else:
            self.min_avg_volume = self.exchange_min_avg_volume
            self.min_volume_ratio = self.exchange_min_volume_ratio
            config.min_trade_amount = self.exchange_min_trade_amount

    def _get_from_cache(self, cache: dict, cache_time: dict, key: str) -> Any:
        if key in cache and key in cache_time:
            if datetime.now(MOSCOW_TZ) - cache_time[key] < timedelta(seconds=self.cache_ttl):
                return cache[key]
        return None

    def _set_cache(self, cache: dict, cache_time: dict, key: str, value: Any):
        cache[key] = value
        cache_time[key] = datetime.now(MOSCOW_TZ)

    def _get_figi_by_ticker(self, ticker: str) -> Optional[str]:
        """Получение FIGI по тикеру с кэшированием"""
        ticker = ticker.upper()
        
        cached = self._get_from_cache(self._figi_cache, self._figi_cache_time, ticker)
        if cached is not None:
            return cached

        tbank = _get_tbank()
        try:
            all_shares = tbank.get_all_shares(limit=500)
            for stock in all_shares:
                if stock.get('ticker') == ticker:
                    figi = stock.get('figi')
                    if figi:
                        self._set_cache(self._figi_cache, self._figi_cache_time, ticker, figi)
                        return figi
        except Exception as e:
            debug(f"Ошибка получения FIGI для {ticker}: {e}")
        
        return None

    def _get_candles_direct(self, ticker: str, days: int = 5) -> List[Tuple[float, float]]:
        """Прямое получение свечей через T-Bank API (обход CandleBuilder)"""
        tbank = _get_tbank()
        figi = self._get_figi_by_ticker(ticker)
        
        if not figi:
            debug(f"⚠️ Не найден FIGI для {ticker}")
            return []
        
        try:
            candles = tbank.get_candles(figi, days=days, interval_minutes=5)
            return candles
        except Exception as e:
            debug(f"Ошибка получения свечей для {ticker}: {e}")
            return []

    def is_instrument_tradable(self, figi: str, ticker: str = None) -> Tuple[bool, str]:
        """
        Проверка доступности инструмента для торговли через API
        """
        cached = self._get_from_cache(self._tradable_cache, self._tradable_cache_time, figi)
        if cached is not None:
            return cached

        tbank = _get_tbank()

        try:
            status = tbank.get_trading_status(figi)
            
            if not status:
                result = (False, "не удалось получить статус торгов")
                self._set_cache(self._tradable_cache, self._tradable_cache_time, figi, result)
                return result

            if not status.get('api_trade_available', False):
                result = (False, "API торговля недоступна")
                self._set_cache(self._tradable_cache, self._tradable_cache_time, figi, result)
                return result

            trading_status = status.get('trading_status', 0)
            
            # ✅ В OTC режиме разрешаем дополнительные статусы
            from trading_bot.config import config
            is_otc_mode = getattr(config, 'is_otc_mode', False)
            
            if is_otc_mode:
                # OTC режим: разрешаем статусы для торговли по выходным
                allowed_statuses = [5, 13, 14, 1]  # NORMAL, SESSION_OPEN, DEALER_NORMAL, NOT_AVAILABLE (OTC)
                # 1 = NOT_AVAILABLE_FOR_TRADING — в OTC режиме это означает, что биржа закрыта,
                # но OTC торговля может быть доступна
            else:
                # Биржевой режим: только основные статусы
                allowed_statuses = [5, 13, 14]

            if trading_status not in allowed_statuses:
                result = (False, f"торги приостановлены (статус {trading_status})")
                self._set_cache(self._tradable_cache, self._tradable_cache_time, figi, result)
                return result

            if tbank.is_confirmation_required(figi):
                result = (False, "требует подтверждения сделок")
                self._set_cache(self._tradable_cache, self._tradable_cache_time, figi, result)
                return result

            result = (True, "OK")
            self._set_cache(self._tradable_cache, self._tradable_cache_time, figi, result)
            return result

        except Exception as e:
            warning(f"Ошибка проверки доступности для {figi}: {e}")
            result = (False, f"ошибка API: {str(e)[:50]}")
            self._set_cache(self._tradable_cache, self._tradable_cache_time, figi, result)
            return result

    def is_otc_instrument(self, figi: str) -> bool:
        """
        Проверка OTC инструмента через API
        """
        cached = self._get_from_cache(self._otc_cache, self._otc_cache_time, figi)
        if cached is not None:
            return cached

        tbank = _get_tbank()

        try:
            status = tbank.get_trading_status(figi)
            if status:
                market_available = status.get('market_order_available', False)
                limit_available = status.get('limit_order_available', False)
                
                if not market_available and limit_available:
                    self._set_cache(self._otc_cache, self._otc_cache_time, figi, True)
                    return True

            all_shares = tbank.get_all_shares(limit=1000)
            for stock in all_shares:
                if stock.get('figi') == figi:
                    if stock.get('exchange') == 'INSTRUMENT_EXCHANGE_DEALER':
                        self._set_cache(self._otc_cache, self._otc_cache_time, figi, True)
                        return True
                    break

            self._set_cache(self._otc_cache, self._otc_cache_time, figi, False)
            return False

        except Exception as e:
            warning(f"Ошибка проверки OTC для {figi}: {e}")
            return False

    def check_liquidity(self, ticker: str, candles: List[Tuple[float, float]]) -> Tuple[bool, str]:
        """Проверка ликвидности инструмента по свечам"""
        if not candles or len(candles) < self.min_daily_candles:
            return False, f"недостаточно данных ({len(candles)} свечей)"

        volumes = [int(c[1]) for c in candles if c[1] > 0]
        if not volumes:
            return False, "нет данных об объёмах"

        avg_volume = sum(volumes) / len(volumes)

        if avg_volume < self.min_avg_volume:
            return False, f"средний объём {avg_volume:,.0f} < {self.min_avg_volume:,}"

        last_volume = volumes[-1] if volumes else 0
        if last_volume < avg_volume * self.min_volume_ratio:
            return False, f"последний объём {last_volume:,.0f} < {avg_volume:,.0f} * {self.min_volume_ratio:.1f}"

        return True, f"объём {avg_volume:,.0f}"

    def check_spread(self, figi: str) -> Tuple[bool, float, str]:
        """
        Проверка спреда через API
        """
        tbank = _get_tbank()
        
        try:
            # ✅ ИСПРАВЛЕНО: правильный вызов get_order_book
            orderbook = tbank.get_order_book(figi, depth=1)
            
            if not orderbook:
                return True, 0, "нет данных о стакане"

            bids = getattr(orderbook, 'bids', [])
            asks = getattr(orderbook, 'asks', [])
            
            if not bids or not asks:
                return True, 0, "нет данных о ценах"

            best_bid = bids[0].price if bids else 0
            best_ask = asks[0].price if asks else 0

            if best_bid <= 0 or best_ask <= 0:
                return True, 0, "нет данных о ценах"

            current_price = tbank.get_current_price(figi)
            if not current_price:
                current_price = (best_bid + best_ask) / 2

            spread_pct = (best_ask - best_bid) / current_price * 100

            if spread_pct > self.max_spread_pct:
                return False, spread_pct, f"спред {spread_pct:.2f}% > {self.max_spread_pct}%"

            return True, spread_pct, f"спред {spread_pct:.2f}%"

        except Exception as e:
            debug(f"Ошибка проверки спреда для {figi}: {e}")
            return True, 0, "ошибка проверки"

    def check_trading_quality(self, ticker: str) -> Tuple[bool, str]:
        """Проверка качества торговли через API"""
        ticker = ticker.upper()
        tbank = _get_tbank()

        try:
            all_shares = tbank.get_all_shares(limit=500)
            figi = None
            for stock in all_shares:
                if stock.get('ticker') == ticker:
                    figi = stock.get('figi')
                    break

            if not figi:
                return False, "FIGI не найден"

            available, reason = self.is_instrument_tradable(figi, ticker)
            if not available:
                return False, reason

            if self.is_otc_instrument(figi):
                return False, "OTC инструмент"

        except Exception as e:
            debug(f"Ошибка проверки качества для {ticker}: {e}")
            return False, f"ошибка API: {str(e)[:50]}"

        return True, "OK"

    def filter_candidates(self, candidates: List, is_otc_mode: bool = None) -> List:
        """Фильтрация списка кандидатов через API"""
        from trading_bot.config import config
        from trading_bot.logger import info, debug, warning

        if not candidates:
            return []

        from trading_bot.api.tbank_client import tbank

        if is_otc_mode is None:
            is_otc_mode = getattr(config, 'is_otc_mode', False)

        old_min_volume = self.min_avg_volume
        old_min_ratio = self.min_volume_ratio
        old_min_trade = config.min_trade_amount

        stats = {
            'total': len(candidates),
            'api_blocked': 0,
            'confirmation_required': 0,
            'otc': 0,
            'low_liquidity': 0,
            'wide_spread': 0,
            'price_out_of_range': 0,
            'passed': 0
        }

        filtered = []

        try:
            if is_otc_mode:
                self.min_avg_volume = self.otc_min_avg_volume
                self.min_volume_ratio = self.otc_min_volume_ratio
                config.min_trade_amount = self.otc_min_trade_amount
                debug(f"🌙 Фильтрация в OTC режиме")
            else:
                self.min_avg_volume = self.exchange_min_avg_volume
                self.min_volume_ratio = self.exchange_min_volume_ratio
                config.min_trade_amount = self.exchange_min_trade_amount
                debug(f"🏛️ Фильтрация в биржевом режиме")

            for cand in candidates:
                ticker = cand.ticker.upper()
                figi = cand.figi

                # 1. Проверка доступности через API
                available, reason = self.is_instrument_tradable(figi, ticker)
                if not available:
                    stats['api_blocked'] += 1
                    debug(f"   ⏭️ {ticker}: API запретил - {reason}")
                    continue

                # 2. Проверка подтверждения
                if tbank.is_confirmation_required(figi):
                    stats['confirmation_required'] += 1
                    debug(f"   ⏭️ {ticker}: требует подтверждения сделок")
                    continue

                # ✅ 3. В OTC режиме НЕ отсеиваем OTC инструменты
                # В OTC режиме мы как раз хотим торговать OTC инструментами!
                if not is_otc_mode and self.is_otc_instrument(figi):
                    stats['otc'] += 1
                    debug(f"   ⏭️ {ticker}: OTC инструмент (отсеиваем только в биржевом режиме)")
                    continue

                # 4. Проверка цены
                if cand.price <= 0 or cand.price > 50000:
                    stats['price_out_of_range'] += 1
                    debug(f"   ⏭️ {ticker}: цена вне диапазона ({cand.price:.2f}₽)")
                    continue

                # 5. Проверка ликвидности - ОСЛАБЛЯЕМ В OTC РЕЖИМЕ
                try:
                    candles = self._get_candles_for_candidate(cand)
                    if candles and len(candles) >= self.min_daily_candles:
                        volumes = [int(c[1]) for c in candles if c[1] > 0]
                        if volumes:
                            avg_volume = sum(volumes) / len(volumes)
                            # ✅ В OTC режиме более мягкий порог
                            min_vol = self.otc_min_avg_volume if is_otc_mode else self.min_avg_volume
                            if avg_volume < min_vol:
                                stats['low_liquidity'] += 1
                                debug(f"   ⏭️ {ticker}: низкая ликвидность ({avg_volume:,.0f} < {min_vol:,})")
                                continue
                        else:
                            stats['low_liquidity'] += 1
                            debug(f"   ⏭️ {ticker}: нет данных об объёмах")
                            continue
                    else:
                        stats['low_liquidity'] += 1
                        debug(f"   ⏭️ {ticker}: недостаточно данных ({len(candles) if candles else 0} свечей)")
                        continue
                except Exception as e:
                    debug(f"   ⏭️ {ticker}: ошибка проверки ликвидности - {e}")
                    continue

                # 6. Проверка спреда
                try:
                    spread_ok, spread_pct, spread_reason = self.check_spread(figi)
                    if not spread_ok:
                        stats['wide_spread'] += 1
                        debug(f"   ⏭️ {ticker}: широкий спред ({spread_pct:.2f}%)")
                        continue
                except Exception as e:
                    debug(f"   ⏭️ {ticker}: ошибка проверки спреда - {e}")
                    continue

                stats['passed'] += 1
                filtered.append(cand)

        except Exception as e:
            error(f"❌ Ошибка в filter_candidates: {e}")
            import traceback
            error(traceback.format_exc())
        finally:
            self.min_avg_volume = old_min_volume
            self.min_volume_ratio = old_min_ratio
            config.min_trade_amount = old_min_trade

        if stats['passed'] < stats['total']:
            info(f"\n📊 ФИЛЬТРАЦИЯ ИНСТРУМЕНТОВ (через API):")
            info(f"   📥 Всего: {stats['total']}")
            if stats['api_blocked'] > 0:
                info(f"   🚫 API запретил: {stats['api_blocked']}")
            if stats['confirmation_required'] > 0:
                info(f"   🔐 Требуют подтверждения: {stats['confirmation_required']}")
            if stats['otc'] > 0:
                info(f"   🌙 OTC: {stats['otc']}")
            if stats['low_liquidity'] > 0:
                info(f"   💧 Низкая ликвидность: {stats['low_liquidity']}")
            if stats['wide_spread'] > 0:
                info(f"   📏 Широкий спред: {stats['wide_spread']}")
            if stats['price_out_of_range'] > 0:
                info(f"   💰 Цена вне диапазона: {stats['price_out_of_range']}")
            if stats['passed'] > 0:
                info(f"   ✅ Прошли: {stats['passed']}")
        else:
            info(f"✅ Все {stats['passed']} инструментов прошли фильтрацию")

        return filtered

    def check_liquidity_with_thresholds(self, ticker: str, candles: List[Tuple[float, float]],
                                        min_volume: int, min_ratio: float) -> Tuple[bool, str]:
        if not candles or len(candles) < self.min_daily_candles:
            return False, f"недостаточно данных ({len(candles)} свечей)"

        volumes = [int(c[1]) for c in candles if c[1] > 0]
        if not volumes:
            return False, "нет данных об объёмах"

        avg_volume = sum(volumes) / len(volumes)

        if avg_volume < min_volume:
            return False, f"средний объём {avg_volume:,.0f} < {min_volume:,}"

        last_volume = volumes[-1] if volumes else 0
        if last_volume < avg_volume * min_ratio:
            return False, f"последний объём {last_volume:,.0f} < {avg_volume:,.0f} * {min_ratio:.1f}"

        return True, f"объём {avg_volume:,.0f}"

    def get_blocked_reason(self, ticker: str) -> str:
        tbank = _get_tbank()
        
        try:
            all_shares = tbank.get_all_shares(limit=500)
            figi = None
            for stock in all_shares:
                if stock.get('ticker') == ticker.upper():
                    figi = stock.get('figi')
                    break

            if figi:
                available, reason = self.is_instrument_tradable(figi, ticker)
                if not available:
                    return reason

                if self.is_otc_instrument(figi):
                    return "OTC инструмент"

        except Exception:
            pass

        return ""

    def get_stats(self) -> Dict[str, Any]:
        return {
            'min_avg_volume': self.min_avg_volume,
            'min_volume_ratio': self.min_volume_ratio,
            'max_spread_pct': self.max_spread_pct,
            'otc_cache_size': len(self._otc_cache),
            'tradable_cache_size': len(self._tradable_cache),
            'confirmation_cache_size': len(self._confirmation_cache),
            'figi_cache_size': len(self._figi_cache),
            'has_blacklist': False,
            'has_whitelist': False,
        }

    def _get_candles_for_candidate(self, cand) -> List[Tuple[float, float]]:
        """
        Получение свечей для кандидата
        Приоритет: T-Invest API, затем MOEX
        """
        tbank = _get_tbank()
        ticker = getattr(cand, 'ticker', 'unknown')
        figi = getattr(cand, 'figi', None)
        
        # ✅ Если есть FIGI — пробуем напрямую
        if figi:
            try:
                debug(f"📊 T-Invest: запрос свечей для {ticker} (FIGI={figi})")
                candles = tbank.get_candles(instrument_id=figi, days=5, interval_minutes=5)
                if candles:
                    info(f"✅ T-Invest: получено {len(candles)} свечей для {ticker}")
                    return candles
                else:
                    debug(f"⚠️ T-Invest: нет свечей для {ticker}")
            except Exception as e:
                debug(f"⚠️ T-Invest ошибка для {ticker}: {e}")
        
        # Если FIGI нет — пробуем найти
        if not figi:
            try:
                all_shares = tbank.get_all_shares(limit=500)
                for stock in all_shares:
                    if stock.get('ticker') == ticker:
                        figi = stock.get('figi')
                        break
                if figi:
                    debug(f"📊 T-Invest: найден FIGI={figi} для {ticker}")
                    candles = tbank.get_candles(instrument_id=figi, days=5, interval_minutes=5)
                    if candles:
                        info(f"✅ T-Invest: получено {len(candles)} свечей для {ticker}")
                        return candles
            except Exception as e:
                debug(f"⚠️ T-Invest ошибка поиска FIGI для {ticker}: {e}")
        
        # Fallback: MOEX
        try:
            from trading_bot.core.moex_sync_fetcher import moex_sync
            debug(f"📊 MOEX fallback для {ticker}")
            candles = moex_sync.get_candles(ticker, interval_minutes=5, days=5)
            if candles:
                info(f"✅ MOEX: получено {len(candles)} свечей для {ticker}")
                return candles
        except Exception as e:
            debug(f"⚠️ MOEX ошибка для {ticker}: {e}")
        
        return []

    # trading_bot/analysis/instrument_filter.py

    def is_confirmation_required(self, figi: str, ticker: str = None) -> bool:
        """
        ДИНАМИЧЕСКАЯ проверка, требует ли инструмент подтверждения сделок (30240)

        Проверяет через API:
        1. Статус торгов (DEALER_NORMAL_TRADING = 14 → НЕ требует)
        2. Доступность рыночных заявок
        3. Тип инструмента (обычные vs OTC)
        4. Статус API торговли

        Args:
            figi: FIGI инструмента
            ticker: Тикер (для логирования)

        Returns:
            bool: True если требует подтверждения
        """
        try:
            tbank = _get_tbank()

            # ========== 1. ПОЛУЧАЕМ ТОРГОВЫЙ СТАТУС ==========
            status = tbank.get_trading_status(figi)
            if not status:
                debug(f"⚠️ Не удалось получить статус для {ticker or figi}")
                return False

            trading_status = status.get('trading_status', 0)

            # ========== 2. DEALER_NORMAL_TRADING (14) — НЕ ТРЕБУЕТ ==========
            if trading_status == 14:
                debug(f"✅ {ticker or figi}: DEALER_NORMAL_TRADING — подтверждение НЕ требуется")
                return False

            # ========== 3. NORMAL_TRADING (5) — МОЖЕТ ТРЕБОВАТЬ ==========
            if trading_status == 5:
                # Проверяем доступность рыночных заявок
                market_available = status.get('market_order_available', False)
                limit_available = status.get('limit_order_available', False)

                # Если рыночные НЕ доступны, но лимитные доступны — OTC/дилер
                if not market_available and limit_available:
                    debug(f"⚠️ {ticker or figi}: только лимитные заявки — требует подтверждения")
                    return True

                # Если ни рыночные, ни лимитные не доступны
                if not market_available and not limit_available:
                    debug(f"⚠️ {ticker or figi}: заявки недоступны — требует подтверждения")
                    return True

                # Если рыночные доступны → проверяем API торговлю
                api_available = status.get('api_trade_available', False)
                if not api_available:
                    debug(f"⚠️ {ticker or figi}: API торговля недоступна — требует подтверждения")
                    return True

                # Дополнительная проверка: инструмент может быть OTC даже при статусе 5
                # Проверяем по FIGI через список акций
                is_otc = self._is_otc_instrument(figi)
                if is_otc:
                    debug(f"⚠️ {ticker or figi}: OTC инструмент — требует подтверждения")
                    return True

            # ========== 4. ДРУГИЕ СТАТУСЫ ==========
            # CLOSING_AUCTION (13) — не требует, но лучше проверить
            if trading_status == 13:
                api_available = status.get('api_trade_available', False)
                if api_available:
                    return False
                return True

            # ========== 5. ПО УМОЛЧАНИЮ ==========
            # Если статус неизвестный — пробуем проверить через доступность заявок
            if not status.get('market_order_available', False) and not status.get('limit_order_available', False):
                return True

            return False

        except Exception as e:
            debug(f"Ошибка проверки подтверждения для {ticker or figi}: {e}")
            return False  # В случае ошибки считаем, что подтверждение не требуется

    def _is_otc_instrument(self, figi: str) -> bool:
        """
        Проверка, является ли инструмент OTC (внебиржевым)
        """
        try:
            tbank = _get_tbank()
            # Получаем информацию об инструменте
            instrument = tbank.get_instrument_by_figi(figi)
            if instrument:
                # Проверяем по типу биржи
                if instrument.get('exchange') == 'INSTRUMENT_EXCHANGE_DEALER':
                    return True
                # Проверяем по признаку квал. инвестора
                if instrument.get('for_qual_investor_flag', False):
                    return True
            return False
        except Exception:
            return False

    def clear_cache(self):
        self._tradable_cache.clear()
        self._tradable_cache_time.clear()
        self._otc_cache.clear()
        self._otc_cache_time.clear()
        self._confirmation_cache.clear()
        self._confirmation_cache_time.clear()
        self._figi_cache.clear()
        self._figi_cache_time.clear()
        info("🧹 Кеш фильтра очищен")


# Глобальный экземпляр
instrument_filter = InstrumentFilter()