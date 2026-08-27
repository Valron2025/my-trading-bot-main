# trading_bot/analysis/fundamental_updater.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fundamental_updater.py - Автоматическое обновление фундаментальных данных
Ежедневное обновление мультипликаторов, сохранение истории.
"""

import asyncio
from typing import Any

from trading_bot.analysis.fundamental_analyzer import FundamentalAnalyzer, FundamentalMetrics
from trading_bot.analysis.fundamental_db import FundamentalDatabase
from trading_bot.logger import get_logger
from trading_bot.utils.time_utils import get_moscow_time

log = get_logger(__name__)


def sep(char: str = "=", length: int = 60) -> None:
    """Разделительная линия для вывода в консоль."""
    log.info(char * length)


class FundamentalUpdater:
    """Автоматическое обновление фундаментальных данных."""

    def __init__(
        self,
        db: FundamentalDatabase | None = None,
        analyzer: FundamentalAnalyzer | None = None,
    ):
        self.db = db if db is not None else FundamentalDatabase()
        self.analyzer = analyzer if analyzer is not None else FundamentalAnalyzer()

        self.base_watchlist = ["SBER", "GAZP", "LKOH", "ROSN", "TATN", "NVTK", "MGNT"]
        self.update_interval_hours = 24

        self.stats = {
            "total_updates": 0,
            "successful_updates": 0,
            "failed_updates": 0,
            "last_update": None,
        }

    def _get_dynamic_watchlist(self) -> list[str]:
        try:
            watchlist = list(self.db.get_all_current_multipliers().keys())
            if not watchlist:
                watchlist = self.base_watchlist.copy()
            return sorted(watchlist)
        except Exception as e:
            log.debug(f"Ошибка получения динамического watchlist: {e}")
            return self.base_watchlist.copy()

    async def update_ticker(self, ticker: str) -> FundamentalMetrics | None:
        try:
            metrics = await self.analyzer.fetch_metrics(ticker)

            if metrics:
                self.db.save_metrics(ticker, metrics, source="auto_update")
                log.success(
                    f"🔄 Обновлён {ticker}: Score={metrics.overall_score:.0f}, P/E={metrics.pe_ratio:.1f}"
                )
                return metrics
            else:
                log.error(f"❌ Не удалось обновить {ticker}")
                return None

        except Exception as e:
            log.error(f"❌ Ошибка обновления {ticker}: {e}")
            return None

    async def update_all(
        self, tickers: list[str] | None = None
    ) -> dict[str, FundamentalMetrics | None]:
        if tickers is None:
            tickers = self._get_dynamic_watchlist()

        sep("=")
        log.info(f"🔄 НАЧАЛО ОБНОВЛЕНИЯ ФУНДАМЕНТАЛЬНЫХ ДАННЫХ ({len(tickers)} тикеров)")
        sep("=")

        results = {}
        successful = 0

        for ticker in tickers:
            metrics = await self.update_ticker(ticker)
            results[ticker] = metrics
            if metrics:
                successful += 1
            await asyncio.sleep(0.5)

        self.stats["total_updates"] += 1
        self.stats["successful_updates"] = successful
        self.stats["failed_updates"] = len(tickers) - successful
        self.stats["last_update"] = get_moscow_time()

        sep("=")
        log.success(f"✅ ОБНОВЛЕНИЕ ЗАВЕРШЕНО: {successful}/{len(tickers)} успешно")
        sep("=")

        await self._update_sector_multipliers(results)

        return results

    async def _update_sector_multipliers(self, results: dict[str, FundamentalMetrics | None]):
        sector_data = {
            "bank": {
                "tickers": ["SBER"],
                "multipliers": {"pe": [], "pb": [], "roe": [], "dividend_yield": []},
            },
            "oil": {
                "tickers": ["LKOH", "ROSN", "TATN"],
                "multipliers": {"pe": [], "pb": [], "roe": [], "dividend_yield": []},
            },
            "gas": {
                "tickers": ["GAZP", "NVTK"],
                "multipliers": {"pe": [], "pb": [], "roe": [], "dividend_yield": []},
            },
        }

        for sector, data in sector_data.items():
            for ticker in data["tickers"]:
                metrics = results.get(ticker)
                if metrics and hasattr(metrics, "pe_ratio") and metrics.pe_ratio > 0:
                    data["multipliers"]["pe"].append(metrics.pe_ratio)
                    data["multipliers"]["pb"].append(metrics.pb_ratio)
                    data["multipliers"]["roe"].append(metrics.roe)
                    data["multipliers"]["dividend_yield"].append(metrics.dividend_yield)

            if data["multipliers"]["pe"]:
                avg_multipliers = {
                    "pe": sum(data["multipliers"]["pe"]) / len(data["multipliers"]["pe"]),
                    "pb": sum(data["multipliers"]["pb"]) / len(data["multipliers"]["pb"]),
                    "roe": sum(data["multipliers"]["roe"]) / len(data["multipliers"]["roe"]),
                    "dividend_yield": sum(data["multipliers"]["dividend_yield"])
                    / len(data["multipliers"]["dividend_yield"]),
                    "payout_ratio": 45.0,
                }

                self.db.update_sector_multipliers(sector, avg_multipliers)
                log.debug(
                    f"📊 Обновлены мультипликаторы сектора {sector}: P/E={avg_multipliers['pe']:.1f}"
                )

    async def run_daily_update(self):
        log.info("⏰ Запуск ежедневного обновления фундаментальных данных")

        stale_tickers = self.db.get_stale_tickers()

        if stale_tickers:
            log.info(f"📋 Найдено устаревших тикеров: {len(stale_tickers)}")
            await self.update_all(stale_tickers)
        else:
            log.info("✅ Все тикеры актуальны, обновление не требуется")

    def get_update_report(self) -> dict[str, Any]:
        watchlist = self._get_dynamic_watchlist()
        report = {
            "stats": self.stats,
            "watchlist_size": len(watchlist),
            "watchlist": watchlist,
            "current_multipliers": self.db.get_all_current_multipliers(),
            "trends": {},
        }

        for ticker in watchlist:
            report["trends"][ticker] = self.db.get_trend(ticker)

        return report

    def print_report(self):
        sep("=")
        log.info("📊 ОТЧЁТ ПО ФУНДАМЕНТАЛЬНЫМ ДАННЫМ")
        sep("=")

        log.info("🔄 Статистика обновлений:")
        log.info(f"   Всего обновлений: {self.stats['total_updates']}")
        log.info(f"   Успешных: {self.stats['successful_updates']}")
        log.info(f"   Ошибок: {self.stats['failed_updates']}")
        if self.stats["last_update"]:
            log.info(
                f"   Последнее обновление: {self.stats['last_update'].strftime('%Y-%m-%d %H:%M:%S')}"
            )

        sep("-")
        log.info("📈 ТЕКУЩИЕ МУЛЬТИПЛИКАТОРЫ:")
        sep("-")

        current = self.db.get_all_current_multipliers()
        if current:
            for ticker, data in current.items():
                pe = data.get("pe_ratio", 0)
                pb = data.get("pb_ratio", 0)
                roe = data.get("roe", 0)
                div = data.get("dividend_yield", 0)
                log.info(f"   {ticker}: P/E={pe:.1f} | P/B={pb:.2f} | ROE={roe:.0f}% | Див={div:.1f}%")
        else:
            log.info("   Нет данных в БД")

        sep("-")
        log.info("📊 ТРЕНДЫ ФУНДАМЕНТАЛЬНЫХ ПОКАЗАТЕЛЕЙ:")
        sep("-")

        watchlist = self._get_dynamic_watchlist()
        has_trends = False
        for ticker in watchlist:
            trend = self.db.get_trend(ticker)
            if trend.get("trend") != "insufficient_data" and trend.get("trend"):
                has_trends = True
                arrow = "📈" if trend["trend"] == "improving" else "📉" if trend["trend"] == "deteriorating" else "➡️"
                log.info(f"   {ticker}: {arrow} {trend['trend']} (изменение: {trend.get('change_pct', 0):+.1f}%)")

        if not has_trends:
            log.info("   Недостаточно данных для анализа трендов")

        sep("=")

    async def start_scheduler(self, interval_hours: int = 24):
        log.info(f"🕐 Запуск планировщика фундаментальных данных (интервал: {interval_hours}ч)")

        while True:
            try:
                await self.run_daily_update()
                log.info(f"💤 Следующее обновление через {interval_hours} часов")
                await asyncio.sleep(interval_hours * 3600)

            except Exception as e:
                log.error(f"❌ Ошибка в планировщике: {e}")
                await asyncio.sleep(3600)


async def test_fundamental_updater():
    """Тест обновления фундаментальных данных с закрытием сессии."""
    sep("=")
    log.info("🧪 ТЕСТ ОБНОВЛЕНИЯ ФУНДАМЕНТАЛЬНЫХ ДАННЫХ")
    sep("=")

    updater = FundamentalUpdater()

    try:
        await updater.update_all()
        updater.print_report()

        sep("-")
        log.info("📜 ПРИМЕР ИСТОРИИ ДЛЯ SBER:")
        sep("-")

        history = updater.db.get_history("SBER", days=30)
        if history:
            for record in history[:5]:
                log.info(
                    f"   {record['fetched_date']}: Score={record['overall_score']:.0f}, P/E={record['pe_ratio']:.1f}")
        else:
            log.info("   Нет исторических данных")
    finally:
        # Закрываем сессию
        await updater.analyzer._moex_client.close()

    sep("=")
    log.success("✅ Тест завершён")


if __name__ == "__main__":
    asyncio.run(test_fundamental_updater())