# trading_bot/analysis/stock_scanner.py
# ПОЛНАЯ РАБОЧАЯ ВЕРСИЯ

import time
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock
from typing import List, Optional, Tuple, Dict, Any

from ..logger import info, success, warning, error, debug
from ..config import config
from ..models import StockCandidate, OrderSide, StockAnalysis


# ========== ГЛОБАЛЬНЫЙ ИМПОРТ ==========

def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


class StockScanner:
    """
    МАКСИМАЛЬНО БЫСТРЫЙ сканер
    - Минимум запросов к API
    - Агрессивное кэширование
    - Короткие таймауты
    """

    def __init__(self, bot):
        self.bot = bot
        
        # ЭКСТРЕННЫЕ НАСТРОЙКИ
        self._cache_ttl = 60
        self._max_parallel = 1
        self._price_timeout = 5
        self._analysis_timeout = 10
        self._batch_size = 2

        self._stocks_cache = None
        self._stocks_cache_time = 0

        # Кэш свечей
        self._candles_cache = {}
        self._candles_cache_lock = Lock()
        self._candles_cache_ttl = 30

        # Кэш торговой доступности
        self._tradable_cache = {}
        self._tradable_cache_time = 0
        self._tradable_cache_ttl = 600

        # Инициализация фильтра
        try:
            from trading_bot.analysis.instrument_filter import instrument_filter
            self._instrument_filter = instrument_filter
        except Exception as e:
            error(f"❌ Ошибка загрузки instrument_filter: {e}")
            self._instrument_filter = None

        # Position manager
        self._position_manager = None
        try:
            from trading_bot.risk.position_manager import position_manager
            self._position_manager = position_manager
        except ImportError:
            pass

        info(f"🔍 StockScanner ЭКСТРЕННЫЙ (workers={self._max_parallel}, batch={self._batch_size})")

    def _get_candles_fast(self, ticker: str, interval: int, days: int) -> Optional[List]:
        """МАКСИМАЛЬНО БЫСТРОЕ получение свечей с кэшем"""
        cache_key = f"{ticker}_{interval}_{days}"
        
        with self._candles_cache_lock:
            if cache_key in self._candles_cache:
                cached_data, cached_time = self._candles_cache[cache_key]
                if time.time() - cached_time < self._candles_cache_ttl:
                    return cached_data

        try:
            from trading_bot.analysis.technical_analyzer import analyzer
            
            candles = analyzer.fetch_candles(ticker, interval_minutes=interval, days=days)
            
            if candles and len(candles) >= 10:
                with self._candles_cache_lock:
                    self._candles_cache[cache_key] = (candles, time.time())
                return candles
            return None
                
        except Exception as e:
            debug(f"Ошибка свечей {ticker}: {e}")
            return None

    def scan(self, available_funds: float, force_refresh: bool = False) -> List[StockCandidate]:
        """Автоматический поиск доступных акций - ПАРАЛЛЕЛЬНЫЙ режим"""
        
        # ✅ ДОБАВИТЬ СИНХРОНИЗАЦИЮ ПЕРЕД СКАНИРОВАНИЕМ
        try:
            from trading_bot.risk.position_manager import position_manager
            position_manager.sync_with_broker()
            info("🔄 Позиции синхронизированы перед сканированием")
        except Exception as e:
            debug(f"Ошибка синхронизации: {e}")
            
        start_time = time.time()
        
        info(f"🔍 scan() funds={available_funds:.2f}₽")

        try:
            _, total_capital, _ = _get_tbank().get_available_funds()
        except Exception:
            total_capital = available_funds

        # Проверка кэша
        now = time.time()
        if not force_refresh and self._stocks_cache is not None and (now - self._stocks_cache_time) < self._cache_ttl:
            if self._stocks_cache:
                info(f"📦 Кэш {len(self._stocks_cache)} кандидатов")
                return self._stocks_cache.copy()

        if total_capital < 1000:
            return []

        is_short_disabled = total_capital < 2000

        # Динамические фильтры
        if total_capital < 3000:
            max_lot_allowed = available_funds * 0.8
            min_price_filter = 1
            max_price_filter = 2000
        elif total_capital < 5000:
            max_lot_allowed = available_funds * 0.7
            min_price_filter = 1
            max_price_filter = 2000
        else:
            max_lot_allowed = available_funds * 0.7
            min_price_filter = getattr(config, 'min_share_price', 1)
            max_price_filter = getattr(config, 'max_share_price', 2000)

        # Получаем все акции
        try:
            all_shares = _get_tbank().get_all_shares(limit=1000)
            info(f"📊 {len(all_shares)} акций")
        except Exception as e:
            error(f"❌ Ошибка: {e}")
            return []

        # Быстрая фильтрация
        fast_filtered = self._fast_filter(all_shares, max_lot_allowed, min_price_filter, max_price_filter)
        info(f"   Фильтрация: {len(fast_filtered)} акций")

        if not fast_filtered:
            return []

        # Получение цен
        prices = self._get_prices_fast(fast_filtered)
        info(f"   Цены: {len(prices)} акций")

        if not prices:
            return []

        # ✅ АНАЛИЗ ПО МАЛЕНЬКИМ БАТЧАМ
        candidates = []
        
        for batch_idx in range(0, len(fast_filtered), self._batch_size):
            batch = fast_filtered[batch_idx:batch_idx + self._batch_size]
            
            # ✅ ПРАВИЛЬНО СОЗДАЁМ batch_prices
            batch_prices = {}
            for stock in batch:
                figi = stock.get('figi', '')
                if figi in prices:
                    batch_prices[figi] = prices[figi]
            
            # Фильтруем акции без цен
            batch_with_prices = [s for s in batch if s.get('figi', '') in batch_prices]
            
            if not batch_with_prices:
                continue

            batch_candidates = self._analyze_batch_fast(
                batch_with_prices, batch_prices, is_short_disabled,
                min_price_filter, max_price_filter
            )
            candidates.extend(batch_candidates)

        info(f"   Найдено: {len(candidates)} кандидатов")

        # Сортировка
        candidates.sort(key=lambda x: x.rank_score, reverse=True)

        if candidates:
            success(f"🏆 НАЙДЕНО: {len(candidates)}")
            for i, cand in enumerate(candidates[:3], 1):
                side_icon = "🔴 SHORT" if cand.side == OrderSide.SHORT else "🟢 LONG"
                info(f"   {i}. {side_icon} {cand.name[:25]} | {cand.price:.2f}₽ | score: {cand.analysis.score}")

        # Сохраняем кэш
        if candidates:
            self._stocks_cache = candidates
            self._stocks_cache_time = time.time()

        elapsed = time.time() - start_time
        info(f"⏱️ Сканирование: {elapsed:.1f}с")
        
        return candidates

    def _analyze_batch_fast(self, stocks: List[Dict], prices: Dict[str, float],
                            is_short_disabled: bool, min_price: float, 
                            max_price: float) -> List[StockCandidate]:
        """МАКСИМАЛЬНО БЫСТРЫЙ анализ батча"""
        candidates = []
        candidates_lock = threading.Lock()
        
        def analyze_one(stock_data: Dict) -> Optional[StockCandidate]:
            figi = stock_data.get('figi', '')
            ticker = stock_data.get('ticker', '')
            name = stock_data.get('name', '')
            lot = stock_data.get('lot', 1)

            if not figi:
                return None

            price = prices.get(figi)
            if not price or price <= 0:
                return None

            try:
                from trading_bot.analysis.technical_analyzer import analyzer

                # ТОЛЬКО 5-минутные свечи (1 день)
                candles = self._get_candles_fast(ticker, 5, 1)
                if not candles or len(candles) < 10:
                    return None

                # Быстрый анализ
                analysis = analyzer.analyze_stock_sync(
                    figi=figi,
                    name=name,
                    ticker=ticker,
                    is_backtest=False
                )

                # Упрощённый мульти-ТФ
                score = analysis.score
                
                # Проверяем 15-минутный ТФ (опционально)
                try:
                    candles_15m = self._get_candles_fast(ticker, 15, 1)
                    if candles_15m and len(candles_15m) >= 10:
                        tf_result = analyzer.analyze_timeframe(candles_15m, 15)
                        score = (score + tf_result['score']) / 2
                except Exception:
                    pass

                # Определяем сигнал
                if score >= 2:
                    side = OrderSide.LONG
                elif score <= -2 and not is_short_disabled:
                    side = OrderSide.SHORT
                else:
                    return None

                # ✅ ПРАВИЛЬНОЕ СОЗДАНИЕ КАНДИДАТА (полная версия)
                candidate = StockCandidate(
                    figi=figi,
                    name=name,
                    price=price,
                    lot=lot,
                    lot_price=price * lot,
                    analysis=analysis,
                    side=side,
                    ticker=ticker,
                    rank_score=int(abs(score) * 10)  # ✅ int
                )
                
                return candidate

            except Exception as e:
                debug(f"Ошибка {ticker}: {e}")
                return None

        # Параллельный анализ
        with ThreadPoolExecutor(max_workers=self._max_parallel) as executor:
            futures = {executor.submit(analyze_one, stock): stock for stock in stocks}
            
            for future in as_completed(futures, timeout=self._analysis_timeout):
                try:
                    result = future.result(timeout=8)
                    if result:
                        with candidates_lock:
                            candidates.append(result)
                except Exception:
                    pass

        return candidates

    def _fast_filter(self, all_shares: List[Dict], max_lot_allowed: float,
                     min_price: float, max_price: float) -> List[Dict]:
        """Ультра-быстрая фильтрация"""
        if not all_shares:
            return []

        filtered = []
        is_otc_mode = getattr(config, 'is_otc_mode', False)
        price_cache = {}

        for stock_data in all_shares[:200]:
            ticker = stock_data.get('ticker', '')
            figi = stock_data.get('figi', '')
            name = stock_data.get('name', '')

            if not figi:
                continue

            # Быстрые проверки
            if 'ЗПИФ' in name or 'ETF' in name or 'фонд' in name or ticker.endswith('P'):
                continue

            if stock_data.get('currency') != "rub":
                continue

            if not stock_data.get('api_trade_available', False):
                continue

            # Проверка 30240
            if self._instrument_filter:
                try:
                    if self._instrument_filter.is_confirmation_required(figi, ticker):
                        continue
                except Exception:
                    pass

            # Получение цены
            if figi not in price_cache:
                try:
                    price = _get_tbank().get_current_price(figi)
                    price_cache[figi] = price if price and price > 0 else None
                except Exception:
                    price_cache[figi] = None

            price = price_cache.get(figi)
            if not price:
                continue

            if price < min_price or price > max_price:
                continue

            lot = stock_data.get('lot', 1)
            if price * lot > max_lot_allowed:
                continue

            # OTC проверка
            if self._instrument_filter and not is_otc_mode:
                try:
                    if self._instrument_filter.is_otc_instrument(figi):
                        continue
                except Exception:
                    pass

            filtered.append(stock_data)

            if len(filtered) >= 20:
                break

        info(f"   _fast_filter: {len(filtered)} из {len(all_shares)}")
        return filtered

    def _get_prices_fast(self, stocks: List[Dict]) -> Dict[str, float]:
        """Быстрое получение цен"""
        prices = {}
        price_lock = Lock()

        def get_price(figi: str):
            try:
                price = _get_tbank().get_current_price(figi)
                return (figi, price if price and price > 0 else None)
            except Exception:
                return (figi, None)

        with ThreadPoolExecutor(max_workers=min(2, len(stocks))) as executor:
            futures = [executor.submit(get_price, s['figi']) for s in stocks]
            for future in futures:
                try:
                    figi, price = future.result(timeout=3)
                    if price:
                        with price_lock:
                            prices[figi] = price
                except Exception:
                    pass

        return prices


    def _is_tradable_cached(self, figi: str) -> Tuple[bool, str]:
        """Кэшированная проверка доступности"""
        now = time.time()
        if now - self._tradable_cache_time > self._tradable_cache_ttl:
            self._tradable_cache.clear()
            self._tradable_cache_time = now

        if figi in self._tradable_cache:
            return self._tradable_cache[figi]

        if self._instrument_filter:
            try:
                available, reason = self._instrument_filter.is_instrument_tradable(figi, None)
                self._tradable_cache[figi] = (available, reason)
                return available, reason
            except Exception:
                pass

        self._tradable_cache[figi] = (False, "Ошибка")
        return False, "Ошибка"

    def clear_cache(self):
        """Очистка кэша"""
        self._stocks_cache = None
        self._stocks_cache_time = 0
        self._tradable_cache.clear()
        self._tradable_cache_time = 0
        self._candles_cache.clear()
        info("🧹 Кэш очищен")