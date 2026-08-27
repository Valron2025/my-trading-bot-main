"""Основной торговый цикл - сердце бота"""

import time
import threading
from datetime import datetime, time as dt_time
from typing import Optional, List, Dict, Any

from ..config import config
from ..logger import info, success, error, warning, debug
from ..utils.time_utils import get_moscow_time, is_trading_time, is_holiday, is_exchange_time


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


def _get_telegram():
    from trading_bot.telegram.telegram_notifier import get_telegram_notifier
    return get_telegram_notifier()


class TradingLoop:
    """Основной торговый цикл"""

    def __init__(self, bot):
        self.bot = bot
        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._cycle_count = 0
        self._last_cycle_time = 0
        self._last_short_status = None
        self._last_market_log_cycle = 0
        self._last_memory_cleanup = 0
        self._last_overnight_check: Optional[datetime] = None
        self._stats = {
            'cycles': 0,
            'errors': 0,
            'positions_opened': 0,
            'positions_closed': 0,
            'margin_warnings': 0,
        }

    def start(self):
        if self._running:
            warning("⚠️ Торговый цикл уже запущен")
            return
        self._running = True
        self._thread = threading.Thread(target=self._run, daemon=True, name="TradingLoop")
        self._thread.start()
        success("🔄 Торговый цикл запущен")
        debug(f"   ➜ Интервал цикла: {config.adaptive_cycle_seconds} сек")
        debug(f"   ➜ Макс. позиций: {config.max_positions}")
        debug(f"   ➜ SHORT: {'ВКЛ' if config.use_short else 'ВЫКЛ'}")

    def stop(self):
        if not self._running:
            warning("⚠️ Торговый цикл уже остановлен")
            return
        self._running = False
        info("⏳ Ожидание завершения текущего цикла...")
        if self._thread:
            self._thread.join(timeout=10)
            if self._thread.is_alive():
                warning("⚠️ Торговый цикл не завершился за 10 секунд")
        success("🛑 Торговый цикл остановлен")
        self._log_final_stats()

    def _log_final_stats(self):
        """Логирование финальной статистики"""
        info("\n📊 ФИНАЛЬНАЯ СТАТИСТИКА ТОРГОВОГО ЦИКЛА")
        info(f"   🔄 Всего циклов: {self._stats['cycles']}")
        info(f"   ❌ Ошибок: {self._stats['errors']}")
        info(f"   📈 Открыто позиций: {self._stats['positions_opened']}")
        info(f"   📉 Закрыто позиций: {self._stats['positions_closed']}")
        info(f"   ⚠️ Предупреждений по марже: {self._stats['margin_warnings']}")

    def _run(self):
        """Основной цикл"""
        info("🔄 TradingLoop запущен")
        debug(f"   ➜ Режим: {'СИМУЛЯЦИЯ' if config.simulation_mode else 'РЕАЛЬНЫЙ'}")
        debug(f"   ➜ OTC режим: {'ВКЛ' if config.is_otc_mode else 'ВЫКЛ'}")

        # Инициализация
        self._sync_positions()
        self._adaptive_configuration(0)
        self._update_trading_mode()
        self._apply_trading_parameters()
        
        info("🚀 ЗАПУСК ПЕРВОГО ТОРГОВОГО ЦИКЛА...")
        info("⏳ Ожидание 2 секунды перед первым циклом...")
        time.sleep(2)
        
        info("✅ Торговый цикл готов к работе, входим в основной цикл...")
        info("🔄 ВХОД В ОСНОВНОЙ ЦИКЛ WHILE...")

        while self._running:
            try:
                cycle_start = time.time()
                self._cycle_count += 1
                self._stats['cycles'] += 1
                
                # Очистка памяти каждые 100 циклов
                if self._cycle_count % 100 == 0:
                    self.cleanup_memory()
                    self._last_memory_cleanup = cycle_start

                info(f"\n{'═' * 65}")
                info(f"🔄 ЦИКЛ #{self._cycle_count} | {datetime.now().strftime('%H:%M:%S')}")
                info(f"{'═' * 65}")

                # ========== ШАГ 1: Проверка времени торгов ==========
                info("⏰ ШАГ 1: Проверка времени торгов...")
                trading_allowed = self._check_trading_time()
                info(f"⏰ Торговля разрешена: {trading_allowed}")

                if not trading_allowed:
                    debug("⏸️ Торговое время выключено")
                    time.sleep(30)
                    continue

                # ========== ШАГ 2: Получение капитала ==========
                info("💰 ШАГ 2: Получение капитала...")
                available, total_capital, blocked = self._get_capital()
                info(f"💰 КАПИТАЛ: {total_capital:.0f}₽ | СВОБОДНО: {available:.0f}₽ | ЗАБЛОКИРОВАНО: {blocked:.0f}₽")
                
                if total_capital <= 0:
                    warning("⚠️ Нулевой капитал, пропускаем цикл")
                    time.sleep(30)
                    continue

                # ========== ШАГ 3: Настройка SHORT ==========
                info("🔻 ШАГ 3: Настройка SHORT...")
                self._configure_short(total_capital)

                # ========== ШАГ 4: Получение позиций ==========
                info("📈 ШАГ 4: Получение позиций...")
                positions, current_positions = self._get_positions()
                info(f"📈 ПОЗИЦИЙ: {current_positions}/{config.max_positions}")
                
                if current_positions > 0:
                    self._log_positions(positions)

                # ========== ШАГ 5: Проверка маржи ==========
                info("📊 ШАГ 5: Проверка маржи...")
                margin_rate = self._check_margin()
                self._handle_margin_status(margin_rate)

                # ========== ШАГ 6: Закрытие позиций ==========
                info("🔒 ШАГ 6: Проверка необходимости закрытия позиций...")
                closed = self._close_positions_if_needed(positions, total_capital)
                if closed > 0:
                    self._stats['positions_closed'] += closed
                    info(f"✅ Закрыто позиций: {closed}")

                # ========== ШАГ 7: Обновление режима торгов ==========
                info("🌙 ШАГ 7: Обновление режима торгов...")
                self._update_trading_mode()
                self._apply_trading_parameters()

                # ========== ШАГ 8: Открытие новых позиций ==========
                if current_positions < config.max_positions and available > config.min_trade_amount:
                    info(f"🔍 ШАГ 8: ПОИСК СИГНАЛОВ... (лимит: {config.max_positions - current_positions})")
                    opened = self._open_positions(total_capital, available, current_positions)
                    if opened > 0:
                        self._stats['positions_opened'] += opened
                        info(f"✅ Открыто позиций: {opened}")
                else:
                    if current_positions >= config.max_positions:
                        info(f"⏸️ ЛИМИТ ПОЗИЦИЙ: {current_positions}/{config.max_positions}")
                    if available <= config.min_trade_amount:
                        info(f"⏸️ НЕДОСТАТОЧНО СРЕДСТВ: {available:.0f}₽ < {config.min_trade_amount}₽")

                # ========== ШАГ 9: Проверка стоп-лоссов ==========
                info("🛑 ШАГ 9: Проверка стоп-лоссов...")
                self._check_positions()

                # ========== 🆕 ШАГ 10: УПРАВЛЕНИЕ ПОЗИЦИЯМИ ПЕРЕД НОЧЬЮ ==========
                self._check_overnight_positions()

                # ========== ЛОГИРОВАНИЕ КОНФИГУРАЦИИ (каждые 10 циклов) ==========
                if self._cycle_count % 10 == 0:
                    self._log_configuration()

                # ========== Пауза ==========
                cycle_time = time.time() - cycle_start
                sleep_time = self._calculate_sleep_time(cycle_time)
                info(f"⏳ ПАУЗА: {sleep_time:.1f} сек (цикл занял {cycle_time:.1f} сек)")
                info(f"✅ ЦИКЛ #{self._cycle_count} ЗАВЕРШЁН")
                time.sleep(sleep_time)

            except Exception as e:
                self._stats['errors'] += 1
                error(f"❌ КРИТИЧЕСКАЯ ОШИБКА В ЦИКЛЕ: {e}")
                import traceback
                error(traceback.format_exc())
                info("⏳ Ждём 30 секунд перед восстановлением...")
                time.sleep(30)

        info("🛑 TradingLoop остановлен")

    # ==================== ВСПОМОГАТЕЛЬНЫЕ МЕТОДЫ ====================

    def _check_overnight_positions(self):
        """
        ШАГ 10: Проверка позиций перед ночью.
        Выполняется в 18:45 или при остановке бота.
        """
        try:
            now = get_moscow_time()
            current_time = now.time()
            weekday = now.weekday()
            is_weekend = weekday >= 5

            OVERNIGHT_CHECK_START = dt_time(18, 45)
            OVERNIGHT_CHECK_END = dt_time(18, 59)

            should_check = False
            check_reason = ""

            if OVERNIGHT_CHECK_START <= current_time <= OVERNIGHT_CHECK_END:
                should_check = True
                check_reason = "закрытие основной сессии"
            elif is_weekend and current_time >= dt_time(17, 0):
                should_check = True
                check_reason = "выходной день (закрытие позиций перед выходными)"

            if not should_check:
                return

            positions = self.bot._get_positions()
            if not positions:
                return

            if self._last_overnight_check:
                if (get_moscow_time() - self._last_overnight_check).seconds < 1800:
                    debug("⏸️ Overnight проверка уже выполнялась в этом часу")
                    return

            info(f"\n{'=' * 60}")
            info(f"🌙 ШАГ 10: Управление позициями перед ночью ({check_reason})")
            info(f"{'=' * 60}")

            if hasattr(self.bot, 'check_overnight_positions'):
                results = self.bot.check_overnight_positions()
                self._last_overnight_check = get_moscow_time()

                if results:
                    info(f"📊 Результаты управления:")
                    info(f"   ✅ Закрыто: {results.get('closed', 0)}")
                    info(f"   🌙 Оставлено: {results.get('held', 0)}")
                    info(f"   📊 Всего: {results.get('total', 0)}")

            info(f"{'=' * 60}")

        except Exception as e:
            error(f"❌ Ошибка в _check_overnight_positions: {e}")
            import traceback
            error(traceback.format_exc())

    def _check_trading_time(self) -> bool:
        """Проверка времени торгов с учётом праздников, режимов и открытых позиций"""
        try:
            if is_holiday():
                info("📅 Праздничный день, торговля запрещена")
                return False

            # Если есть открытые позиции - разрешаем торговать (для управления рисками)
            try:
                from trading_bot.risk.position_manager import position_manager
                positions = position_manager.get_all_positions()
                if positions:
                    debug(f"📊 Есть {len(positions)} позиций, торговля разрешена для управления")
                    return True
            except Exception:
                pass

            return is_trading_time()
            
        except Exception as e:
            error(f"Ошибка проверки времени торгов: {e}")
            return False

    def _get_capital(self) -> tuple:
        """Получение капитала с обработкой ошибок"""
        try:
            available, total, blocked = _get_tbank().get_available_funds()
            
            if total < 0 or available < 0:
                warning(f"⚠️ Некорректные данные капитала: total={total}, available={available}")
                return 0.0, 0.0, 0.0
            
            if total != self.bot._last_capital:
                debug(f"📊 Капитал изменился: {self.bot._last_capital:.0f}₽ → {total:.0f}₽")
                self.bot._last_capital = total
            
            return available, total, blocked
            
        except Exception as e:
            error(f"❌ Ошибка получения капитала: {e}")
            return 0.0, 0.0, 0.0

    def _configure_short(self, total_capital: float):
        """Настройка SHORT с детальным логированием"""
        try:
            if total_capital <= 0:
                return

            short_enabled, short_reason = config.update_short_settings(total_capital)
            
            margin_allowed, margin_reason = _get_tbank().check_margin_trading_allowed()
            
            if not margin_allowed:
                warning(f"🔻 SHORT недоступен: {margin_reason}")
                config.use_short = False
                return

            if short_enabled != self._last_short_status:
                if short_enabled:
                    success(f"🔻 SHORT АКТИВИРОВАН! Капитал: {total_capital:.0f}₽")
                    success(f"   ➜ Порог VWAP: {config.short_vwap_threshold:.2f}")
                    success(f"   ➜ Порог объёма: {config.short_volume_spike:.1f}x")
                    success(f"   ➜ Score порог: ≤ {config.short_score_threshold}")
                else:
                    warning(f"🔻 SHORT ДЕАКТИВИРОВАН: {short_reason}")
                    if total_capital < config.min_capital_for_short:
                        warning(f"   ➜ Нужно минимум {config.min_capital_for_short}₽ для SHORT")
                
                telegram = _get_telegram()
                if telegram:
                    status_text = "✅ ВКЛЮЧЁН" if short_enabled else "❌ ВЫКЛЮЧЕН"
                    telegram.send_message(f"🔻 SHORT {status_text}\nКапитал: {total_capital:.0f}₽")
                
                self._last_short_status = short_enabled

            if self._cycle_count - self._last_market_log_cycle >= 10:
                self._update_market_conditions()
                self._last_market_log_cycle = self._cycle_count

        except Exception as e:
            error(f"Ошибка настройки SHORT: {e}")

    def _update_market_conditions(self):
        """Обновление рыночных условий"""
        try:
            from trading_bot.analysis.market_analyzer import market_analyzer
            market_conditions = market_analyzer.analyze_market_conditions()
            
            config.update_market_conditions(
                volatility=market_conditions.volatility,
                trend=market_conditions.trend
            )
            
            vol_icon = "📈" if market_conditions.trend > 0 else "📉" if market_conditions.trend < 0 else "➡️"
            info(f"{vol_icon} РЫНОК: волатильность={market_conditions.volatility * 100:.1f}%, "
                 f"тренд={market_conditions.trend:.2f} | {market_conditions.trend_direction}")
            
            self._adaptive_configuration(self.bot._last_capital)
            
        except Exception as e:
            debug(f"Не удалось получить рыночные условия: {e}")

    def _get_positions(self) -> tuple:
        """Получение позиций с детальным логированием"""
        try:
            positions = self.bot._get_positions()
            
            if not isinstance(positions, list):
                warning(f"⚠️ Некорректный формат позиций: {type(positions)}")
                return [], 0
            
            current_positions = len(positions)
            
            try:
                from trading_bot.risk.position_manager import position_manager
                pm_positions = position_manager.get_all_positions()
                if len(pm_positions) != current_positions:
                    debug(f"📊 Расхождение позиций: API={current_positions}, PM={len(pm_positions)}")
            except:
                pass
            
            return positions, current_positions
            
        except Exception as e:
            error(f"Ошибка получения позиций: {e}")
            return [], 0

    def _log_positions(self, positions: List[Dict[str, Any]]):
        """Детальное логирование позиций"""
        try:
            total_pnl = 0
            total_value = 0
            
            for i, pos in enumerate(positions[:5], 1):
                figi = pos.get('figi', 'unknown')
                ticker = self.bot._get_ticker_by_figi(figi) or figi[:12]
                qty = pos.get('quantity', 0)
                avg = pos.get('avg_price', 0)
                side = "SHORT" if qty < 0 else "LONG"
                cur = _get_tbank().get_current_price(figi)
                
                if cur:
                    if qty < 0:
                        pnl = (avg - cur) * abs(qty)
                    else:
                        pnl = (cur - avg) * qty
                    
                    total_pnl += pnl
                    total_value += abs(qty) * cur
                    
                    icon = "🟢" if pnl > 0 else "🔴" if pnl < 0 else "⚪"
                    pnl_color = "+" if pnl > 0 else ""
                    info(f"   {icon} {side} {ticker}: {abs(qty)}шт | {avg:.2f}→{cur:.2f} | {pnl_color}{pnl:+.2f}₽")
            
            if len(positions) > 5:
                info(f"   ... и ещё {len(positions) - 5} позиций")
            
            if total_pnl != 0:
                pnl_icon = "🟢" if total_pnl > 0 else "🔴"
                info(f"   {pnl_icon} Суммарный P&L: {total_pnl:+.2f}₽")
            
            self.bot._last_pnl = total_pnl
            
        except Exception as e:
            debug(f"Ошибка логирования позиций: {e}")

    def _check_margin(self) -> float:
        """Проверка маржи с детальным логированием"""
        try:
            margin_info = _get_tbank().get_margin_info()
            
            if not margin_info:
                debug("📊 Маржинальная информация недоступна")
                return 0.0
            
            margin_rate = margin_info.get('margin_rate', 0)
            
            if margin_rate > 0:
                debug(f"📊 МАРЖА: {margin_rate:.1f}% "
                      f"(ликвидно: {margin_info.get('liquid_portfolio', 0):.0f}₽, "
                      f"использовано: {margin_info.get('used_margin', 0):.0f}₽)")
            
            return margin_rate
            
        except Exception as e:
            debug(f"Ошибка проверки маржи: {e}")
            return 0.0

    def _handle_margin_status(self, margin_rate: float):
        """Обработка статуса маржи с уведомлениями"""
        try:
            if margin_rate > 85:
                error(f"🔥 КРИТИЧЕСКАЯ МАРЖА: {margin_rate:.1f}%!")
                self._stats['margin_warnings'] += 1
                
                telegram = _get_telegram()
                if telegram:
                    telegram.send_error(f"🔥 КРИТИЧЕСКАЯ МАРЖА {margin_rate:.1f}%! Закрываем позиции")
                
                self.bot.emergency_close_all_positions()
                
            elif margin_rate > 70:
                warning(f"⚠️ ВЫСОКАЯ МАРЖА: {margin_rate:.1f}%")
                
                if margin_rate > 75:
                    warning("⚠️ Рекомендуется закрыть часть позиций")
                    
                    telegram = _get_telegram()
                    if telegram:
                        telegram.send_warning(f"⚠️ ВЫСОКАЯ МАРЖА {margin_rate:.1f}%")
                        
            elif margin_rate > 50:
                info(f"📊 МАРЖА: {margin_rate:.1f}%")
                
            if hasattr(self.bot, 'metrics') and self.bot.metrics:
                self.bot.metrics.update_margin_rate(margin_rate)
                
        except Exception as e:
            debug(f"Ошибка обработки маржи: {e}")

    def _close_positions_if_needed(self, positions: List[Dict[str, Any]], total_capital: float) -> int:
        """Закрытие позиций при необходимости с детальным логированием"""
        try:
            if not positions:
                debug("📊 Нет позиций для закрытия")
                return 0
            
            closed = 0
            now = get_moscow_time()
            current_time = now.time()
            
            if not hasattr(self.bot, 'position_closer') or not self.bot.position_closer:
                warning("⚠️ PositionCloser не инициализирован")
                return 0

            # ========== 1. ЗАКРЫТИЕ ПО ВРЕМЕНИ ==========
            try:
                closed += self._close_by_time(current_time, positions)
            except Exception as e:
                error(f"Ошибка закрытия по времени: {e}")
            
            # ========== 2. ЗАКРЫТИЕ ПО МАРЖЕ ==========
            try:
                margin_rate = self._check_margin()
                if margin_rate > 80:
                    warning(f"⚠️ Закрытие позиций по марже ({margin_rate:.1f}%)")
                    try:
                        if hasattr(self.bot.position_closer, 'emergency_close_all'):
                            closed += self.bot.position_closer.emergency_close_all()
                        elif hasattr(self.bot.position_closer, 'close_all_positions'):
                            closed += self.bot.position_closer.close_all_positions()
                    except Exception as e:
                        error(f"Ошибка закрытия по марже: {e}")
            except Exception as e:
                error(f"Ошибка проверки маржи: {e}")
            
            # ========== 3. ✅ ИСПРАВЛЕНО: ЗАКРЫТИЕ ПО ДНЕВНОМУ ЛИМИТУ ==========
            try:
                if hasattr(self.bot, 'daily_loss_checker') and self.bot.daily_loss_checker:
                    try:
                        # ✅ Используем правильный метод
                        if self.bot.daily_loss_checker.should_close_positions():
                            warning("⚠️ Дневной лимит убытка превышен — закрываем все позиции")
                            if hasattr(self.bot.position_closer, 'close_all_positions'):
                                closed += self.bot.position_closer.close_all_positions()
                            elif hasattr(self.bot.position_closer, 'emergency_close_all'):
                                closed += self.bot.position_closer.emergency_close_all()
                            else:
                                # Fallback: закрываем каждую позицию
                                for pos in positions:
                                    figi = pos.get('figi')
                                    if figi and hasattr(self.bot.position_closer, 'close_position'):
                                        if self.bot.position_closer.close_position(figi):
                                            closed += 1
                    except Exception as e:
                        error(f"Ошибка проверки дневного лимита: {e}")
            except Exception as e:
                error(f"Ошибка доступа к daily_loss_checker: {e}")
            
            # ========== 4. ЗАКРЫТИЕ ПО ПРОСАДКЕ ==========
            try:
                if hasattr(self.bot, 'drawdown_tracker') and self.bot.drawdown_tracker:
                    try:
                        if self.bot.drawdown_tracker.check():
                            warning("⚠️ Закрытие позиций по просадке")
                            if hasattr(self.bot.position_closer, 'close_all_positions'):
                                closed += self.bot.position_closer.close_all_positions()
                            elif hasattr(self.bot.position_closer, 'emergency_close_all'):
                                closed += self.bot.position_closer.emergency_close_all()
                    except Exception as e:
                        error(f"Ошибка проверки просадки: {e}")
            except Exception as e:
                error(f"Ошибка доступа к drawdown_tracker: {e}")
            
            # ========== 5. ПРОВЕРКА СТОП-ЛОССОВ ==========
            try:
                from trading_bot.risk.position_manager import position_manager
                if hasattr(position_manager, 'check_all_positions'):
                    position_manager.check_all_positions()
                    debug("🛑 Стоп-лоссы проверены")
            except Exception as e:
                debug(f"Ошибка проверки стоп-лоссов: {e}")
            
            if closed > 0:
                info(f"📊 Закрыто {closed} позиций")
                
            return closed
            
        except Exception as e:
            error(f"❌ Критическая ошибка в _close_positions_if_needed: {e}")
            import traceback
            error(traceback.format_exc())
            return 0

    def _close_by_time(self, current_time: dt_time, positions: List[Dict[str, Any]]) -> int:
        """Закрытие позиций по времени"""
        try:
            if not positions:
                return 0
            
            closed = 0
            
            if not hasattr(self.bot, 'position_closer') or not self.bot.position_closer:
                return 0
            
            MAIN_END = dt_time(18, 59)
            
            if current_time >= dt_time(18, 54) and current_time <= MAIN_END:
                minutes_left = (dt_time(18, 59, 0).hour * 60 + dt_time(18, 59, 0).minute -
                            current_time.hour * 60 - current_time.minute)
                
                if minutes_left <= 5 and minutes_left > 0:
                    info(f"⏰ ДО ЗАКРЫТИЯ ОСНОВНОЙ СЕССИИ: {minutes_left} мин")
                    try:
                        if hasattr(self.bot.position_closer, 'close_all_positions_forced'):
                            closed += self.bot.position_closer.close_all_positions_forced("main", minutes_left)
                        elif hasattr(self.bot.position_closer, 'close_all_positions'):
                            closed += self.bot.position_closer.close_all_positions()
                    except Exception as e:
                        error(f"Ошибка закрытия по времени (основная сессия): {e}")
            
            EVENING_END = dt_time(23, 49, 59)
            
            if current_time >= dt_time(23, 44) and current_time <= EVENING_END:
                minutes_left = (dt_time(23, 49, 0).hour * 60 + dt_time(23, 49, 0).minute -
                            current_time.hour * 60 - current_time.minute)
                
                if minutes_left <= 5 and minutes_left > 0:
                    info(f"⏰ ДО ЗАКРЫТИЯ ВЕЧЕРНЕЙ СЕССИИ: {minutes_left} мин")
                    try:
                        if hasattr(self.bot.position_closer, 'close_all_positions_forced'):
                            closed += self.bot.position_closer.close_all_positions_forced("evening", minutes_left)
                        elif hasattr(self.bot.position_closer, 'close_all_positions'):
                            closed += self.bot.position_closer.close_all_positions()
                    except Exception as e:
                        error(f"Ошибка закрытия по времени (вечерняя сессия): {e}")
            
            return closed
            
        except Exception as e:
            error(f"Ошибка в _close_by_time: {e}")
            return 0

    def _update_trading_mode(self):
        """Обновление режима торгов с детальным логированием"""
        try:
            now = get_moscow_time()
            current_time = now.time()
            weekday = now.weekday()
            
            OTC_START = dt_time(6, 50)
            OTC_END = dt_time(23, 49, 59)
            is_weekend = weekday >= 5
            is_otc_hours = OTC_START <= current_time <= OTC_END
            
            old_mode = config.is_otc_mode
            config.is_otc_mode = is_weekend or (is_otc_hours and not is_trading_time())
            
            if old_mode != config.is_otc_mode:
                if config.is_otc_mode:
                    info("🌙 ПЕРЕКЛЮЧЕНИЕ В OTC РЕЖИМ")
                    info("   ➜ Применяем мягкие параметры фильтрации")
                    info("   ➜ Увеличиваем допустимый спред")
                    info("   ➜ Снижаем минимальный объём")
                else:
                    info("🏛️ ПЕРЕКЛЮЧЕНИЕ В БИРЖЕВОЙ РЕЖИМ")
                    info("   ➜ Применяем стандартные параметры фильтрации")
                
                self._apply_trading_parameters()
                
                telegram = _get_telegram()
                if telegram:
                    mode_text = "OTC (внебиржевой)" if config.is_otc_mode else "Биржевой"
                    telegram.send_info(f"🌙 Режим торгов: {mode_text}")
                    
        except Exception as e:
            debug(f"Ошибка обновления режима торгов: {e}")

    # ✅ ИСПРАВЛЕНО: используем метод update_for_otc_mode
    def _apply_trading_parameters(self):
        """Применение параметров торговли в зависимости от режима"""
        try:
            from trading_bot.analysis.instrument_filter import instrument_filter
            
            # ✅ ИСПОЛЬЗУЕМ МЕТОД
            instrument_filter.update_for_otc_mode(config.is_otc_mode)
            
            # Обновляем настройки в конфиге
            if config.is_otc_mode:
                config.min_trade_amount = config.otc_min_trade_amount
                debug(f"   📊 OTC параметры: мин.сумма={config.otc_min_trade_amount}₽")
            else:
                config.min_trade_amount = config.exchange_min_trade_amount
                debug(f"   📊 Биржевые параметры: мин.сумма={config.exchange_min_trade_amount}₽")
                
        except Exception as e:
            error(f"Ошибка применения торговых параметров: {e}")

    def _adaptive_configuration(self, total_capital: float):
        """Адаптивная настройка под капитал с детальным логированием"""
        try:
            if total_capital <= 0:
                return
            
            mode = config.get_capital_mode(total_capital)
            old_config = {
                'max_positions': config.max_positions,
                'position_size': config.adaptive_position_size_pct,
                'stop_loss': config.stop_loss_pct,
                'take_profit': config.take_profit_pct,
                'cycle_seconds': config.adaptive_cycle_seconds,
                'min_trade_amount': config.min_trade_amount,
            }
            
            config.long_score_threshold = config.get_adaptive_long_threshold(total_capital)
            config.adaptive_position_size_pct = config.get_adaptive_position_size(total_capital)
            config.stop_loss_pct = config.get_adaptive_stop_loss(total_capital)
            config.take_profit_pct = config.get_adaptive_take_profit(total_capital)
            config.adaptive_cycle_seconds = config.get_adaptive_cycle(total_capital)
            config.min_trade_amount = config.get_adaptive_min_trade_amount(total_capital)
            config.max_positions = config.get_adaptive_max_positions(total_capital)
            config.total_capital = total_capital
            
            changes = []
            if old_config['max_positions'] != config.max_positions:
                changes.append(f"позиции: {old_config['max_positions']}→{config.max_positions}")
            if old_config['position_size'] != config.adaptive_position_size_pct:
                changes.append(f"размер: {old_config['position_size']*100:.0f}%→{config.adaptive_position_size_pct*100:.0f}%")
            if old_config['stop_loss'] != config.stop_loss_pct:
                changes.append(f"SL: {old_config['stop_loss']}%→{config.stop_loss_pct}%")
            
            if changes:
                info(f"⚙️ АДАПТАЦИЯ ПОД КАПИТАЛ {total_capital:.0f}₽")
                info(f"   ➜ Режим: {mode.get('message', 'unknown')}")
                for change in changes:
                    info(f"   ➜ {change}")
                
                debug(f"   📊 Полная конфигурация:")
                debug(f"      LONG порог: ≥ {config.long_score_threshold}")
                debug(f"      SHORT порог: ≤ {config.short_score_threshold}")
                debug(f"      Таймаут: {config.adaptive_timeout_minutes} мин")
                debug(f"      Цикл: {config.adaptive_cycle_seconds} сек")
                
        except Exception as e:
            error(f"Ошибка адаптивной конфигурации: {e}")

    def _open_positions(self, total_capital: float, available_funds: float, current_positions: int) -> int:
        """Открытие новых позиций с детальным логированием"""
        try:
            if available_funds < config.min_trade_amount:
                debug(f"⏸️ Недостаточно средств: {available_funds:.0f}₽ < {config.min_trade_amount}₽")
                return 0
            
            max_new = config.max_positions - current_positions
            if max_new <= 0:
                debug(f"⏸️ Достигнут лимит позиций: {current_positions}/{config.max_positions}")
                return 0
            
            debug(f"🔍 Поиск сигналов (макс. новых: {max_new})")
            
            self.bot._find_and_open_positions(
                total_capital=total_capital,
                available_funds=available_funds,
                current_positions=current_positions,
                minutes_left=0,
                session="main"
            )
            
            new_positions = self.bot._get_positions()
            opened = len(new_positions) - current_positions
            
            if opened > 0:
                success(f"✅ Открыто {opened} новых позиций")
                debug(f"   ➜ Всего позиций: {len(new_positions)}/{config.max_positions}")
            else:
                debug("ℹ️ Новые позиции не открыты")
            
            return opened
            
        except Exception as e:
            error(f"Ошибка открытия позиций: {e}")
            return 0

    def _check_positions(self):
        """Проверка стоп-лоссов и тейк-профитов"""
        try:
            from trading_bot.risk.position_manager import position_manager
            
            position_manager.check_all_positions()
            
            if hasattr(self.bot, 'trailing_manager') and self.bot.trailing_manager:
                self.bot.trailing_manager.check_all()
                debug("🔄 Трейлинг-стопы проверены")
            
            stop_orders = _get_tbank().get_stop_orders()
            if stop_orders:
                debug(f"📊 Активных стоп-приказов: {len(stop_orders)}")
            
        except Exception as e:
            debug(f"Ошибка проверки позиций: {e}")

    def _calculate_sleep_time(self, cycle_time: float) -> float:
        """Расчёт времени паузы с учётом ошибок"""
        try:
            if hasattr(self, '_stats') and self._stats.get('errors', 0) > 0:
                error_penalty = min(10, self._stats['errors'] * 2)
                base_sleep = max(config.adaptive_cycle_seconds, 15)
            else:
                base_sleep = config.adaptive_cycle_seconds
            
            import random
            jitter = random.uniform(-0.5, 0.5)
            
            now = get_moscow_time()
            if 6 <= now.hour < 10:
                base_sleep = max(5, base_sleep * 0.7)
            elif 19 <= now.hour < 23:
                base_sleep = max(10, base_sleep * 1.3)
            
            sleep_time = max(5, base_sleep - cycle_time + jitter)
            
            return sleep_time
            
        except Exception as e:
            debug(f"Ошибка расчёта паузы: {e}")
            return 10.0

    def _log_configuration(self):
        """Логирование текущей конфигурации"""
        try:
            info(f"\n{'─' * 45}")
            info(f"⚙️ ТЕКУЩАЯ КОНФИГУРАЦИЯ")
            info(f"   🎯 TP: +{config.take_profit_pct}% | 🛑 SL: -{config.stop_loss_pct}% | 🔻 TS: {config.trailing_stop_pct}%")
            info(f"   📊 Размер позиции: {config.adaptive_position_size_pct * 100:.0f}%")
            info(f"   🔻 SHORT: {'✅ ВКЛЮЧЁН' if config.use_short else '❌ ВЫКЛЮЧЕН'}")
            info(f"   🎫 LONG порог: ≥ {config.long_score_threshold} | SHORT порог: ≤ {config.short_score_threshold}")
            info(f"   ⏰ Таймаут: {config.adaptive_timeout_minutes} мин | 🔄 Цикл: {config.adaptive_cycle_seconds} сек")
            info(f"   🌙 OTC режим: {'✅ ДА' if config.is_otc_mode else '❌ НЕТ'}")
            info(f"   💰 Капитал: {self.bot._last_capital:.0f}₽")
            info(f"   📈 Позиций: {len(self.bot._get_positions())}/{config.max_positions}")
            info(f"{'─' * 45}")
            
        except Exception as e:
            debug(f"Ошибка логирования конфигурации: {e}")

    def _sync_positions(self):
        """Синхронизация позиций при старте"""
        try:
            from trading_bot.risk.position_manager import position_manager
            position_manager.sync_with_broker()
            
            positions = self.bot._get_positions()
            info(f"📊 Позиции синхронизированы с брокером: {len(positions)} позиций")
            
        except Exception as e:
            warning(f"Ошибка синхронизации позиций: {e}")

    # ✅ ИСПРАВЛЕНО: используем get_operations_by_cursor
    def _get_consecutive_losses(self) -> int:
        """Получение количества убыточных сделок подряд через get_operations_by_cursor"""
        try:
            from trading_bot.api.tbank_client import tbank
            from datetime import datetime, timedelta
            
            # Получаем операции за последние 7 дней
            operations = tbank.get_operations_by_cursor(
                from_date=datetime.now() - timedelta(days=7),
                limit=50
            )
            
            if not operations or not operations.get('items'):
                return 0
            
            losses = 0
            for op in operations['items']:
                op_type = op.get('type', '')
                price = op.get('price', 0)
                quantity = op.get('quantity', 0)
                
                # Ищем операции с отрицательным P&L (комиссия больше прибыли)
                if 'SELL' in op_type and price > 0:
                    # Проверяем, была ли сделка убыточной
                    if price < 0:
                        losses += 1
                    else:
                        break  # Прерываем при первой прибыльной
                elif 'BUY' in op_type and price > 0:
                    # Для покупок проверяем позже
                    pass
            
            if losses >= 3:
                warning(f"⚠️ Серия убытков: {losses} подряд")
            
            return losses
            
        except Exception as e:
            debug(f"Ошибка при подсчёте убытков: {e}")
            return 0

    def cleanup_memory(self):
        """Очистка памяти с детальным логированием"""
        try:
            import gc
            
            import sys
            before = sys.getsizeof(gc.get_objects())
            
            if hasattr(self.bot, 'tbank'):
                if hasattr(self.bot.tbank, '_candles_cache'):
                    self.bot.tbank._candles_cache.clear()
                if hasattr(self.bot.tbank, '_ticker_cache'):
                    self.bot.tbank._ticker_cache.clear()
                if hasattr(self.bot.tbank, '_margin_cache'):
                    self.bot.tbank._margin_cache = None
                if hasattr(self.bot.tbank, '_shares_cache'):
                    self.bot.tbank._shares_cache = None
            
            try:
                from trading_bot.core.candle_builder import candle_builder
                candle_builder.clear_cache()
            except:
                pass
            
            gc.collect()
            
            after = sys.getsizeof(gc.get_objects())
            
            info(f"🧹 Память очищена: {before:,} → {after:,} байт (сэкономлено {before-after:,})")
            
        except Exception as e:
            debug(f"Ошибка очистки памяти: {e}")

    def _is_exchange_time(self) -> bool:
        return is_exchange_time()

    def _is_holiday(self) -> bool:
        return is_holiday()

    def _log_status(self, total_capital: float, positions_count: int, margin_rate: float):
        """Логирование статуса"""
        info(f"\n{'=' * 60}")
        info(f"📊 ТОРГОВЫЙ ЦИКЛ #{self._cycle_count}")
        info(f"   💰 Капитал: {total_capital:.2f}₽")
        info(f"   📈 Позиций: {positions_count}/{config.max_positions}")
        info(f"   📊 Маржа: {margin_rate:.1f}%")
        info(f"   🎯 TP: +{config.take_profit_pct}% | SL: -{config.stop_loss_pct}%")
        info(f"   🔻 SHORT: {'✅' if config.use_short else '❌'}")
        info(f"{'=' * 60}")

        if hasattr(self.bot, 'metrics') and self.bot.metrics:
            self.bot.metrics.update_portfolio(total_capital, total_capital, positions_count)
            self.bot.metrics.update_margin_rate(margin_rate)
            self.bot.metrics.update_cycle_count(self._cycle_count)

    def _update_flask_status(self, total_capital: float):
        """Обновление статуса в Flask"""
        try:
            from app import update_bot_status
            positions = self.bot._get_positions()
            update_bot_status(
                running=True,
                cycle_count=self._cycle_count,
                positions=len(positions),
                capital=total_capital
            )
        except Exception:
            pass