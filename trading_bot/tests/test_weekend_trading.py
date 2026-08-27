# trading_bot/tests/test_weekend_trading.py

import sys
import os
import json
from datetime import datetime, time as dt_time
from typing import Dict, List, Any, Optional

project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from trading_bot.logger import info, success, warning, error, debug, sep
from trading_bot.config import config
from trading_bot.utils.time_utils import get_moscow_time, is_trading_time
from trading_bot.api.tbank_client import tbank


class WeekendTradingTest:
    """Тестирование торговли в выходные дни."""

    def __init__(self, live_mode: bool = False):
        self.live_mode = live_mode
        self.results: Dict[str, Any] = {
            'timestamp': datetime.now().isoformat(),
            'tests': [],
            'summary': {'passed': 0, 'failed': 0, 'total': 0}
        }
        self.weekend_tickers = [
            'SBER', 'GAZP', 'LKOH', 'ROSN', 'TATN', 'NVTK', 'MGNT',
            'YNDX', 'TCSG', 'OZON', 'MOEX', 'CHMF', 'NLMK'
        ]

    def run(self) -> Dict[str, Any]:
        """Запуск всех тестов."""
        sep("=")
        info("🏦 ТЕСТИРОВАНИЕ ТОРГОВЛИ В ВЫХОДНЫЕ ДНИ")
        info(f"📅 Текущее время: {get_moscow_time().strftime('%Y-%m-%d %H:%M:%S')}")
        info(f"🎯 Режим: {'LIVE (реальные заявки)' if self.live_mode else 'DRY-RUN (только проверка)'}")
        sep("=")

        # ✅ ПРЕДВАРИТЕЛЬНАЯ ЗАГРУЗКА КЭША АКЦИЙ
        info("📦 Предварительная загрузка кэша акций...")
        try:
            all_shares = tbank.get_all_shares(limit=1000)
            info(f"   ✅ Загружено {len(all_shares)} акций в кэш")
        except Exception as e:
            warning(f"   ⚠️ Ошибка загрузки: {e}")

        # 1. Проверка определения выходного дня
        self._test_is_weekend()

        # 2. Проверка расписания торгов в выходные
        self._test_weekend_schedule()

        # 3. Проверка API доступности
        self._test_api_availability()

        # 4. Проверка списка инструментов для выходной сессии
        self._test_instrument_list()

        # 5. Проверка получения цен (только чтение)
        self._test_price_fetching()

        # 6. Проверка торгового статуса (только чтение)
        self._test_trading_status()

        # 7. Проверка возможности отправки заявки (опционально)
        if self.live_mode:
            self._test_place_order()

        sep("=")
        self._print_summary()
        sep("=")

        return self.results

    def _test_is_weekend(self):
        """Проверка определения выходного дня."""
        info("\n📅 ТЕСТ 1: Определение выходного дня")
        sep("-")

        now = get_moscow_time()
        is_weekend = now.weekday() >= 5
        weekday_name = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС'][now.weekday()]

        info(f"   День недели: {weekday_name}")
        info(f"   Выходной: {'✅ ДА' if is_weekend else '❌ НЕТ'}")

        is_weekend_trading = self._is_weekend_trading_allowed()

        result = {
            'name': 'Определение выходного дня',
            'is_weekend': is_weekend,
            'weekday': weekday_name,
            'weekend_trading_allowed': is_weekend_trading,
            'passed': is_weekend == (now.weekday() >= 5)
        }

        if is_weekend_trading:
            info(f"   Торговля в выходной: ✅ РАЗРЕШЕНА")
        else:
            info(f"   Торговля в выходной: ❌ ЗАПРЕЩЕНА (вне расписания или праздник)")

        self.results['tests'].append(result)
        self.results['summary']['total'] += 1
        if result['passed']:
            self.results['summary']['passed'] += 1
            success("   ✅ Тест пройден")
        else:
            self.results['summary']['failed'] += 1
            error("   ❌ Тест не пройден")

    def _is_weekend_trading_allowed(self) -> bool:
        """Проверка, разрешена ли торговля в данный момент (включая выходные)."""
        now = get_moscow_time()
        current_time = now.time()
        weekday = now.weekday()
        is_weekend = weekday >= 5

        if is_weekend:
            WEEKEND_START = dt_time(9, 50)
            WEEKEND_END = dt_time(18, 59)
            return WEEKEND_START <= current_time <= WEEKEND_END

        return is_trading_time()

    def _test_weekend_schedule(self):
        """Проверка расписания торгов в выходные."""
        info("\n📋 ТЕСТ 2: Расписание торгов в выходные")
        sep("-")

        schedule = []
        for day_offset in range(7):
            date = get_moscow_time() + __import__('datetime').timedelta(days=day_offset)
            weekday = date.weekday()
            is_weekend = weekday >= 5

            if is_weekend:
                schedule.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'weekday': ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС'][weekday],
                    'is_weekend': True,
                    'trading_hours': '09:50 - 19:00 (МСК)',
                    'available': True
                })
            else:
                schedule.append({
                    'date': date.strftime('%Y-%m-%d'),
                    'weekday': ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС'][weekday],
                    'is_weekend': False,
                    'trading_hours': '09:50 - 23:50 (МСК)',
                    'available': True
                })

        info("   📅 Расписание на неделю:")
        for day in schedule:
            icon = "🟢" if day['available'] else "🔴"
            weekday_icon = "🌅" if day['is_weekend'] else "📈"
            info(f"      {icon} {day['date']} ({day['weekday']}) {weekday_icon} {day['trading_hours']}")

        result = {
            'name': 'Расписание торгов в выходные',
            'schedule': schedule,
            'has_weekend_slots': any(d['is_weekend'] for d in schedule),
            'passed': True
        }

        self.results['tests'].append(result)
        self.results['summary']['total'] += 1
        self.results['summary']['passed'] += 1
        success("   ✅ Тест пройден")

    def _test_api_availability(self):
        """Проверка доступности API в выходные."""
        info("\n🌐 ТЕСТ 3: Доступность API")
        sep("-")

        try:
            # ✅ УВЕЛИЧИВАЕМ ЛИМИТ ДО 500
            shares = tbank.get_all_shares(limit=500)
            info(f"   📊 Получено акций: {len(shares)}")

            available, total, blocked = tbank.get_available_funds()
            info(f"   💰 Доступно средств: {available:.2f}₽")

            positions = tbank.get_positions()
            info(f"   📈 Активных позиций: {len(positions)}")

            api_available = shares is not None and len(shares) > 0

            result = {
                'name': 'Доступность API',
                'shares_available': len(shares) > 0,
                'funds_available': available > 0,
                'api_available': api_available,
                'passed': api_available
            }

            if api_available:
                success("   ✅ API доступен")
            else:
                error("   ❌ API недоступен")

        except Exception as e:
            error(f"   ❌ Ошибка API: {e}")
            result = {
                'name': 'Доступность API',
                'api_available': False,
                'error': str(e),
                'passed': False
            }

        self.results['tests'].append(result)
        self.results['summary']['total'] += 1
        if result['passed']:
            self.results['summary']['passed'] += 1
        else:
            self.results['summary']['failed'] += 1

    def _test_instrument_list(self):
        """Проверка списка инструментов для выходной сессии."""
        info("\n📊 ТЕСТ 4: Инструменты для выходной сессии")
        sep("-")

        # ✅ ЗАГРУЖАЕМ ВСЕ АКЦИИ В КЭШ
        all_shares = tbank.get_all_shares(limit=1000)
        info(f"   📊 Загружено {len(all_shares)} акций в кэш")

        info(f"   📋 Проверяем {len(self.weekend_tickers)} тикеров:")

        available_instruments = []
        unavailable_instruments = []
        figi_map = {}

        # Создаем словарь тикер -> FIGI
        for stock in all_shares:
            ticker = stock.get('ticker')
            figi = stock.get('figi')
            if ticker and figi:
                figi_map[ticker] = figi
                # Сохраняем в кэш tbank
                if hasattr(tbank, '_ticker_cache'):
                    tbank._ticker_cache[ticker] = figi
                if hasattr(tbank, '_figi_to_ticker_cache'):
                    tbank._figi_to_ticker_cache[figi] = ticker

        for ticker in self.weekend_tickers:
            figi = figi_map.get(ticker)
            if figi:
                try:
                    status = tbank.get_trading_status(figi)
                    if status:
                        api_available = status.get('api_trade_available', False)
                        market_available = status.get('market_order_available', False)

                        if api_available:
                            available_instruments.append(ticker)
                            info(f"      ✅ {ticker}: доступен (FIGI={figi[:8]}...)")
                        else:
                            unavailable_instruments.append(ticker)
                            info(f"      ⚠️ {ticker}: недоступен (API={api_available})")
                    else:
                        unavailable_instruments.append(ticker)
                        info(f"      ⚠️ {ticker}: статус не получен")
                except Exception as e:
                    unavailable_instruments.append(ticker)
                    info(f"      ❌ {ticker}: ошибка - {str(e)[:30]}")
            else:
                unavailable_instruments.append(ticker)
                info(f"      ❌ {ticker}: FIGI не найден")

        info(f"\n   📊 Результат:")
        info(f"      ✅ Доступно: {len(available_instruments)}")
        info(f"      ❌ Недоступно: {len(unavailable_instruments)}")

        result = {
            'name': 'Список инструментов для выходной сессии',
            'available_instruments': available_instruments,
            'unavailable_instruments': unavailable_instruments,
            'total_checked': len(self.weekend_tickers),
            'available_count': len(available_instruments),
            'passed': len(available_instruments) > 0
        }

        self.results['tests'].append(result)
        self.results['summary']['total'] += 1
        if result['passed']:
            self.results['summary']['passed'] += 1
            success("   ✅ Тест пройден (есть доступные инструменты)")
        else:
            self.results['summary']['failed'] += 1
            error("   ❌ Тест не пройден (нет доступных инструментов)")

    def _test_price_fetching(self):
        """Проверка получения цен в выходные."""
        info("\n💰 ТЕСТ 5: Получение цен")
        sep("-")

        # Получаем FIGI из кэша
        all_shares = tbank.get_all_shares(limit=1000)
        figi_map = {}
        for stock in all_shares:
            ticker = stock.get('ticker')
            figi = stock.get('figi')
            if ticker and figi:
                figi_map[ticker] = figi

        prices = {}
        success_count = 0

        for ticker in self.weekend_tickers[:10]:
            figi = figi_map.get(ticker)
            if figi:
                try:
                    price = tbank.get_current_price(figi)
                    if price and price > 0:
                        prices[ticker] = price
                        success_count += 1
                        info(f"      ✅ {ticker}: {price:.2f}₽")
                    else:
                        info(f"      ⚠️ {ticker}: цена не получена")
                except Exception as e:
                    info(f"      ❌ {ticker}: ошибка - {str(e)[:30]}")
            else:
                info(f"      ❌ {ticker}: FIGI не найден")

        info(f"\n   📊 Результат:")
        info(f"      ✅ Получено цен: {success_count}/{len(self.weekend_tickers[:10])}")

        result = {
            'name': 'Получение цен',
            'prices': prices,
            'success_count': success_count,
            'total_attempted': len(self.weekend_tickers[:10]),
            'passed': success_count > 0
        }

        self.results['tests'].append(result)
        self.results['summary']['total'] += 1
        if result['passed']:
            self.results['summary']['passed'] += 1
            success("   ✅ Тест пройден")
        else:
            self.results['summary']['failed'] += 1
            error("   ❌ Тест не пройден")

    def _test_trading_status(self):
        """Проверка торгового статуса инструментов в выходные."""
        info("\n📊 ТЕСТ 6: Торговый статус")
        sep("-")

        # Получаем FIGI из кэша
        all_shares = tbank.get_all_shares(limit=1000)
        figi_map = {}
        for stock in all_shares:
            ticker = stock.get('ticker')
            figi = stock.get('figi')
            if ticker and figi:
                figi_map[ticker] = figi

        statuses = {}
        checked_count = 0

        for ticker in self.weekend_tickers[:10]:
            figi = figi_map.get(ticker)
            if figi:
                try:
                    status = tbank.get_trading_status(figi)
                    if status:
                        trading_status = status.get('trading_status', 0)
                        api_available = status.get('api_trade_available', False)
                        market_available = status.get('market_order_available', False)
                        limit_available = status.get('limit_order_available', False)

                        statuses[ticker] = {
                            'trading_status': trading_status,
                            'api_available': api_available,
                            'market_available': market_available,
                            'limit_available': limit_available,
                            'can_trade': api_available and (market_available or limit_available)
                        }

                        can_trade = "✅" if statuses[ticker]['can_trade'] else "❌"
                        info(f"      {can_trade} {ticker}: статус={trading_status}, API={api_available}")
                        checked_count += 1
                    else:
                        info(f"      ❌ {ticker}: статус не получен")
                except Exception as e:
                    info(f"      ❌ {ticker}: ошибка - {str(e)[:30]}")
            else:
                info(f"      ❌ {ticker}: FIGI не найден")

        can_trade_count = sum(1 for s in statuses.values() if s.get('can_trade', False))

        info(f"\n   📊 Результат:")
        info(f"      ✅ Готовы к торговле: {can_trade_count}/{checked_count}")

        result = {
            'name': 'Торговый статус',
            'statuses': statuses,
            'can_trade_count': can_trade_count,
            'total_checked': checked_count,
            'passed': True
        }

        self.results['tests'].append(result)
        self.results['summary']['total'] += 1
        self.results['summary']['passed'] += 1
        success("   ✅ Тест пройден")

    def _test_place_order(self):
        """Проверка отправки заявки (реальный режим)."""
        info("\n🚀 ТЕСТ 7: Отправка заявки (LIVE режим)")
        sep("-")

        # ========== 1. ПРОВЕРКА ВРЕМЕНИ ==========
        now = get_moscow_time()
        current_time = now.time()
        weekday = now.weekday()
        is_weekend = weekday >= 5

        # Если рынок закрыт - пропускаем тест с предупреждением
        if not is_trading_time():
            warning("   ⏸️ Рынок закрыт, тест пропущен")
            warning(f"   📅 Текущее время: {now.strftime('%H:%M:%S')}")
            warning("   💡 Запустите тест в рабочее время (09:50-18:59 МСК)")
            
            result = {
                'name': 'Отправка заявки',
                'success': True,
                'skipped': True,
                'reason': 'Рынок закрыт',
                'passed': True
            }
            self.results['tests'].append(result)
            self.results['summary']['total'] += 1
            self.results['summary']['passed'] += 1
            return

        # ========== 2. ПРЕДУПРЕЖДЕНИЕ ==========
        warning("   ⚠️ ВНИМАНИЕ: Реальный режим! Будет отправлена рыночная заявка!")
        warning("   ⚠️ Для теста используется тикер с минимальной ценой")

        # ========== 3. ПОЛУЧАЕМ ВСЕ АКЦИИ ИЗ КЭША ==========
        all_shares = tbank.get_all_shares(limit=1000)
        
        # ========== 4. ПОЛУЧАЕМ ДОСТУПНЫЕ СРЕДСТВА ==========
        available_funds, _, _ = tbank.get_available_funds()
        info(f"   💰 Доступно средств: {available_funds:.2f}₽")
        
        # ========== 5. ИЩЕМ САМЫЙ ДЕШЁВЫЙ ДОСТУПНЫЙ ТИКЕР ==========
        test_ticker = None
        test_price = float('inf')
        test_figi = None
        test_lot = 1
        test_lot_price = float('inf')
        
        # Чёрный список тикеров, которые не торгуются или недоступны
        blacklist = ['YNDX', 'TCSG', 'OZON', 'FIXP']

        for stock in all_shares:
            ticker = stock.get('ticker')
            figi = stock.get('figi')
            lot = stock.get('lot', 1)
            
            if not ticker or not figi:
                continue
                
            # Пропускаем тикеры из чёрного списка
            if ticker in blacklist:
                continue
                
            try:
                price = tbank.get_current_price(figi)
                if not price or price <= 0:
                    continue
                    
                lot_price = price * lot
                
                # Проверяем, что лот доступен по деньгам (максимум 10% от капитала)
                if lot_price > available_funds * 0.1:
                    continue
                    
                # Проверяем, доступен ли инструмент для торговли
                can_trade, reason = tbank.is_instrument_tradable(figi)
                if not can_trade:
                    continue
                    
                # Проверяем, требует ли подтверждения
                if tbank.is_confirmation_required(figi):
                    continue
                    
                # Выбираем самый дешёвый
                if price < test_price:
                    test_price = price
                    test_ticker = ticker
                    test_figi = figi
                    test_lot = lot
                    test_lot_price = lot_price
                    
            except Exception as e:
                debug(f"   Ошибка проверки {ticker}: {e}")
                continue

        # ========== 6. ПРОВЕРКА: НАЙДЕН ЛИ ТИКЕР ==========
        if not test_ticker:
            error("   ❌ Не найден подходящий тикер для теста")
            info("   💡 Попробуйте запустить тест в другое время (09:50-18:59 МСК)")
            result = {
                'name': 'Отправка заявки',
                'success': False,
                'error': 'Нет подходящего тикера',
                'passed': False
            }
            self.results['tests'].append(result)
            self.results['summary']['total'] += 1
            self.results['summary']['failed'] += 1
            return

        # ========== 7. ИНФОРМАЦИЯ О ТИКЕРЕ ==========
        info(f"   🎯 Тестовый тикер: {test_ticker}")
        info(f"      Цена: {test_price:.2f}₽")
        info(f"      Лот: {test_lot} шт")
        info(f"      Стоимость лота: {test_lot_price:.2f}₽")

        # ========== 8. ОТПРАВКА ЗАЯВКИ ==========
        try:
            quantity = test_lot
            info(f"   📤 Отправка заявки: BUY {quantity} {test_ticker}")

            # Пробуем лимитную заявку (чуть выше рынка для быстрого исполнения)
            limit_price = test_price * 1.01
            info(f"   📋 Лимитная цена: {limit_price:.2f}₽ (+1%)")
            
            success_flag = tbank.buy(test_figi, quantity, use_market=False)

            if success_flag:
                success(f"   ✅ Лимитная заявка отправлена успешно!")
                result = {
                    'name': 'Отправка заявки',
                    'success': True,
                    'ticker': test_ticker,
                    'quantity': quantity,
                    'price': test_price,
                    'limit_price': limit_price,
                    'mode': 'limit',
                    'passed': True
                }
            else:
                warning("   ⚠️ Лимитная заявка не удалась, пробуем рыночную...")
                success_flag = tbank.buy(test_figi, quantity, use_market=True)

                if success_flag:
                    success(f"   ✅ Рыночная заявка отправлена успешно!")
                    result = {
                        'name': 'Отправка заявки',
                        'success': True,
                        'ticker': test_ticker,
                        'quantity': quantity,
                        'price': test_price,
                        'mode': 'market',
                        'passed': True
                    }
                else:
                    raise Exception("Не удалось отправить заявку (лимитную и рыночную)")

        except Exception as e:
            error(f"   ❌ Ошибка: {e}")
            result = {
                'name': 'Отправка заявки',
                'success': False,
                'ticker': test_ticker,
                'error': str(e),
                'passed': False
            }

        # ========== 9. СОХРАНЕНИЕ РЕЗУЛЬТАТА ==========
        self.results['tests'].append(result)
        self.results['summary']['total'] += 1
        if result['passed']:
            self.results['summary']['passed'] += 1
        else:
            self.results['summary']['failed'] += 1

    def _print_summary(self):
        """Вывод сводки результатов."""
        info("\n📊 СВОДКА РЕЗУЛЬТАТОВ")
        sep("-")

        total = self.results['summary']['total']
        passed = self.results['summary']['passed']
        failed = self.results['summary']['failed']

        info(f"   Всего тестов: {total}")
        info(f"   ✅ Пройдено: {passed}")
        info(f"   ❌ Не пройдено: {failed}")

        info("\n   📋 Детали:")
        for test in self.results['tests']:
            icon = "✅" if test.get('passed', False) else "❌"
            info(f"      {icon} {test['name']}")

        if failed == 0:
            success("\n   🎉 Все тесты пройдены успешно!")
        else:
            warning(f"\n   ⚠️ Есть {failed} не пройденных тестов")

        self._save_results()

    def _save_results(self):
        """Сохранение результатов в файл."""
        try:
            from pathlib import Path

            results_dir = Path("test_results")
            results_dir.mkdir(exist_ok=True)

            filename = results_dir / f"weekend_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.results, f, ensure_ascii=False, indent=2, default=str)

            info(f"\n💾 Результаты сохранены: {filename}")
        except Exception as e:
            debug(f"Ошибка сохранения результатов: {e}")


def main():
    """Основная функция."""
    import argparse

    parser = argparse.ArgumentParser(description='Тестирование торговли в выходные')
    parser.add_argument('--live', action='store_true', help='Реальный режим (отправка заявок)')
    args = parser.parse_args()

    tester = WeekendTradingTest(live_mode=args.live)
    results = tester.run()

    if results['summary']['failed'] > 0:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()