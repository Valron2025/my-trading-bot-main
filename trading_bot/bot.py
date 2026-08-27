# trading_bot/bot.py
"""Главный класс TradingBot (фасад)"""

import threading
from typing import Optional, Dict, Any, List
import time

from trading_bot.config import config
from trading_bot.logger import info, success, error, warning, debug
from trading_bot.api.tbank_client import tbank
from trading_bot.core.cache_manager import CacheManager
from trading_bot.core.trading_orchestrator import TradingOrchestrator
from trading_bot.core.signal_analyzer import SignalAnalyzer
from trading_bot.risk.position_manager import position_manager
from trading_bot.risk.margin_guard import MarginGuard
from trading_bot.risk.short_controller import ShortController
from trading_bot.risk.daily_loss_limit import DailyLossLimitChecker
from trading_bot.risk.capital_manager import CapitalManager
from trading_bot.risk.portfolio_rebalancer import get_portfolio_rebalancer
from trading_bot.trading.position_opener import PositionOpener
from trading_bot.trading.position_closer import PositionCloser
from trading_bot.trading.position_sizer import PositionSizer


class TradingBot:
    """
    Главный класс TradingBot (фасад)
    
    Координирует работу всех модулей:
    - Торговый цикл (TradingOrchestrator)
    - Кэши (CacheManager)
    - Анализ сигналов (SignalAnalyzer)
    - Управление рисками (MarginGuard, ShortController, DailyLossLimit)
    - Управление позициями (PositionManager)
    """
    
    def __init__(self):
        """Инициализация бота"""
        info("🚀 Инициализация TradingBot...")
        
        # Основные компоненты
        self.cache_manager = CacheManager(config)
        self.signal_analyzer = SignalAnalyzer(self)
        self.orchestrator = TradingOrchestrator(self)
        
        # Менеджеры рисков
        self.margin_guard = MarginGuard(self)
        self.short_controller = ShortController(self)
        self.daily_loss_limit = DailyLossLimitChecker(self)
        self.capital_manager = None  # Инициализируется при старте
        
        # Менеджеры позиций
        self.position_opener = PositionOpener(self)
        self.position_closer = PositionCloser(self)
        self.position_sizer = PositionSizer(self)
        
        # Устанавливаем ссылку на бота в position_manager
        position_manager.set_trading_bot(self)
        
        # Флаги
        self._running = False
        self._shutting_down = False
        self._start_time = None
        
        # Статистика
        self._stats = {
            'trades_total': 0,
            'trades_won': 0,
            'trades_lost': 0,
            'total_pnl': 0,
        }
        
        info("✅ TradingBot инициализирован")
    
    # ==================== ЗАПУСК / ОСТАНОВКА ====================

    def start(self):
        """Запуск бота"""
        if self._running:
            warning("⚠️ Бот уже запущен")
            return

        self._running = True
        self._shutting_down = False
        self._start_time = time.time()

        # Инициализация менеджера капитала
        _, total, _ = self._get_tbank().get_available_funds()
        self.capital_manager = CapitalManager(total)

        # ✅ ОБНОВЛЯЕМ КАПИТАЛ В КОНФИГЕ
        self._update_config_capital(total)

        # Синхронизация позиций
        self.position_closer.sync_existing_positions()

        # Запуск оркестратора
        self.orchestrator.start()

        success(f"🎯 Бот запущен. Капитал: {total:.2f}₽")
    
    def stop(self):
        """Остановка бота"""
        self._shutting_down = True
        self._running = False
        
        # Остановка оркестратора
        self.orchestrator.stop()
        
        # Сохранение состояния
        self._save_state_to_db()
        self._save_daily_stats()
        
        success("🛑 Бот остановлен")
    
    # ==================== ПУБЛИЧНЫЕ МЕТОДЫ ====================
    
    def health_check(self) -> Dict[str, Any]:
        """Проверка здоровья системы"""
        try:
            # Проверка API через метод получения доступных средств
            tbank = self._get_tbank()
            available, _, _ = tbank.get_available_funds()
            api_working = available is not None

            return {
                'status': 'healthy' if api_working else 'degraded',
                'api_working': api_working,
                'running': self._running,
                'uptime': time.time() - self._start_time if self._start_time else 0,
            }
        except Exception as e:
            return {
                'status': 'unhealthy',
                'error': str(e),
                'running': self._running,
            }
    
    def get_detailed_metrics(self) -> Dict[str, Any]:
        """Получение детальной статистики"""
        return {
            'running': self._running,
            'uptime': time.time() - self._start_time if self._start_time else 0,
            'cycle_count': self.orchestrator.get_stats().get('cycle_count', 0),
            'trades': self._stats,
            'cache': self.cache_manager.get_stats(),
            'orchestrator': self.orchestrator.get_stats(),
            'signal_analyzer': self.signal_analyzer.get_cache_stats(),
        }
    
    def get_available_balance(self) -> float:
        """Получение доступного баланса"""
        available, _, _ = self._get_tbank().get_available_funds()
        return available
    
    def get_portfolio(self) -> List[Dict]:
        """Получение портфеля"""
        return self._get_tbank().get_positions()
    
    def get_detailed_pnl(self) -> Dict[str, Any]:
        """Детальный расчет P&L"""
        positions = self._get_tbank().get_positions()
        total_pnl = 0
        
        for pos in positions:
            figi = pos.get('figi')
            qty = pos.get('quantity', 0)
            avg_price = pos.get('avg_price', 0)
            
            current_price = self.cache_manager.get_price(figi)
            if current_price is None:
                current_price = self._get_tbank().get_current_price(figi)
                if current_price:
                    self.cache_manager.set_price(figi, current_price)
            
            if current_price and qty:
                pnl = (current_price - avg_price) * qty
                total_pnl += pnl
        
        return {
            'total_pnl': total_pnl,
            'positions': positions,
            'pnl_per_position': [
                {
                    'figi': pos.get('figi'),
                    'ticker': self._get_ticker_by_figi(pos.get('figi')),
                    'pnl': (self.cache_manager.get_price(pos.get('figi')) or 0 - pos.get('avg_price', 0)) * pos.get('quantity', 0)
                }
                for pos in positions
            ]
        }
    
    # ==================== КЭШ-МЕТОДЫ ====================
    
    def clear_cache(self):
        """Очистка всех кэшей"""
        self.cache_manager.clear_all()
        self.signal_analyzer.clear_cache()
        info("🧹 Все кэши очищены")
    
    def get_cache_stats(self) -> Dict:
        """Статистика кэшей"""
        return self.cache_manager.get_stats()
    
    def print_cache_stats(self):
        """Вывод статистики кэшей"""
        self.cache_manager.print_stats()
    
    # ==================== ВНУТРЕННИЕ МЕТОДЫ ====================
    
    def _get_tbank(self):
        """Получение экземпляра T-Bank клиента"""
        return tbank
    
    def _get_ticker_by_figi(self, figi: str) -> Optional[str]:
        """Получение тикера по FIGI"""
        # Проверяем кэш
        ticker = self.cache_manager.get_ticker_by_figi(figi)
        if ticker:
            return ticker
        
        # Получаем через API
        try:
            tbank = self._get_tbank()
            # TODO: реализовать метод для получения тикера
            return None
        except Exception:
            return None
    
    def _update_flask_status(self, total: float):
        """Обновление статуса в Flask"""
        try:
            from app import update_bot_status
            update_bot_status(
                running=self._running,
                cycle_count=self.orchestrator.get_stats().get('cycle_count', 0),
                positions=self.get_portfolio(),
                capital=total
            )
        except Exception:
            pass
    
    def _save_state_to_db(self):
        """Сохранение состояния в БД"""
        try:
            # TODO: реализовать сохранение в БД
            pass
        except Exception:
            pass
    
    def _save_daily_stats(self):
        """Сохранение дневной статистики"""
        try:
            # TODO: реализовать сохранение статистики
            pass
        except Exception:
            pass
    
    # ==================== МЕТОДЫ ДЛЯ СОВМЕСТИМОСТИ ====================
    
    def is_market_open(self, ticker: str) -> bool:
        """Проверка, открыт ли рынок"""
        from trading_bot.utils.time_utils import is_trading_time_for_ticker
        return is_trading_time_for_ticker(ticker)
    
    def emergency_close_all_positions(self):
        """Аварийное закрытие всех позиций"""
        self.position_closer.emergency_close_all()
    
    def emergency_close_all_shorts(self):
        """Аварийное закрытие всех SHORT позиций"""
        self.position_closer.emergency_close_shorts()
    
    def check_and_close_if_margin_high(self):
        """Проверка маржи и закрытие при необходимости"""
        self.margin_guard.check_safety()
    
    def get_margin_status(self) -> Dict[str, Any]:
        """Получение статуса маржинальной торговли"""
        try:
            tbank = self._get_tbank()
            margin = tbank.get_margin_info()
            margin_allowed, reason = tbank.check_margin_trading_allowed()
            
            return {
                'margin_allowed': margin_allowed,
                'margin_reason': reason,
                'margin_rate': margin.get('margin_rate', 0),
                'available_margin': margin.get('available_margin', 0),
                'used_margin': margin.get('used_margin', 0),
                'liquid_portfolio': margin.get('liquid_portfolio', 0),
            }
        except Exception as e:
            return {
                'margin_allowed': False,
                'margin_reason': str(e),
                'margin_rate': 0,
                'available_margin': 0,
                'used_margin': 0,
                'liquid_portfolio': 0,
            }
    
    def get_validation_cache_stats(self) -> Dict:
        """Статистика кэша валидации"""
        return self.cache_manager.get_stats().get('validation', {})
    
    def clear_validation_cache(self):
        """Очистка кэша валидации"""
        self.cache_manager.invalidate_validation()
        info("🧹 Кэш валидации очищен")
    
    def get_validation_stats(self) -> Dict:
        """Статистика валидации"""
        return self.cache_manager.get_stats().get('validation', {})
    
    def get_scanner_cache_stats(self) -> Dict:
        """Статистика кэша сканера"""
        return self.cache_manager.get_stats().get('scanner', {})
    
    def print_scanner_cache_stats(self):
        """Вывод статистики кэша сканера"""
        stats = self.get_scanner_cache_stats()
        info(f"🔍 Статистика сканера: {stats}")
    
    def clear_scanner_cache(self):
        """Очистка кэша сканера"""
        self.cache_manager.scanner_cache.clear()
        info("🧹 Кэш сканера очищен")
    
    def get_all_cache_stats(self) -> Dict:
        """Получение статистики всех кэшей"""
        return self.cache_manager.get_stats()
    
    def print_all_cache_stats(self):
        """Вывод статистики всех кэшей"""
        self.cache_manager.print_stats()

    def _update_config_capital(self, total: float):
        """Обновление капитала в конфиге"""
        from trading_bot.config import config
        config.total_capital = total
        info(f"💰 Капитал обновлён в конфиге: {total:.2f}₽")