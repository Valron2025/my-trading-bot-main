# trading_bot/analysis/__init__.py
"""Analysis module - технический и фундаментальный анализ."""

from trading_bot.logger import get_logger

# ========== НОВЫЕ МОДУЛИ ==========
from .adaptive_tp_sl import AdaptiveTPSLCalculator, adaptive_tpsl
from .candle_extractor import CandleExtractor, candle_extractor
from .candle_parsers import CandleParser, CandleParserFactory, candle_parser_factory
from .entry_precision import EntryDecision, EntryPrecision, entry_precision
from .pivot_analyzer import PivotAnalyzer, PivotLevels, PivotPoint, pivot_analyzer
from .score_adjustment import ScoreAdjustmentCalculator, AdjustmentResult, score_adjustment_calculator

# ========== СУЩЕСТВУЮЩИЕ МОДУЛИ ==========
from .strategy_engine import StrategyEngine, create_strategy_engine
from .technical_analyzer import TechnicalAnalyzer, analyzer
from .stock_scanner import StockScanner
from .validator import TickerValidator, validator
from .market_analyzer import MarketAnalyzer, market_analyzer
from .fundamental_analyzer import FundamentalAnalyzer, fundamental_analyzer

# ✅ ДОБАВИТЬ ИМПОРТ INSTRUMENT_FILTER
from .instrument_filter import InstrumentFilter, instrument_filter

__all__ = [
    # Новые
    "AdaptiveTPSLCalculator",
    "adaptive_tpsl",
    "CandleExtractor",
    "candle_extractor",
    "CandleParser",
    "CandleParserFactory",
    "candle_parser_factory",
    "EntryDecision",
    "EntryPrecision",
    "entry_precision",
    "PivotAnalyzer",
    "PivotLevels",
    "PivotPoint",
    "pivot_analyzer",
    "ScoreAdjustmentCalculator",
    "AdjustmentResult",
    "score_adjustment_calculator",
    # Существующие
    "StrategyEngine",
    "create_strategy_engine",
    "TechnicalAnalyzer",
    "analyzer",
    "StockScanner",
    "TickerValidator",
    "validator",
    "MarketAnalyzer",
    "market_analyzer",
    "FundamentalAnalyzer",
    "fundamental_analyzer",
    # ✅ ДОБАВИТЬ В EXPORT
    "InstrumentFilter",
    "instrument_filter",
]