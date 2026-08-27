# trading_bot/analysis/fundamental_db.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fundamental_db.py - Работа с БД фундаментальных показателей
Сохранение истории, автоматическое обновление.

БЕЗОПАСНОСТЬ: Все SQL запросы используют параметризацию (placeholder ?)
для защиты от SQL инъекций.
"""

import sqlite3
from datetime import date
from typing import Any

from trading_bot.analysis.fundamental_analyzer import FundamentalMetrics
from trading_bot.logger import get_logger

log = get_logger(__name__)


class FundamentalDatabase:
    """Работа с БД фундаментальных показателей.

    БЕЗОПАСНОСТЬ:
    - Все запросы с пользовательскими данными используют параметризацию (?)
    - CREATE TABLE и CREATE INDEX используют фиксированные имена (безопасно)
    - INSERT с фиксированными значениями безопасен
    """

    MAX_TICKER_LENGTH = 50
    MAX_SECTOR_LENGTH = 50

    def __init__(self, db_path: str | None = None):
        if db_path is None:
            db_path = "trading_state.db"
        self.db_path = db_path
        self._init_tables()
        log.info(f"🗄️ FundamentalDatabase инициализирована: {db_path}")

    def _init_tables(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS fundamental_metrics_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticker TEXT NOT NULL,
                    fetched_date DATE NOT NULL,
                    pe_ratio REAL,
                    pb_ratio REAL,
                    ev_ebitda REAL,
                    roe REAL,
                    roa REAL,
                    gross_margin REAL,
                    net_margin REAL,
                    revenue_growth REAL,
                    earnings_growth REAL,
                    eps_growth REAL,
                    debt_to_equity REAL,
                    current_ratio REAL,
                    quick_ratio REAL,
                    dividend_yield REAL,
                    payout_ratio REAL,
                    market_cap REAL,
                    free_float REAL,
                    beta REAL,
                    value_score REAL,
                    quality_score REAL,
                    safety_score REAL,
                    liquidity_score REAL,
                    overall_score REAL,
                    recommendation TEXT,
                    source TEXT DEFAULT 'moex_estimated',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(ticker, fetched_date)
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS current_multipliers (
                    ticker TEXT PRIMARY KEY,
                    sector TEXT,
                    pe_ratio REAL,
                    pb_ratio REAL,
                    roe REAL,
                    dividend_yield REAL,
                    payout_ratio REAL,
                    source TEXT DEFAULT 'estimated',
                    last_updated DATE,
                    next_update DATE,
                    update_frequency_days INTEGER DEFAULT 1,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS sector_multipliers (
                    sector TEXT PRIMARY KEY,
                    avg_pe REAL,
                    avg_pb REAL,
                    avg_roe REAL,
                    avg_dividend_yield REAL,
                    avg_payout_ratio REAL,
                    last_calculated DATE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_fundamental_ticker
                ON fundamental_metrics_history(ticker)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_fundamental_date
                ON fundamental_metrics_history(fetched_date)
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_fundamental_score
                ON fundamental_metrics_history(overall_score)
            """)

            conn.execute("""
                INSERT OR IGNORE INTO sector_multipliers
                (sector, avg_pe, avg_pb, avg_roe, avg_dividend_yield, avg_payout_ratio, last_calculated)
                VALUES
                ('bank', 5.5, 1.2, 22.0, 8.2, 45.0, date('now')),
                ('gas', 4.5, 1.2, 25.0, 10.5, 48.0, date('now')),
                ('oil', 5.0, 1.1, 23.0, 9.5, 47.0, date('now')),
                ('retail', 7.0, 2.0, 28.0, 6.5, 35.0, date('now')),
                ('telecom', 6.5, 1.5, 18.0, 7.0, 40.0, date('now'))
            """)

            log.debug("✅ Таблицы фундаментальных данных созданы/проверены")

    def _validate_ticker(self, ticker: str) -> str:
        if not ticker or not isinstance(ticker, str):
            raise ValueError(f"Некорректный тикер: {ticker}")

        ticker = ticker.strip().upper()[: self.MAX_TICKER_LENGTH]

        import re
        if not re.match(r"^[A-Z0-9.-]+$", ticker):
            raise ValueError(f"Тикер содержит недопустимые символы: {ticker}")

        return ticker

    def save_metrics(
        self, ticker: str, metrics: FundamentalMetrics, source: str = "moex_estimated"
    ):
        ticker = self._validate_ticker(ticker)
        today = date.today()

        def safe_get(obj, attr, default=None):
            return getattr(obj, attr, default)

        # Получаем рекомендацию как строку
        try:
            recommendation = metrics.recommendation()[0]
        except (AttributeError, TypeError, IndexError):
            recommendation = "NEUTRAL"

        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO fundamental_metrics_history
                (ticker, fetched_date, pe_ratio, pb_ratio, ev_ebitda, roe, roa,
                 gross_margin, net_margin, revenue_growth, earnings_growth, eps_growth,
                 debt_to_equity, current_ratio, quick_ratio, dividend_yield, payout_ratio,
                 market_cap, free_float, beta, value_score, quality_score, safety_score,
                 liquidity_score, overall_score, recommendation, source)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                (
                    ticker,
                    today,
                    safe_get(metrics, "pe_ratio", None),
                    safe_get(metrics, "pb_ratio", None),
                    safe_get(metrics, "ev_ebitda", None),
                    safe_get(metrics, "roe", None),
                    safe_get(metrics, "roa", None),
                    safe_get(metrics, "gross_margin", None),
                    safe_get(metrics, "net_margin", None),
                    safe_get(metrics, "revenue_growth", None),
                    safe_get(metrics, "earnings_growth", None),
                    safe_get(metrics, "eps_growth", None),
                    safe_get(metrics, "debt_to_equity", None),
                    safe_get(metrics, "current_ratio", None),
                    safe_get(metrics, "quick_ratio", None),
                    safe_get(metrics, "dividend_yield", None),
                    safe_get(metrics, "payout_ratio", None),
                    safe_get(metrics, "market_cap", None),
                    safe_get(metrics, "free_float", None),
                    safe_get(metrics, "beta", None),
                    safe_get(metrics, "value_score", 0),
                    safe_get(metrics, "quality_score", 0),
                    safe_get(metrics, "safety_score", 0),
                    safe_get(metrics, "liquidity_score", 0),
                    safe_get(metrics, "overall_score", 0),
                    recommendation,  # <-- ИСПРАВЛЕНО: строка, а не метод
                    source,
                ),
            )

            conn.execute(
                """
                INSERT OR REPLACE INTO current_multipliers
                (ticker, pe_ratio, pb_ratio, roe, dividend_yield, payout_ratio,
                 source, last_updated, next_update, update_frequency_days)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, date('now', '+' || ? || ' days'), ?)
            """,
                (
                    ticker,
                    safe_get(metrics, "pe_ratio", None),
                    safe_get(metrics, "pb_ratio", None),
                    safe_get(metrics, "roe", None),
                    safe_get(metrics, "dividend_yield", None),
                    safe_get(metrics, "payout_ratio", None),
                    source,
                    date.today(),
                    1,
                    1,
                ),
            )

        log.debug(
            f"💾 Сохранены данные для {ticker} за {today} (Score={safe_get(metrics, 'overall_score', 0):.0f})"
        )

    def get_history(self, ticker: str, days: int = 30) -> list[dict[str, Any]]:
        ticker = self._validate_ticker(ticker)
        days = max(1, min(365, days))

        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute(
                """
                SELECT * FROM fundamental_metrics_history
                WHERE ticker = ? AND fetched_date >= date('now', '-' || ? || ' days')
                ORDER BY fetched_date DESC
            """,
                (ticker, days),
            )

            return [dict(row) for row in cursor.fetchall()]

    def get_current_multipliers(self, ticker: str) -> dict[str, Any] | None:
        ticker = self._validate_ticker(ticker)

        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute(
                "SELECT * FROM current_multipliers WHERE ticker = ?",
                (ticker,),
            )

            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all_current_multipliers(self) -> dict[str, dict[str, Any]]:
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("SELECT * FROM current_multipliers")
            return {row["ticker"]: dict(row) for row in cursor.fetchall()}

    def get_sector_multipliers(self, sector: str) -> dict[str, Any] | None:
        if not sector or not isinstance(sector, str):
            return None

        sector = sector.strip().lower()[: self.MAX_SECTOR_LENGTH]

        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute("SELECT * FROM sector_multipliers WHERE sector = ?", (sector,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def update_sector_multipliers(self, sector: str, multipliers: dict[str, float]):
        if not sector or not isinstance(sector, str):
            raise ValueError(f"Некорректное имя сектора: {sector}")

        sector = sector.strip().lower()[: self.MAX_SECTOR_LENGTH]

        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                UPDATE sector_multipliers
                SET avg_pe = ?, avg_pb = ?, avg_roe = ?,
                    avg_dividend_yield = ?, avg_payout_ratio = ?,
                    last_calculated = date('now')
                WHERE sector = ?
            """,
                (
                    multipliers.get("pe", 0),
                    multipliers.get("pb", 0),
                    multipliers.get("roe", 0),
                    multipliers.get("dividend_yield", 0),
                    multipliers.get("payout_ratio", 0),
                    sector,
                ),
            )

        log.debug(f"📊 Обновлены мультипликаторы сектора {sector}")

    def get_stale_tickers(self) -> list[str]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("""
                SELECT ticker FROM current_multipliers
                WHERE next_update <= date('now') OR next_update IS NULL
            """)
            return [row[0] for row in cursor.fetchall()]

    def get_trend(
        self, ticker: str, metric: str = "overall_score", days: int = 30
    ) -> dict[str, Any]:
        allowed_metrics = {
            "overall_score",
            "value_score",
            "quality_score",
            "safety_score",
            "liquidity_score",
            "pe_ratio",
            "pb_ratio",
            "roe",
            "dividend_yield",
        }

        if metric not in allowed_metrics:
            log.debug(f"⚠️ Неизвестная метрика {metric}, используем overall_score")
            metric = "overall_score"

        history = self.get_history(ticker, days)

        if len(history) < 2:
            return {
                "trend": "insufficient_data",
                "change": 0,
                "change_pct": 0,
                "values": [],
            }

        values = [h[metric] for h in history if h.get(metric) is not None]

        if len(values) < 2:
            return {
                "trend": "insufficient_data",
                "change": 0,
                "change_pct": 0,
                "values": values,
            }

        change = values[0] - values[-1] if len(values) > 1 else 0
        change_pct = (change / values[-1] * 100) if values[-1] != 0 else 0

        if change_pct > 5:
            trend = "improving"
        elif change_pct < -5:
            trend = "deteriorating"
        else:
            trend = "stable"

        return {
            "trend": trend,
            "change": change,
            "change_pct": change_pct,
            "current": values[0] if values else None,
            "previous": values[-1] if len(values) > 1 else None,
            "values": values,
        }

    def get_summary(self) -> dict[str, Any]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT COUNT(*) FROM fundamental_metrics_history")
            history_count = cursor.fetchone()[0]

            cursor = conn.execute("SELECT COUNT(*) FROM current_multipliers")
            current_count = cursor.fetchone()[0]

            cursor = conn.execute("SELECT DISTINCT ticker FROM fundamental_metrics_history")
            tickers = [row[0] for row in cursor.fetchall()]

        return {
            "history_records": history_count,
            "current_tickers": current_count,
            "unique_tickers": tickers,
            "db_path": self.db_path,
        }

    def cleanup_old_records(self, days: int = 365) -> int:
        days = max(1, min(730, days))

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                """
                DELETE FROM fundamental_metrics_history
                WHERE fetched_date < date('now', '-' || ? || ' days')
            """,
                (days,),
            )
            deleted = cursor.rowcount

        if deleted > 0:
            log.info(f"🧹 Удалено {deleted} старых записей (старше {days} дней)")
        return deleted