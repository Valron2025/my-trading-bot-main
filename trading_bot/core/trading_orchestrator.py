# trading_bot/core/trading_orchestrator.py
"""Оркестратор торгового цикла"""

import time
from typing import Optional, List, Dict, Any
from datetime import datetime, timedelta
import threading

from trading_bot.config import config
from trading_bot.logger import info, success, error, warning, debug
from trading_bot.models import StockCandidate


class TradingOrchestrator:
    """
    Оркестратор торгового цикла

    Управляет всем процессом торговли:
    1. Получение капитала
    2. Поиск акций
    3. Анализ сигналов
    4. Открытие позиций
    5. Проверка позиций
    6. Закрытие позиций
    7. Обновление статуса
    """

    def __init__(self, bot):
        self.bot = bot
        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._cycle_count = 0
        self._last_cycle_time = 0
        self._cycle_timeout = config.get_adaptive_cycle(10000)  # Дефолтный цикл

    def start(self):
        """Запуск оркестратора"""
        if self._running:
            warning("⚠️ Оркестратор уже запущен")
            return

        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
        success("🚀 Оркестратор запущен")

    def stop(self):
        """Остановка оркестратора"""
        self._running = False
        if self._thread:
            self._thread.join(timeout=10)
        info("🛑 Оркестратор остановлен")

    def _run(self):
        """Основной цикл оркестратора"""
        while self._running:
            try:
                self._cycle_count += 1
                cycle_start = time.time()

                info(f"\n{'=' * 60}")
                info(f"🔄 ЦИКЛ {self._cycle_count}")
                info(f"{'=' * 60}")

                # 1. Получение капитала
                total_capital = self._get_capital()
                available, total, _ = self._get_available_funds()

                info(f"💰 Капитал: {total:.2f}₽, Доступно: {available:.2f}₽")

                # 2. Проверка торгового времени
                if not self._is_trading_time():
                    info("⏸️ Торги не активны, ожидаем...")
                    self._sleep(60)
                    continue

                # 3. Обновление рыночных условий
                self._update_market_conditions()

                # 4. Проверка маржи
                self._check_margin()

                # 5. Получение текущих позиций
                current_positions = self._get_positions()
                info(f"📊 Позиций: {len(current_positions)}")

                # 6. Проверка существующих позиций (стоп-лоссы, тейк-профиты)
                self._check_positions()

                # 7. Открытие новых позиций
                self._open_positions(total, available, current_positions)

                # 8. Обновление статуса
                self._update_status(total, current_positions)

                # 9. Сохранение состояния
                self._save_state()

                # 10. Расчет времени до следующего цикла
                cycle_duration = time.time() - cycle_start
                sleep_time = self._calculate_sleep_time(cycle_duration)

                info(f"⏱️ Цикл выполнен за {cycle_duration:.1f}с, пауза {sleep_time:.1f}с")
                self._sleep(sleep_time)

            except Exception as e:
                error(f"❌ Ошибка в цикле: {e}")
                self._sleep(30)

    def _get_capital(self) -> float:
        """Получение капитала"""
        try:
            _, total, _ = self._get_available_funds()
            return total
        except Exception:
            return 0

    def _get_available_funds(self) -> tuple:
        """Получение доступных средств"""
        try:
            tbank = self.bot._get_tbank()
            return tbank.get_available_funds()
        except Exception as e:
            error(f"❌ Ошибка получения средств: {e}")
            return (0, 0, 0)

    def _is_trading_time(self) -> bool:
        """Проверка торгового времени"""
        try:
            from trading_bot.utils.time_utils import is_trading_time

            # Проверяем основное время торгов
            if is_trading_time():
                return True

            # Проверяем OTC режим
            if config.is_otc_mode:
                return True

            # Проверяем вечернюю сессию
            now = datetime.now()
            if now.weekday() <= 4:
                if 19 <= now.hour <= 23:
                    return True

            return False

        except Exception:
            return True  # В случае ошибки разрешаем торговлю

    def _update_market_conditions(self):
        """Обновление рыночных условий"""
        try:
            from trading_bot.analysis.market_analyzer import MarketAnalyzer
            analyzer = MarketAnalyzer()
            market = analyzer.analyze_market_conditions()

            if market:
                config.update_market_conditions(
                    volatility=market.get('volatility', 0.5),
                    trend=market.get('trend', 'neutral')
                )
        except Exception as e:
            debug(f"Ошибка обновления условий: {e}")

    def _check_margin(self):
        """Проверка маржи"""
        try:
            from trading_bot.risk.margin_guard import MarginGuard
            guard = MarginGuard(self.bot)
            guard.check_safety()
        except Exception as e:
            debug(f"Ошибка проверки маржи: {e}")

    def _get_positions(self) -> List[Dict]:
        """Получение позиций"""
        try:
            tbank = self.bot._get_tbank()
            return tbank.get_positions()
        except Exception as e:
            debug(f"Ошибка получения позиций: {e}")
            return []

    def _check_positions(self):
        """Проверка существующих позиций"""
        try:
            from trading_bot.risk.position_manager import position_manager
            position_manager.check_all_positions()
        except Exception as e:
            debug(f"Ошибка проверки позиций: {e}")

    def _open_positions(self, total_capital: float, available: float, current_positions: List[Dict]):
        """Открытие новых позиций"""
        try:
            # Получаем доступные акции
            stocks = self._get_available_stocks(available)
            if not stocks:
                return

            info(f"🔍 Найдено {len(stocks)} кандидатов для торговли")

            # Открываем позиции
            for stock in stocks:
                if not self._can_open_position(stock):
                    continue

                if len(current_positions) >= config.get_adaptive_max_positions(total_capital):
                    info(f"⏸️ Достигнут лимит позиций ({len(current_positions)})")
                    break

                # Открываем позицию
                self._open_position(stock, available)

        except Exception as e:
            error(f"❌ Ошибка открытия позиций: {e}")

    def _get_available_stocks(self, available: float) -> List[StockCandidate]:
        """Получение доступных акций"""
        try:
            from trading_bot.analysis.stock_scanner import StockScanner
            scanner = StockScanner(self.bot)
            return scanner.scan(available, force_refresh=False)
        except Exception as e:
            error(f"❌ Ошибка сканирования: {e}")
            return []

    def _can_open_position(self, stock: StockCandidate) -> bool:
        """Проверка, можно ли открыть позицию"""
        try:
            from trading_bot.trading.position_opener import PositionOpener
            opener = PositionOpener(self.bot)

            # Проверка защитных механизмов
            protection_status = opener.get_protection_status()

            if protection_status.get('blocked', False):
                reason = protection_status.get('reason', 'Неизвестная причина')
                debug(f"⏸️ {stock.ticker}: {reason}")
                return False

            return True

        except Exception:
            return False

    def _open_position(self, stock: StockCandidate, available: float):
        """Открытие позиции"""
        try:
            # ✅ СОХРАНЯЕМ СИГНАЛ В КЭШ
            if hasattr(self.bot, 'signal_analyzer'):
                self.bot.signal_analyzer._signal_cache[stock.ticker] = stock.analysis
                debug(f"📊 Сигнал {stock.ticker} сохранён в кэш (score={stock.analysis.score})")

            from trading_bot.trading.position_opener import PositionOpener
            from trading_bot.trading.position_sizer import PositionSizer

            # Расчет размера позиции
            sizer = PositionSizer(self.bot)
            size = sizer.calculate(stock, available, stock.score)

            if not size or size <= 0:
                debug(f"⚠️ {stock.ticker}: размер позиции = 0")
                return

            # Открытие
            opener = PositionOpener(self.bot)

            if stock.side == "LONG":
                success(f"📈 Открываем LONG {stock.ticker}: {size} шт")
                opener.open_long_market(stock, size)
            elif stock.side == "SHORT":
                success(f"📉 Открываем SHORT {stock.ticker}: {size} шт")
                opener.open_short_market(stock, size)
            else:
                debug(f"⚠️ {stock.ticker}: неизвестная сторона {stock.side}")

        except Exception as e:
            error(f"❌ Ошибка открытия {stock.ticker}: {e}")

    def _update_status(self, total: float, positions: List[Dict]):
        """Обновление статуса"""
        try:
            self.bot._update_flask_status(total)
        except Exception:
            pass

    def _save_state(self):
        """Сохранение состояния"""
        try:
            self.bot._save_state_to_db()
        except Exception:
            pass

    def _calculate_sleep_time(self, cycle_duration: float) -> float:
        """Расчет времени паузы"""
        # Адаптивный цикл
        base_cycle = self._cycle_timeout

        # Корректировка в зависимости от времени торгов
        now = datetime.now()
        if now.hour >= 19 or now.hour < 10:
            # Вечерняя или утренняя сессия - увеличиваем интервал
            base_cycle *= 2

        # Учитываем время выполнения цикла
        sleep_time = max(5, base_cycle - cycle_duration)

        return sleep_time

    def _sleep(self, seconds: float):
        """Ожидание с проверкой флага остановки"""
        if seconds <= 0:
            return

        # Ждем с проверкой каждую секунду
        for _ in range(int(seconds)):
            if not self._running:
                break
            time.sleep(1)

        # Добиваем оставшееся время
        if self._running:
            time.sleep(seconds % 1)

    def get_stats(self) -> Dict[str, Any]:
        """Получение статистики"""
        return {
            'running': self._running,
            'cycle_count': self._cycle_count,
            'cycle_timeout': self._cycle_timeout,
            'last_cycle_time': self._last_cycle_time,
        }