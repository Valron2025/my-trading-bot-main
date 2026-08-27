"""Проверка дневного лимита убытка"""

from ..utils.time_utils import get_moscow_time
from ..logger import info, success, warning, error, debug, get_logger


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


def _get_telegram():
    from trading_bot.telegram.telegram_notifier import get_telegram_notifier
    return get_telegram_notifier()


class DailyLossLimitChecker:
    """Проверка и ограничение дневного убытка"""

    def __init__(self, bot):
        self.bot = bot
        self._last_check_time = None
        self._last_result = True
        self._limit_exceeded = False  # ✅ Новый флаг

    def check(self) -> bool:
        """
        Проверка дневного лимита убытка.
        
        Returns:
            True:  Лимит НЕ превышен → можно торговать
            False: Лимит превышен → НЕЛЬЗЯ торговать
        """
        try:
            today = get_moscow_time().date()
            
            # ========== 1. ПОЛУЧАЕМ СПИСОК ТРЕЙДОВ ЗА СЕГОДНЯ ==========
            daily_trades = []
            
            if hasattr(self.bot, 'get_trades'):
                all_trades = self.bot.get_trades()
                if all_trades:
                    daily_trades = [t for t in all_trades if t.get('date') == today]
            elif hasattr(self.bot, '_trades'):
                all_trades = self.bot._trades
                if all_trades:
                    daily_trades = [t for t in all_trades if t.get('date') == today]
            
            debug(f"📊 DailyLossChecker: trades today = {len(daily_trades)}")

            # ✅ КРИТИЧЕСКО: если нет трейдов за сегодня — НЕ ЗАКРЫВАЕМ позиции
            if not daily_trades:
                debug("   ➜ Нет сделок сегодня, торговля разрешена")
                self._last_result = True
                self._limit_exceeded = False
                return True

            # ========== 2. РАСЧЁТ ДНЕВНОГО P&L ==========
            daily_pnl = sum(t.get('pnl', 0) for t in daily_trades)
            
            _, total_capital, _ = _get_tbank().get_available_funds()
            
            debug(f"   ➜ Дневной P&L: {daily_pnl:.2f}₽")
            debug(f"   ➜ Капитал: {total_capital:.2f}₽")

            if total_capital <= 0:
                warning("⚠️ Нулевой капитал, пропускаем проверку")
                self._last_result = True
                self._limit_exceeded = False
                return True

            # ========== 3. ПРОВЕРКА ЛИМИТА ==========
            daily_loss_limit = total_capital * 0.05
            debug(f"   ➜ Лимит: {daily_loss_limit:.2f}₽ (5% от капитала)")

            if daily_pnl < -daily_loss_limit:
                error(f"\n{'=' * 60}")
                error(f"🚨 ДНЕВНОЙ ЛИМИТ УБЫТКА ДОСТИГНУТ!")
                error(f"   Убыток за день: {daily_pnl:.2f}₽")
                error(f"   Лимит: {daily_loss_limit:.2f}₽ (5% от капитала)")
                error(f"   Останавливаем торговлю до завтра")
                error(f"{'=' * 60}")

                telegram = _get_telegram()
                if telegram:
                    telegram.send_error(
                        f"🚨 ДНЕВНОЙ ЛИМИТ УБЫТКА ДОСТИГНУТ!\n"
                        f"Убыток: {daily_pnl:.2f}₽\n"
                        f"Лимит: {daily_loss_limit:.2f}₽\n"
                        f"Торговля остановлена до завтра"
                    )

                self._last_result = False
                self._limit_exceeded = True
                return False  # ❌ Лимит превышен → НЕЛЬЗЯ торговать

            debug(f"   ✅ Лимит не превышен, торговля разрешена")
            self._last_result = True
            self._limit_exceeded = False
            return True  # ✅ Лимит НЕ превышен → можно торговать

        except Exception as e:
            error(f"❌ Ошибка в DailyLossLimitChecker: {e}")
            import traceback
            error(traceback.format_exc())
            self._last_result = True
            self._limit_exceeded = False
            return True  # В случае ошибки разрешаем торговлю

    def should_close_positions(self) -> bool:
        """
        Проверка, нужно ли закрывать позиции по дневному лимиту.
        
        Returns:
            True:  Лимит превышен И есть трейды за сегодня → НУЖНО закрыть
            False: Лимит НЕ превышен или нет трейдов → НЕ НУЖНО закрывать
        """
        # Если проверка ещё не выполнялась — выполняем
        if self._last_check_time is None:
            self.check()
            self._last_check_time = get_moscow_time()
            return self._limit_exceeded
        
        # Если прошло больше 5 минут — перепроверяем
        now = get_moscow_time()
        if (now - self._last_check_time).seconds > 300:
            self.check()
            self._last_check_time = now
        
        # Возвращаем флаг превышения лимита
        return self._limit_exceeded

    def is_trading_allowed(self) -> bool:
        """
        Проверка, разрешена ли торговля.
        
        Returns:
            True:  Торговля разрешена
            False: Торговля запрещена (лимит превышен)
        """
        # Если проверка ещё не выполнялась — выполняем
        if self._last_check_time is None:
            return self.check()
        
        # Если прошло больше 5 минут — перепроверяем
        now = get_moscow_time()
        if (now - self._last_check_time).seconds > 300:
            return self.check()
        
        return self._last_result