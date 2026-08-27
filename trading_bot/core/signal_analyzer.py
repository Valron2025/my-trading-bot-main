# trading_bot/core/signal_analyzer.py
"""Анализ торговых сигналов"""

from typing import Optional, Dict, Any, List
from datetime import datetime

from trading_bot.models import StockAnalysis, SignalResult
from trading_bot.logger import info, debug, success


class SignalAnalyzer:
    """
    Анализ торговых сигналов

    Объединяет:
    - Технический анализ
    - Фундаментальный анализ
    - Мульти-таймфреймовый анализ
    - Оценку уверенности
    """

    def __init__(self, bot):
        self.bot = bot
        self._signal_cache = {}

    def analyze_stock(
            self,
            figi: str,
            ticker: str,
            name: str,
            is_backtest: bool = False
    ) -> Optional[StockAnalysis]:
        """
        Полный анализ акции

        Returns:
            StockAnalysis или None если анализ не удался
        """
        try:
            # Получаем технический анализ
            technical = self._get_technical_analysis(figi, ticker, name, is_backtest)
            if not technical:
                debug(f"⚠️ Не удалось получить технический анализ для {ticker}")
                return None

            # Получаем фундаментальный анализ (если доступен)
            fundamental = self._get_fundamental_analysis(ticker)

            # Оценка уверенности
            confidence = self._calculate_confidence(technical, fundamental)

            # Создаем результат
            analysis = StockAnalysis(
                ticker=ticker,
                figi=figi,
                name=name,
                technical_score=technical.get('score', 0),
                fundamental_score=fundamental.get('score', 50) if fundamental else 50,
                confidence=confidence,
                signal=technical.get('signal', 'NEUTRAL'),
                reasons=technical.get('reasons', []),
                price=technical.get('current_price', 0),
                multi_timeframe=technical.get('multi_timeframe', {}),
            )

            self._signal_cache[ticker] = analysis
            return analysis

        except Exception as e:
            debug(f"❌ Ошибка анализа {ticker}: {e}")
            return None

    def _get_technical_analysis(self, figi: str, ticker: str, name: str, is_backtest: bool) -> Optional[Dict]:
        """Получение технического анализа"""
        try:
            from trading_bot.analysis.technical_analyzer import TechnicalAnalyzer
            from trading_bot.analysis.strategy_engine import create_strategy_engine

            # Получаем капитал для анализа
            capital = self._get_capital()
            engine = create_strategy_engine(capital, 0.5)
            analyzer = TechnicalAnalyzer(engine, capital)

            return analyzer.analyze_stock_sync(figi, name, ticker, is_backtest)

        except Exception as e:
            debug(f"❌ Ошибка технического анализа {ticker}: {e}")
            return None

    def _get_fundamental_analysis(self, ticker: str) -> Optional[Dict]:
        """Получение фундаментального анализа"""
        try:
            from trading_bot.analysis.fundamental_analyzer import FundamentalAnalyzer

            analyzer = FundamentalAnalyzer()
            # TODO: сделать асинхронный вызов или синхронную обертку
            return {'score': 50, 'reasons': ['Фундаментальный анализ не выполнен']}

        except Exception:
            return None

    def _calculate_confidence(self, technical: Dict, fundamental: Optional[Dict]) -> float:
        """
        Расчет уверенности в сигнале

        Args:
            technical: Результат технического анализа
            fundamental: Результат фундаментального анализа

        Returns:
            float: Уверенность 0-100
        """
        tech_score = technical.get('score', 0)

        # Базовая уверенность от технического анализа
        base_confidence = abs(tech_score) * 10
        base_confidence = min(80, base_confidence)

        # Корректировка от фундаментального анализа
        if fundamental:
            fund_score = fundamental.get('score', 50)
            if fund_score >= 70:
                base_confidence += 10
            elif fund_score <= 30:
                base_confidence -= 10

        # Корректировка от мульти-таймфреймов
        mtf = technical.get('multi_timeframe', {})
        mtf_confidence = mtf.get('confidence', 0)
        if mtf_confidence > 0:
            base_confidence = (base_confidence * 0.7 + mtf_confidence * 0.3)

        return max(0, min(100, base_confidence))

    def _get_capital(self) -> float:
        """Получение текущего капитала"""
        try:
            available, total, _ = self.bot._get_tbank().get_available_funds()
            return total
        except Exception:
            return 10000  # fallback

    def get_cached_analysis(self, ticker: str) -> Optional[StockAnalysis]:
        """Получение кэшированного анализа"""
        return self._signal_cache.get(ticker)

    def clear_cache(self):
        """Очистка кэша анализа"""
        self._signal_cache.clear()

    def get_cache_stats(self) -> Dict[str, Any]:
        """Статистика кэша"""
        return {
            'signal_cache_size': len(self._signal_cache),
            'cached_tickers': list(self._signal_cache.keys())[:20],  # Показываем первые 20
        }