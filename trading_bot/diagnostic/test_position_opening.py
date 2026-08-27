# trading_bot/diagnostic/test_position_opening.py
"""Диагностический скрипт для проверки открытия позиций
Запуск: python -m trading_bot.diagnostic.test_position_opening
"""

import sys
import os
import asyncio
import time
from datetime import datetime
from typing import Dict, Any, List, Optional

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

# Используем стандартные импорты
from trading_bot.logger import info, success, warning, error, debug
from trading_bot.api.tbank_client import tbank
from trading_bot.config import config
from trading_bot.models import StockCandidate, OrderSide, StockAnalysis


def separator(char: str = "=", length: int = 80):
    """Вспомогательная функция для разделителей"""
    print(f"{char * length}")


class PositionDiagnostic:
    """Диагностика открытия позиций"""

    def __init__(self):
        self.candidates_found = []
        self.signals_detected = []
        self.filtered_candidates = []
        self.positions_opened = []
        self.errors = []

    def run_diagnostic(self):
        """Запуск полной диагностики"""
        separator("=", 80)
        success("🔬 ДИАГНОСТИКА ОТКРЫТИЯ ПОЗИЦИЙ")
        separator("=", 80)
        
        try:
            # 1. Проверка подключения к API
            self._check_api()
            
            # 2. Проверка капитала
            self._check_capital()
            
            # 3. Проверка доступных инструментов
            self._check_instruments()
            
            # 4. Проверка фильтрации с ДЕТАЛЬНЫМ ЛОГОМ
            self._test_filtering_detailed()
            
            # 5. Проверка сигналов
            self._test_signal_detection()
            
            # 6. ПРЯМАЯ ПОКУПКА (тестовая)
            self._test_direct_purchase()
            
            # 7. Итоговый отчёт
            self._print_summary()
            
        except Exception as e:
            error(f"❌ Критическая ошибка: {e}")
            import traceback
            error(traceback.format_exc())

    def _check_api(self):
        """Проверка API"""
        info("\n📡 ШАГ 1: ПРОВЕРКА API...")
        
        try:
            if not tbank.token:
                error("❌ Токен не найден!")
                return
            
            success(f"✅ Токен найден: {tbank.token[:20]}...")
            
            account_id = tbank.account_id
            success(f"✅ ID счёта: {account_id}")
            
            info_obj = tbank.get_user_info()
            if info_obj:
                qual_status, tariff = info_obj
                success(f"✅ Тариф: {tariff}")
                success(f"✅ Квалифицированный: {'Да' if qual_status else 'Нет'}")
            
            test_figi = self._get_figi_by_ticker('SBER')
            if test_figi:
                status = tbank.get_trading_status(test_figi)
                if status:
                    success(f"✅ Торговый статус SBER: {status.get('trading_status')}")
                    success(f"   API доступна: {status.get('api_trade_available')}")
                    success(f"   Рыночные заявки: {status.get('market_order_available')}")
                    success(f"   Лимитные заявки: {status.get('limit_order_available')}")
            
        except Exception as e:
            error(f"❌ Ошибка API: {e}")

    def _check_capital(self):
        """Проверка капитала"""
        info("\n💰 ШАГ 2: ПРОВЕРКА КАПИТАЛА...")
        
        try:
            available, total, blocked = tbank.get_available_funds()
            success(f"✅ Всего средств: {total:.2f}₽")
            success(f"✅ Доступно: {available:.2f}₽")
            success(f"✅ Заблокировано: {blocked:.2f}₽")
            
            if total < 1000:
                warning(f"⚠️ КАПИТАЛ МЕНЕЕ 1000₽! Торговля невозможна!")
                return
            
            margin_info = tbank.get_margin_info()
            if margin_info:
                margin_rate = margin_info.get('margin_rate', 0)
                success(f"✅ Маржа: {margin_rate:.1f}%")
                if margin_rate > 80:
                    warning(f"⚠️ ВЫСОКАЯ МАРЖА {margin_rate:.1f}%!")
            
        except Exception as e:
            error(f"❌ Ошибка проверки капитала: {e}")

    def _check_instruments(self):
        """Проверка инструментов"""
        info("\n📊 ШАГ 3: ПОЛУЧЕНИЕ ИНСТРУМЕНТОВ...")
        
        try:
            all_shares = tbank.get_all_shares(limit=50)
            success(f"✅ Получено {len(all_shares)} акций")
            
            info("   Первые 10 акций:")
            for i, stock in enumerate(all_shares[:10], 1):
                ticker = stock.get('ticker', 'unknown')
                name = stock.get('name', '')[:30]
                figi = stock.get('figi', '')
                lot = stock.get('lot', 1)
                info(f"   {i}. {ticker} - {name} (лот: {lot})")
            
            test_tickers = ['SBER', 'GAZP', 'LKOH', 'CNRU', 'VTBR']
            info("\n   Проверка конкретных тикеров:")
            for ticker in test_tickers:
                figi = self._get_figi_by_ticker(ticker)
                if figi:
                    success(f"   ✅ {ticker}: FIGI={figi}")
                    price = tbank.get_current_price(figi)
                    if price:
                        info(f"      Цена: {price:.2f}₽")
                    status = tbank.get_trading_status(figi)
                    if status:
                        info(f"      Торговля: {'✅ Доступна' if status.get('api_trade_available') else '❌ Недоступна'}")
                else:
                    warning(f"   ⚠️ {ticker}: FIGI не найден")
                    
        except Exception as e:
            error(f"❌ Ошибка получения инструментов: {e}")

    def _test_filtering_detailed(self):
        """
        ТЕСТ ФИЛЬТРАЦИИ С ДЕТАЛЬНЫМ ЛОГОМ
        Проверяет каждую стадию фильтрации для SBER и CNRU
        """
        info("\n🔍 ШАГ 4: ТЕСТ ФИЛЬТРАЦИИ (ДЕТАЛЬНЫЙ)...")
        
        try:
            from trading_bot.analysis.instrument_filter import instrument_filter
            
            test_tickers = ['SBER', 'CNRU']
            
            for test_ticker in test_tickers:
                info(f"\n{'─' * 50}")
                info(f"📊 ТЕСТ ФИЛЬТРАЦИИ ДЛЯ {test_ticker}")
                info(f"{'─' * 50}")
                
                figi = self._get_figi_by_ticker(test_ticker)
                if not figi:
                    warning(f"⚠️ Не найден FIGI для {test_ticker}")
                    continue
                
                price = tbank.get_current_price(figi)
                if not price:
                    warning(f"⚠️ Не получена цена для {test_ticker}")
                    continue
                
                # Создаём тестового кандидата с полными данными
                class MockCandidate:
                    def __init__(self, ticker, figi, price):
                        self.ticker = ticker
                        self.figi = figi
                        self.price = price
                        self.analysis = type('obj', (object,), {
                            'score': 5,
                            'volume_ratio': 1.5,
                            'recommendation': 'BUY',
                            'signals': ['Тестовый сигнал'],
                            'rsi': 45.0,
                            'macd': 0.5,
                        })()
                
                candidate = MockCandidate(test_ticker, figi, price)
                candidates = [candidate]
                
                info(f"   Цена: {price:.2f}₽")
                info(f"   FIGI: {figi}")
                
                # ====== ДЕТАЛЬНАЯ ПРОВЕРКА КАЖДОГО ЭТАПА ======
                
                # 1. Trading status
                info(f"\n   📌 ПРОВЕРКА 1: Торговый статус")
                status = tbank.get_trading_status(figi)
                api_available = status.get('api_trade_available', False)
                trading_status = status.get('trading_status', 'unknown')
                market_available = status.get('market_order_available', False)
                limit_available = status.get('limit_order_available', False)
                
                info(f"      API доступна: {'✅' if api_available else '❌'}")
                info(f"      Статус торгов: {trading_status}")
                info(f"      Рыночные заявки: {'✅' if market_available else '❌'}")
                info(f"      Лимитные заявки: {'✅' if limit_available else '❌'}")
                
                if not api_available:
                    warning(f"   ❌ {test_ticker}: API торговля недоступна")
                    continue
                
                # 2. Confirmation
                info(f"\n   📌 ПРОВЕРКА 2: Подтверждение сделок")
                requires = tbank.is_confirmation_required(figi)
                info(f"      Требует подтверждения: {'❌' if requires else '✅'}")
                if requires:
                    warning(f"   ❌ {test_ticker}: Требует подтверждения (30240)")
                    continue
                
                # 3. OTC
                info(f"\n   📌 ПРОВЕРКА 3: OTC инструмент")
                is_otc = instrument_filter.is_otc_instrument(figi)
                info(f"      OTC: {'❌' if is_otc else '✅'}")
                if is_otc:
                    warning(f"   ❌ {test_ticker}: OTC инструмент")
                    continue
                
                # 4. Spread
                info(f"\n   📌 ПРОВЕРКА 4: Спред")
                try:
                    spread_ok, spread_pct, spread_reason = instrument_filter.check_spread(figi)
                    info(f"      Спред: {spread_pct:.2f}% {'✅' if spread_ok else '❌'}")
                    if not spread_ok:
                        warning(f"   ❌ {test_ticker}: Широкий спред ({spread_pct:.2f}%)")
                        continue
                except Exception as e:
                    warning(f"   ❌ Ошибка проверки спреда: {e}")
                    continue
                
                # 5. Цена
                info(f"\n   📌 ПРОВЕРКА 5: Цена")
                price_ok = 1 <= price <= 50000
                info(f"      Цена: {price:.2f}₽ {'✅' if price_ok else '❌'}")
                if not price_ok:
                    warning(f"   ❌ {test_ticker}: Цена вне диапазона")
                    continue
                
                # 6. Ликвидность (свечи)
                info(f"\n   📌 ПРОВЕРКА 6: Ликвидность")
                try:
                    from trading_bot.core.candle_sync_wrapper import get_candles_sync
                    candles = get_candles_sync(test_ticker, days=5)
                    if candles and len(candles) >= 5:
                        volumes = [int(c[1]) for c in candles if c[1] > 0]
                        if volumes:
                            avg_volume = sum(volumes) / len(volumes)
                            min_volume = instrument_filter.min_avg_volume
                            info(f"      Средний объём: {avg_volume:,.0f} (мин: {min_volume:,})")
                            if avg_volume < min_volume:
                                warning(f"   ❌ {test_ticker}: Низкая ликвидность ({avg_volume:,.0f} < {min_volume:,})")
                                continue
                        else:
                            warning(f"   ❌ {test_ticker}: Нет данных об объёмах")
                            continue
                    else:
                        warning(f"   ❌ {test_ticker}: Недостаточно данных ({len(candles) if candles else 0} свечей)")
                        continue
                except Exception as e:
                    warning(f"   ❌ Ошибка проверки ликвидности: {e}")
                    continue
                
                # ✅ ВСЕ ПРОВЕРКИ ПРОЙДЕНЫ
                success(f"\n   ✅ {test_ticker} ПРОШЁЛ ВСЕ ПРОВЕРКИ!")
                self.filtered_candidates.append(test_ticker)
                
                # Проверяем полную фильтрацию
                try:
                    filtered = instrument_filter.filter_candidates(candidates)
                    if filtered:
                        success(f"   ✅ {test_ticker} ПРОШЁЛ ПОЛНУЮ ФИЛЬТРАЦИЮ!")
                    else:
                        warning(f"   ⚠️ {test_ticker} НЕ ПРОШЁЛ ПОЛНУЮ ФИЛЬТРАЦИЮ (несмотря на отдельные проверки)")
                except Exception as e:
                    error(f"   ❌ Ошибка полной фильтрации: {e}")
                    
        except Exception as e:
            error(f"❌ Ошибка теста фильтрации: {e}")
            import traceback
            error(traceback.format_exc())

    def _test_signal_detection(self):
        """Тест обнаружения сигналов"""
        info("\n📈 ШАГ 5: ТЕСТ ОБНАРУЖЕНИЯ СИГНАЛОВ...")
        
        try:
            from trading_bot.analysis.technical_analyzer import analyzer
            
            test_tickers = ['SBER', 'GAZP', 'LKOH', 'CNRU']
            
            for ticker in test_tickers:
                figi = self._get_figi_by_ticker(ticker)
                if not figi:
                    continue
                
                price = tbank.get_current_price(figi)
                if not price:
                    continue
                
                info(f"\n   Анализ {ticker}...")
                
                candles = tbank.get_candles(figi, days=5, interval_minutes=5)
                if not candles:
                    warning(f"   ⚠️ Нет свечей для {ticker}")
                    continue
                
                info(f"   Свечей: {len(candles)}")
                
                try:
                    analysis = asyncio.run(
                        analyzer.analyze_stock(
                            figi=figi,
                            name=ticker,
                            ticker=ticker,
                            is_backtest=False
                        )
                    )
                    
                    if analysis:
                        info(f"   Score: {analysis.score}")
                        info(f"   Рекомендация: {analysis.recommendation}")
                        info(f"   Сигналы: {analysis.signals[:3] if analysis.signals else 'нет'}")
                        
                        if analysis.score >= 2:
                            success(f"   ✅ {ticker}: СИГНАЛ НА ПОКУПКУ! score={analysis.score}")
                            self.signals_detected.append(ticker)
                        elif analysis.score <= -2:
                            success(f"   🔻 {ticker}: СИГНАЛ НА SHORT! score={analysis.score}")
                            self.signals_detected.append(ticker)
                        else:
                            info(f"   ⏸️ {ticker}: HOLD (score={analysis.score})")
                    else:
                        warning(f"   ⚠️ Нет анализа для {ticker}")
                        
                except Exception as e:
                    warning(f"   ⚠️ Ошибка анализа {ticker}: {e}")
                    
        except Exception as e:
            error(f"❌ Ошибка теста сигналов: {e}")

    def _test_direct_purchase(self):
        """Прямая тестовая покупка"""
        info("\n🛒 ШАГ 6: ПРЯМАЯ ТЕСТОВАЯ ПОКУПКА...")
        
        test_ticker = 'SBER'
        figi = self._get_figi_by_ticker(test_ticker)
        
        if not figi:
            warning(f"⚠️ Не найден FIGI для {test_ticker}")
            return
        
        price = tbank.get_current_price(figi)
        if not price:
            warning(f"⚠️ Не получена цена для {test_ticker}")
            return
        
        available, total, _ = tbank.get_available_funds()
        if available < price * 10:
            warning(f"⚠️ Недостаточно средств: нужно {price * 10:.2f}₽, доступно {available:.2f}₽")
            return
        
        info(f"\n   Тестовая покупка {test_ticker}:")
        info(f"   Цена: {price:.2f}₽")
        info(f"   Доступно: {available:.2f}₽")
        info(f"   Количество: 1 шт (сумма: {price:.2f}₽)")
        
        status = tbank.get_trading_status(figi)
        if not status.get('api_trade_available', False):
            warning(f"   ⚠️ API торговля недоступна для {test_ticker}")
            return
        
        if not status.get('market_order_available', False) and not status.get('limit_order_available', False):
            warning(f"   ⚠️ Рыночные и лимитные заявки недоступны")
            return
        
        if tbank.is_confirmation_required(figi):
            warning(f"   ⚠️ {test_ticker} требует подтверждения сделок")
            info("   ➜ Будет использована эмуляция")
        
        info("\n   ⚠️ ВНИМАНИЕ! Будет выполнена РЕАЛЬНАЯ покупка!")
        info(f"   Тикер: {test_ticker}")
        info(f"   Количество: 1 шт")
        info(f"   Сумма: {price:.2f}₽")
        
        if not config.simulation_mode:
            response = input("\n   Нажмите ENTER для продолжения или введите 'n' для отмены... ")
            if response.lower() == 'n':
                info("   ❌ Отменено пользователем")
                return
        
        try:
            info("\n   Отправка заявки...")
            result = tbank.buy(figi, quantity=1, use_market=False)
            
            if result:
                success(f"\n   ✅ ПОКУПКА ВЫПОЛНЕНА! {test_ticker} 1 шт по ~{price:.2f}₽")
                self.positions_opened.append({
                    'ticker': test_ticker,
                    'quantity': 1,
                    'price': price,
                    'time': datetime.now()
                })
            else:
                error(f"\n   ❌ ПОКУПКА НЕ УДАЛАСЬ!")
                
        except Exception as e:
            error(f"\n   ❌ Ошибка покупки: {e}")
            import traceback
            error(traceback.format_exc())

    def _print_summary(self):
        """Итоговый отчёт"""
        separator("=", 80)
        success("📊 ИТОГОВЫЙ ОТЧЁТ ДИАГНОСТИКИ")
        separator("=", 80)
        
        info(f"\n🔍 Обнаруженные сигналы: {len(self.signals_detected)}")
        for ticker in self.signals_detected:
            success(f"   ✅ {ticker}")
        
        info(f"\n📋 Прошли фильтрацию: {len(self.filtered_candidates)}")
        for ticker in self.filtered_candidates:
            success(f"   ✅ {ticker}")
        
        info(f"\n🛒 Открыто позиций: {len(self.positions_opened)}")
        for pos in self.positions_opened:
            success(f"   ✅ {pos['ticker']}: {pos['quantity']} шт по {pos['price']:.2f}₽")
        
        if not self.positions_opened and self.signals_detected:
            warning("\n⚠️ ЕСТЬ СИГНАЛЫ, НО НЕТ ОТКРЫТЫХ ПОЗИЦИЙ!")
            info("   Возможные причины:")
            info("   1. Фильтрация отсекает кандидатов")
            info("   2. Недостаточно средств")
            info("   3. Инструмент требует подтверждения (30240)")
            info("   4. Широкий спред")
            info("   5. Низкая ликвидность")
            info("   6. OTC инструмент")
            
        elif self.positions_opened:
            success("\n🎉 БОТ УСПЕШНО ОТКРЫЛ ПОЗИЦИЮ!")
            
        separator("=", 80)

    def _get_figi_by_ticker(self, ticker: str) -> Optional[str]:
        """Получение FIGI по тикеру"""
        try:
            all_shares = tbank.get_all_shares(limit=500)
            for stock in all_shares:
                if stock.get('ticker') == ticker.upper():
                    return stock.get('figi')
            return None
        except:
            return None


def main():
    """Главная функция"""
    try:
        diagnostic = PositionDiagnostic()
        diagnostic.run_diagnostic()
    except KeyboardInterrupt:
        info("\n⏹️ Диагностика прервана пользователем")
    except Exception as e:
        error(f"❌ Критическая ошибка: {e}")
        import traceback
        error(traceback.format_exc())


if __name__ == "__main__":
    main()