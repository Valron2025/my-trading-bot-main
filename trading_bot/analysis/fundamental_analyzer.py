# trading_bot/analysis/fundamental_analyzer.py
"""Фундаментальный анализатор - РЕФАКТОРИНГ ВЕРСИЯ 3.0
- Выделен MoexClient для HTTP-запросов
- Параллельные запросы через asyncio.gather()
- Чёткое разделение парсинга и HTTP-логики.
"""

import asyncio
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any

from trading_bot.logger import get_logger

log = get_logger(__name__)

# Импорт yfinance с обработкой ошибок
try:
    import yfinance as yf
    YFINANCE_AVAILABLE = True
    log.success("✅ Yahoo Finance загружен")
except ImportError:
    yf = None
    YFINANCE_AVAILABLE = False
    log.warning("⚠️ yfinance не установлен")


# ========================================================================
# 1. МОДЕЛИ ДАННЫХ
# ========================================================================


@dataclass
class FundamentalMetrics:
    """Фундаментальные метрики."""

    ticker: str
    name: str
    pe_ratio: float = 0.0
    pb_ratio: float = 0.0
    roe: float = 0.0
    dividend_yield: float = 0.0
    market_cap: float = 0.0
    volume_today: float = 0.0
    value_today_rub: float = 0.0
    data_source: str = "unknown"
    fetched_at: datetime | None = None
    _cached_score: float | None = None

    @property
    def has_valid_data(self) -> bool:
        return (0.1 < self.pe_ratio < 100) or (0.1 < self.pb_ratio < 20) or (0.1 < self.roe < 100)

    @property
    def overall_score(self) -> float:
        if self._cached_score is not None:
            return self._cached_score

        if self.has_valid_data:
            score = (
                self._value_score() * 0.30
                + self._quality_score() * 0.30
                + self._liquidity_score() * 0.40
            )
        else:
            score = self._liquidity_score()

        self._cached_score = max(0.0, min(100.0, float(score)))
        return self._cached_score

    def _value_score(self) -> float:
        score = 50.0
        if 0 < self.pe_ratio < 10:
            score += 20.0
        elif 10 <= self.pe_ratio < 15:
            score += 10.0
        elif 15 <= self.pe_ratio < 20:
            score -= 5.0
        elif self.pe_ratio >= 20:
            score -= 15.0

        if 0 < self.pb_ratio < 1:
            score += 15.0
        elif 1 <= self.pb_ratio < 2:
            score += 5.0
        elif self.pb_ratio > 3:
            score -= 10.0

        return max(0.0, min(100.0, score))

    def _quality_score(self) -> float:
        score = 50.0
        if self.roe > 25:
            score += 20.0
        elif self.roe > 15:
            score += 10.0
        elif 0 < self.roe < 5:
            score -= 10.0
        return max(0.0, min(100.0, score))

    def _liquidity_score(self) -> float:
        score = 50.0
        if self.value_today_rub > 50_000_000:
            score += 30.0
        elif self.value_today_rub > 10_000_000:
            score += 15.0
        elif self.value_today_rub > 5_000_000:
            score += 5.0
        elif self.value_today_rub < 1_000_000:
            score -= 20.0
        return max(0.0, min(100.0, score))

    def recommendation(self) -> tuple[str, float]:
        score = self.overall_score
        if score >= 70:
            return ("STRONG_BUY", score)
        elif score >= 55:
            return ("BUY", score)
        elif score >= 40:
            return ("HOLD", score)
        elif score >= 25:
            return ("SELL", score)
        else:
            return ("STRONG_SELL", score)

    def to_dict(self) -> dict[str, Any]:
        rec, _ = self.recommendation()
        return {
            "ticker": self.ticker,
            "name": self.name,
            "pe_ratio": self.pe_ratio,
            "pb_ratio": self.pb_ratio,
            "roe": self.roe,
            "dividend_yield": self.dividend_yield,
            "market_cap": self.market_cap,
            "value_today_rub": self.value_today_rub,
            "overall_score": self.overall_score,
            "recommendation": rec,
            "data_source": self.data_source,
        }


@dataclass
class FundamentalSignal:
    """Сигнал на основе фундаментального анализа."""

    ticker: str
    action: str
    confidence: float
    metrics: FundamentalMetrics
    impact_on_score: int
    reasons: list[str]
    timestamp: datetime = field(default_factory=datetime.now)


# ========================================================================
# 2. HTTP КЛИЕНТ ДЛЯ MOEX
# ========================================================================


class MoexHttpClient:
    """Клиент для HTTP-запросов к MOEX."""

    BASE_URL = "https://iss.moex.com/iss"

    def __init__(self, timeout: int = 30, max_retries: int = 3):
        self.timeout = timeout
        self.max_retries = max_retries
        self._session = None

    async def _get_session(self):
        import aiohttp

        if self._session is None:
            self._session = aiohttp.ClientSession()
        return self._session

    async def get_json(self, endpoint: str, params: dict | None = None) -> dict | None:
        import aiohttp

        url = f"{self.BASE_URL}/{endpoint}"
        session = await self._get_session()

        for attempt in range(self.max_retries):
            try:
                async with session.get(
                    url,
                    params=params,
                    timeout=aiohttp.ClientTimeout(total=self.timeout),
                ) as resp:
                    if resp.status == 200:
                        return await resp.json()
                    log.debug(f"MOEX HTTP {resp.status} для {endpoint}")
                    return None
            except TimeoutError:
                log.debug(f"⏰ Таймаут MOEX {endpoint} (попытка {attempt + 1})")
                await asyncio.sleep(1.0 * (attempt + 1))
            except Exception as e:
                log.debug(f"⚠️ Ошибка MOEX {endpoint}: {e}")
                await asyncio.sleep(1.0 * (attempt + 1))

        return None

    async def close(self):
        """Закрытие HTTP сессии."""
        if self._session:
            await self._session.close()
            self._session = None


# ========================================================================
# 3. ПАРСЕРЫ ДАННЫХ MOEX
# ========================================================================


class MoexDataParser:
    """Парсеры для данных MOEX."""

    @staticmethod
    def parse_marketdata(data: dict | None) -> dict[str, float]:
        result = {}
        if not data or "marketdata" not in data:
            return result

        md = data["marketdata"]
        cols = md.get("columns", [])
        rows = md.get("data", [])

        if not rows:
            return result

        row = rows[0]
        for i, col in enumerate(cols):
            if i >= len(row):
                continue
            val = row[i]
            if not val or val == "null":
                continue
            try:
                v = float(val)
                if col == "VOLTODAY":
                    result["volume_today"] = v
                elif col == "VALTODAY_RUR":
                    result["value_today_rub"] = v
                elif col == "ISSUECAPITALIZATION":
                    result["market_cap"] = v
            except (ValueError, TypeError):
                continue

        return result

    @staticmethod
    def parse_statistics(data: dict | None) -> dict[str, float]:
        result = {}
        if not data or "statistics" not in data:
            return result

        stats = data["statistics"]
        cols = stats.get("columns", [])
        rows = stats.get("data", [])

        if not rows:
            return result

        row = rows[0]
        for i, col in enumerate(cols):
            if i >= len(row):
                continue
            val = row[i]
            if not val or val == "null":
                continue
            try:
                v = float(val)
                if col == "PE" and 0 < v < 100:
                    result["pe_ratio"] = v
                elif col == "PB" and 0 < v < 20:
                    result["pb_ratio"] = v
                elif col == "ROE" and 0 < abs(v) < 100:
                    result["roe"] = v * 100 if abs(v) < 1 else v
                elif col == "DIV_YIELD" and 0 < v < 50:
                    result["dividend_yield"] = v
            except (ValueError, TypeError):
                continue

        return result

    @staticmethod
    def parse_analytics(data: dict | None) -> dict[str, float]:
        result = {}
        if not data or "analytics" not in data:
            return result

        analytics = data["analytics"]
        cols = analytics.get("columns", [])
        rows = analytics.get("data", [])

        if not rows:
            return result

        row = rows[0]
        for i, col in enumerate(cols):
            if i >= len(row):
                continue
            val = row[i]
            if not val or val == "null":
                continue
            try:
                v = float(val)
                if col == "pe_ratio" and 0 < v < 100:
                    result["pe_ratio"] = v
                elif col == "pb_ratio" and 0 < v < 20:
                    result["pb_ratio"] = v
                elif col == "roe" and 0 < v < 100:
                    result["roe"] = v
            except (ValueError, TypeError):
                continue

        return result


# ========================================================================
# 4. ОСНОВНОЙ КЛАСС
# ========================================================================


class FundamentalAnalyzer:
    """Фундаментальный анализатор - РЕФАКТОРИНГ."""

    SCORE_IMPACT = {"STRONG_BUY": 5, "BUY": 3, "HOLD": 0, "SELL": -3, "STRONG_SELL": -5}

    def __init__(self, enable_cache: bool = True, cache_ttl_hours: int = 12):
        self.enabled = True
        self._cache_ttl = timedelta(hours=cache_ttl_hours)
        self._cache: dict[str, tuple[FundamentalMetrics, datetime]] = {}
        self._moex_client = MoexHttpClient()
        self._parser = MoexDataParser()

        self.stats = {
            "total_requests": 0,
            "cache_hits": 0,
            "cache_misses": 0,
            "moex_errors": 0,
            "yahoo_hits": 0,
            "last_update": None,
        }

        log.info("📊 FundamentalAnalyzer инициализирован")

    async def fetch_metrics(
        self, ticker: str, force_refresh: bool = False
    ) -> FundamentalMetrics | None:
        if not self.enabled:
            return None

        ticker = ticker.upper()
        now = datetime.now()

        if not force_refresh and ticker in self._cache:
            metrics, timestamp = self._cache[ticker]
            if (now - timestamp).total_seconds() < self._cache_ttl.total_seconds():
                if metrics.has_valid_data:
                    self.stats["cache_hits"] += 1
                    return metrics
                del self._cache[ticker]

        self.stats["cache_misses"] += 1
        self.stats["total_requests"] += 1

        metrics = await self._fetch_combined_data(ticker)

        if metrics and metrics.has_valid_data:
            self._cache[ticker] = (metrics, now)
            self.stats["last_update"] = now

        return metrics

    async def _fetch_combined_data(self, ticker: str) -> FundamentalMetrics | None:
        ticker_upper = ticker.upper()
        metrics = FundamentalMetrics(ticker=ticker_upper, name=ticker_upper)

        moex_tasks = [
            self._fetch_market_data(ticker),
            self._fetch_statistics(ticker_upper),
            self._fetch_analytics(ticker_upper),
        ]

        moex_results = await asyncio.gather(*moex_tasks, return_exceptions=True)

        for result in moex_results:
            if isinstance(result, Exception):
                self.stats["moex_errors"] += 1
                log.debug(f"MOEX ошибка: {result}")
                continue

            if not result or not isinstance(result, dict):
                continue

            if "market_cap" in result:
                metrics.market_cap = float(result.get("market_cap", 0))
            if "volume_today" in result:
                metrics.volume_today = float(result.get("volume_today", 0))
            if "value_today_rub" in result:
                metrics.value_today_rub = float(result.get("value_today_rub", 0))

            if result.get("pe_ratio", 0) > 0 and metrics.pe_ratio == 0:
                metrics.pe_ratio = float(result["pe_ratio"])
            if result.get("pb_ratio", 0) > 0 and metrics.pb_ratio == 0:
                metrics.pb_ratio = float(result["pb_ratio"])
            if result.get("roe", 0) > 0 and metrics.roe == 0:
                metrics.roe = float(result["roe"])
            if result.get("dividend_yield", 0) > 0 and metrics.dividend_yield == 0:
                metrics.dividend_yield = float(result["dividend_yield"])

        if not metrics.has_valid_data and YFINANCE_AVAILABLE:
            yahoo_data = await self._fetch_from_yahoo(ticker_upper)
            if yahoo_data:
                self.stats["yahoo_hits"] += 1
                metrics.data_source = "Yahoo Finance"
                self._apply_yahoo_data(metrics, yahoo_data)

        if metrics.has_valid_data and metrics.data_source == "unknown":
            metrics.data_source = "MOEX"

        metrics.fetched_at = datetime.now()

        if metrics.has_valid_data:
            self._log_metrics(ticker, metrics)
            return metrics

        return None

    async def _fetch_market_data(self, ticker: str) -> dict | None:
        endpoint = f"engines/stock/markets/shares/boards/TQBR/securities/{ticker}.json"
        params = {"iss.meta": "off", "iss.only": "marketdata,securities"}
        data = await self._moex_client.get_json(endpoint, params)
        return self._parser.parse_marketdata(data)

    async def _fetch_statistics(self, ticker: str) -> dict | None:
        endpoint = f"statistics/engines/stock/markets/shares/securities/{ticker}.json"
        data = await self._moex_client.get_json(endpoint)
        return self._parser.parse_statistics(data)

    async def _fetch_analytics(self, ticker: str) -> dict | None:
        endpoint = f"statistics/engines/stock/markets/shares/securities/{ticker}/analytics.json"
        data = await self._moex_client.get_json(endpoint)
        return self._parser.parse_analytics(data)

    async def _fetch_from_yahoo(self, ticker: str) -> dict | None:
        if not YFINANCE_AVAILABLE:
            return None

        yf_ticker = f"{ticker}.ME" if not ticker.endswith(".ME") else ticker

        try:
            loop = asyncio.get_running_loop()
            result = await loop.run_in_executor(None, self._get_yahoo_data_sync, yf_ticker)
            return result
        except Exception as e:
            log.debug(f"Yahoo ошибка {ticker}: {e}")
            return None

    def _get_yahoo_data_sync(self, yf_ticker: str) -> dict | None:
        if not YFINANCE_AVAILABLE or yf is None:
            return None

        try:
            stock = yf.Ticker(yf_ticker)
            info = stock.info
            if not info:
                return None

            result = {}

            pe = info.get("trailingPE") or info.get("forwardPE")
            if pe and 0.1 < pe < 100:
                result["pe_ratio"] = float(pe)

            pb = info.get("priceToBook")
            if pb and 0.1 < pb < 20:
                result["pb_ratio"] = float(pb)

            roe = info.get("returnOnEquity")
            if roe:
                roe_val = float(roe) * 100
                if 0.1 < roe_val < 100:
                    result["roe"] = roe_val

            div = info.get("dividendYield")
            if div:
                div_val = float(div) * 100
                if 0.1 < div_val < 50:
                    result["dividend_yield"] = div_val

            return result if result else None
        except Exception:
            return None

    def _apply_yahoo_data(self, metrics: FundamentalMetrics, data: dict):
        if data.get("pe_ratio"):
            metrics.pe_ratio = float(data["pe_ratio"])
        if data.get("pb_ratio"):
            metrics.pb_ratio = float(data["pb_ratio"])
        if data.get("roe"):
            metrics.roe = float(data["roe"])
        if data.get("dividend_yield"):
            metrics.dividend_yield = float(data["dividend_yield"])

    def _log_metrics(self, ticker: str, metrics: FundamentalMetrics):
        log.info(f"\n{'─' * 50}")
        log.info(f"📊 ФУНДАМЕНТАЛЬНЫЕ ДАННЫЕ {ticker}:")
        log.info(f"   🔗 Источник: {metrics.data_source}")
        if metrics.pe_ratio > 0:
            log.info(f"   📊 P/E: {metrics.pe_ratio:.2f}")
        if metrics.pb_ratio > 0:
            log.info(f"   📊 P/B: {metrics.pb_ratio:.2f}")
        if metrics.roe > 0:
            log.info(f"   📊 ROE: {metrics.roe:.1f}%")
        log.info(f"   📈 SCORE: {metrics.overall_score:.0f} ({metrics.recommendation()[0]})")
        log.info(f"{'─' * 50}")

    async def analyze(
        self, ticker: str, technical_score: int = 0, force_refresh: bool = False
    ) -> FundamentalSignal | None:
        metrics = await self.fetch_metrics(ticker, force_refresh)
        if not metrics:
            return None

        action, confidence = metrics.recommendation()
        reasons = self._generate_reasons(metrics, action)
        impact = self.SCORE_IMPACT.get(action, 0)

        return FundamentalSignal(
            ticker=ticker,
            action=action,
            confidence=confidence / 100,
            metrics=metrics,
            impact_on_score=impact,
            reasons=reasons,
        )

    def _generate_reasons(self, metrics: FundamentalMetrics, action: str) -> list[str]:
        reasons = []

        if action in ["STRONG_BUY", "BUY"]:
            if metrics.pe_ratio > 0 and metrics.pe_ratio < 10:
                reasons.append(f"Низкий P/E ({metrics.pe_ratio:.1f})")
            if metrics.pb_ratio > 0 and metrics.pb_ratio < 1:
                reasons.append(f"Дисконт к балансу (P/B={metrics.pb_ratio:.2f})")
            if metrics.roe > 20:
                reasons.append(f"Высокая рентабельность (ROE={metrics.roe:.1f}%)")
            if metrics.value_today_rub > 50_000_000:
                reasons.append("Высокая ликвидность")

        elif action in ["STRONG_SELL", "SELL"]:
            if metrics.pe_ratio > 20:
                reasons.append(f"Высокий P/E ({metrics.pe_ratio:.1f})")
            if 0 < metrics.roe < 5:
                reasons.append(f"Низкая рентабельность (ROE={metrics.roe:.1f}%)")

        if not reasons:
            reasons.append("Нейтральные показатели")

        return reasons[:5]

    async def enhance_technical_signal(
        self, ticker: str, technical_score: int, technical_signals: list[str]
    ) -> tuple[int, list[str], dict[str, Any]]:
        if not self.enabled:
            return technical_score, technical_signals, {}

        fund_signal = await self.analyze(ticker, technical_score, force_refresh=True)
        if not fund_signal:
            return technical_score, technical_signals, {}

        new_score = technical_score + fund_signal.impact_on_score

        if (technical_score > 0 and new_score < 0) or (technical_score < 0 and new_score > 0):
            new_score = 0

        new_signals = technical_signals.copy()
        for reason in fund_signal.reasons:
            new_signals.append(f"📊 {reason}")

        log.info(f"📊 {ticker}: {fund_signal.action} | {technical_score} → {new_score}")

        return (
            new_score,
            new_signals,
            {
                "action": fund_signal.action,
                "confidence": fund_signal.confidence,
                "overall_score": fund_signal.metrics.overall_score,
                "pe_ratio": fund_signal.metrics.pe_ratio,
                "pb_ratio": fund_signal.metrics.pb_ratio,
                "roe": fund_signal.metrics.roe,
                "data_source": fund_signal.metrics.data_source,
            },
        )

    async def enhance_trading_decision(
        self, ticker: str, technical_score: int, technical_signals: list[str]
    ) -> tuple[int, list[str], dict[str, Any]]:
        return await self.enhance_technical_signal(
            ticker=ticker,
            technical_score=technical_score,
            technical_signals=technical_signals,
        )

    def clear_cache(self, ticker: str | None = None) -> int:
        if ticker:
            ticker_upper = ticker.upper()
            if ticker_upper in self._cache:
                del self._cache[ticker_upper]
                return 1
            return 0
        count = len(self._cache)
        self._cache.clear()
        return count

    def get_stats(self) -> dict[str, Any]:
        total = self.stats["cache_hits"] + self.stats["cache_misses"]
        hit_rate = (self.stats["cache_hits"] / total * 100) if total > 0 else 0.0
        return {
            "enabled": self.enabled,
            "cache_size": len(self._cache),
            "cache_hits": self.stats["cache_hits"],
            "cache_misses": self.stats["cache_misses"],
            "hit_rate": round(hit_rate, 1),
            "moex_errors": self.stats["moex_errors"],
            "yahoo_hits": self.stats["yahoo_hits"],
            "yahoo_available": YFINANCE_AVAILABLE,
        }


# Глобальный экземпляр
fundamental_analyzer = FundamentalAnalyzer()


async def enhance_trading_decision(
    ticker: str, current_score: int, technical_signals: list[str]
) -> tuple[int, list[str], dict[str, Any]]:
    return await fundamental_analyzer.enhance_trading_decision(
        ticker=ticker,
        technical_score=current_score,
        technical_signals=technical_signals,
    )


# ========================================================================
# 5. ВСПОМОГАТЕЛЬНАЯ ФУНКЦИЯ ДЛЯ ЗАКРЫТИЯ
# ========================================================================

async def close_analyzer():
    """Закрытие всех ресурсов анализатора."""
    await fundamental_analyzer._moex_client.close()