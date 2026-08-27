"""Управление SHORT позициями - автоматическое отключение при рисках"""
from typing import Dict, Any

from ..config import config
from ..logger import info, success, warning, error, debug, get_logger


def _get_tbank():
    from trading_bot.api.tbank_client import tbank
    return tbank


def _get_telegram():
    from trading_bot.telegram.telegram_notifier import get_telegram_notifier
    return get_telegram_notifier()


class ShortController:
    """Контроллер SHORT позиций с автоматическим отключением"""

    def __init__(self, bot):
        self.bot = bot
        self._last_warning_time = 0
        self._last_status = None
        self._disabled_reasons = []

    def check_short_availability(self, total_capital: float) -> Dict[str, Any]:
        """
        Проверка доступности SHORT торговли.
        Возвращает детальный статус, а не меняет глобальный конфиг.

        Returns:
            {
                'available': bool,
                'reasons': List[str],
                'can_open': bool,
                'status': 'enabled' | 'disabled' | 'warning'
            }
        """
        reasons = []
        can_open = True
        status = 'enabled'

        # 1. СЛИШКОМ МАЛЕНЬКИЙ КАПИТАЛ
        if total_capital < 2000:
            can_open = False
            status = 'disabled'
            reasons.append(f"капитал {total_capital:.0f}₽ < 2000₽")

        # 2. НИЗКИЙ КАПИТАЛ - ПРЕДУПРЕЖДЕНИЕ
        elif total_capital < 5000:
            status = 'warning'
            reasons.append(f"капитал {total_capital:.0f}₽ < 5000₽")

        # 3. Слишком высокая маржа
        try:
            margin_info = _get_tbank().get_margin_info()
            margin_rate = margin_info.get('margin_rate', 0)
            if margin_rate > 70:
                can_open = False
                status = 'disabled'
                reasons.append(f"маржа {margin_rate:.1f}% > 70%")
            elif margin_rate > 50:
                if status != 'disabled':
                    status = 'warning'
                    reasons.append(f"маржа {margin_rate:.1f}% > 50%")
        except Exception as e:
            debug(f"Ошибка получения маржи: {e}")

        # 4. Убыточные SHORT позиции
        try:
            positions = _get_tbank().get_positions()
            shorts = [p for p in positions if p['quantity'] < 0]
            if shorts:
                total_short_pnl = 0
                for pos in shorts:
                    current_price = _get_tbank().get_current_price(pos['figi'])
                    if current_price:
                        pnl = (pos['avg_price'] - current_price) * abs(pos['quantity'])
                        total_short_pnl += pnl
                if total_short_pnl < -200:
                    if status != 'disabled':
                        status = 'warning'
                    reasons.append(f"убыток по SHORT {total_short_pnl:.0f}₽")
                if total_short_pnl < -500:
                    can_open = False
                    status = 'disabled'
                    reasons.append(f"критический убыток по SHORT {total_short_pnl:.0f}₽")
        except Exception as e:
            debug(f"Ошибка проверки SHORT позиций: {e}")

        # ========== ЛОГИРУЕМ ИЗМЕНЕНИЯ ==========
        current_status = status
        if current_status != self._last_status:
            import time
            now = time.time()
            if now - self._last_warning_time > 60:
                self._last_warning_time = now
                self._disabled_reasons = reasons

                if status == 'disabled':
                    error(f"\n{'=' * 50}")
                    error(f"🔻 SHORT АВТОМАТИЧЕСКИ ОТКЛЮЧЁН!")
                    for reason in reasons:
                        error(f"   Причина: {reason}")
                    error(f"{'=' * 50}\n")

                    if _get_telegram():
                        _get_telegram().send_warning(
                            f"🔻 SHORT АВТОМАТИЧЕСКИ ОТКЛЮЧЁН!\n"
                            f"Причины:\n" + "\n".join(f"• {r}" for r in reasons)
                        )
                elif status == 'warning':
                    info(f"\n{'=' * 50}")
                    info(f"⚠️ SHORT ПРЕДУПРЕЖДЕНИЕ!")
                    for reason in reasons:
                        info(f"   Причина: {reason}")
                    info(f"{'=' * 50}\n")
                else:
                    info(f"\n✅ SHORT ВКЛЮЧЁН (капитал {total_capital:.0f}₽)")

                self._last_status = current_status

        return {
            'available': can_open,
            'reasons': reasons,
            'can_open': can_open,
            'status': status,
            'capital': total_capital
        }

    def can_open_short(self, total_capital: float) -> bool:
        """
        Проверка, можно ли открывать SHORT позицию.
        Использует результат check_short_availability.
        """
        status = self.check_short_availability(total_capital)
        return status['available'] and status['can_open']

    def get_status_message(self) -> str:
        """Получение человекочитаемого статуса SHORT"""
        status = self._last_status or 'unknown'
        reasons = self._disabled_reasons or []

        if status == 'disabled':
            return f"🔻 SHORT ОТКЛЮЧЁН: {', '.join(reasons)}"
        elif status == 'warning':
            return f"⚠️ SHORT ПРЕДУПРЕЖДЕНИЕ: {', '.join(reasons)}"
        elif status == 'enabled':
            return "✅ SHORT ВКЛЮЧЁН"
        else:
            return "❓ SHORT статус неизвестен"

    def auto_disable(self, total_capital: float) -> bool:
        """
        Автоматическое отключение SHORT.
        Deprecated: используйте check_short_availability вместо этого метода.
        """
        status = self.check_short_availability(total_capital)
        
        # Для обратной совместимости меняем конфиг
        # В идеале это должно делаться на уровне TradingBot
        if status['available']:
            config.use_short = True
            config.short_score_threshold = -2
        else:
            config.use_short = False
            config.short_score_threshold = 10

        return not status['available']