# trading_bot/trading/trailing_stop.py
"""Трейлинг-стоп (из официального примера trailing_stop.py)"""

from typing import List, Dict, Optional
from datetime import datetime

# ✅ ДОБАВЛЯЕМ ИМПОРТ ЛОГГЕРА
from ..logger import info, warning, error, debug, success


class TrailingStopManager:
    """Управление трейлинг-стопами"""
    
    def __init__(self, bot):
        self.bot = bot
        self._stops = {}
        self._last_prices = {}
    
    def add_trailing_stop(self, figi: str, activation_price: float, trailing_pct: float):
        """Добавляет трейлинг-стоп"""
        self._stops[figi] = {
            'activation_price': activation_price,
            'trailing_pct': trailing_pct,
            'highest_price': activation_price,
            'active': False,
            'created_at': datetime.now()
        }
        info(f"🔻 Трейлинг-стоп для {figi}: активация {activation_price:.2f}₽, шаг {trailing_pct}%")
    
    def check_all(self):
        """Проверяет все трейлинг-стопы"""
        for figi, stop in list(self._stops.items()):
            self._check_single(figi, stop)
    
    def _check_single(self, figi: str, stop: Dict):
        """Проверяет один трейлинг-стоп"""
        current_price = self.bot._get_current_price(figi)
        if not current_price:
            return
        
        # Обновляем максимальную цену
        if current_price > stop['highest_price']:
            stop['highest_price'] = current_price
        
        # Проверяем активацию
        if current_price > stop['activation_price']:
            stop['active'] = True
        
        # Если активен, проверяем стоп
        if stop['active']:
            stop_price = stop['highest_price'] * (1 - stop['trailing_pct'] / 100)
            
            if current_price <= stop_price:
                info(f"🔴 Трейлинг-стоп сработал для {figi} при цене {current_price:.2f}₽")
                # Закрываем позицию
                from trading_bot.risk.position_manager import position_manager
                position_manager.close_position(figi)
                # Удаляем стоп
                del self._stops[figi]

    def set_chebotarev_trailing_stop(self, position: 'Position', 
                                       current_price: float,
                                       highest_price: float,
                                       atr: float) -> dict:
        """
        Установка скользящего стопа по книге Чеботарева
        
        Правила:
        1. Перенос стопа в безубыток при прибыли > 0.5 * ATR
        2. Активация трейлинга при прибыли > 1.0 * ATR
        3. Жесткий стоп при пробое 2.0 * ATR
        
        Args:
            position: объект позиции
            current_price: текущая цена
            highest_price: максимальная цена за позицию
            atr: средний истинный диапазон
        
        Returns:
            dict: { 'stop_price': float, 'action': str, 'reason': str }
        """
        entry_price = position.avg_price
        profit_pct = (current_price - entry_price) / entry_price * 100
        side = position.side.value if hasattr(position.side, 'value') else position.side
        
        # Для SHORT - зеркально
        if side in ('SHORT', 'short', 'SELL'):
            profit_pct = -profit_pct
        
        atr_pct = atr / entry_price * 100
        
        result = {
            'stop_price': None,
            'action': 'hold',
            'reason': '',
            'profit_pct': profit_pct,
            'atr_pct': atr_pct,
        }
        
        # 1. БЕЗУБЫТОК ПРИ ПРИБЫЛИ > 0.5 * ATR
        if profit_pct > 0.5 * atr_pct:
            if side in ('LONG', 'long', 'BUY'):
                stop = entry_price * (1 + (0.3 * atr_pct / 100))
            else:
                stop = entry_price * (1 - (0.3 * atr_pct / 100))
            
            result['stop_price'] = stop
            result['action'] = 'breakeven'
            result['reason'] = f'Безубыток при {profit_pct:.2f}% > 0.5*ATR ({0.5*atr_pct:.2f}%)'
            return result
        
        # 2. ТРЕЙЛИНГ ПРИ ПРИБЫЛИ > 1.0 * ATR
        if profit_pct > 1.0 * atr_pct:
            if side in ('LONG', 'long', 'BUY'):
                trail_distance = 0.5 * atr_pct
                stop = highest_price * (1 - trail_distance / 100)
            else:
                trail_distance = 0.5 * atr_pct
                stop = highest_price * (1 + trail_distance / 100)
            
            result['stop_price'] = stop
            result['action'] = 'trailing'
            result['reason'] = f'Трейлинг {trail_distance:.2f}% от максимума при {profit_pct:.2f}% > 1.0*ATR ({1.0*atr_pct:.2f}%)'
            return result
        
        # 3. ЖЕСТКИЙ СТОП ПРИ ПРИБЫЛИ > 2.0 * ATR
        if profit_pct > 2.0 * atr_pct:
            if side in ('LONG', 'long', 'BUY'):
                stop = entry_price * (1 + (1.0 * atr_pct / 100))
            else:
                stop = entry_price * (1 - (1.0 * atr_pct / 100))
            
            result['stop_price'] = stop
            result['action'] = 'hard'
            result['reason'] = f'Жесткий стоп на 1.0*ATR ({atr_pct:.2f}%) при {profit_pct:.2f}% > 2.0*ATR'
            return result
        
        # 4. НЕТ ДВИЖЕНИЯ — держим
        result['reason'] = f'Прибыль {profit_pct:.2f}% < 0.5*ATR ({0.5*atr_pct:.2f}%) — держим'
        return result
    
    def check_chebotarev_stops(self, positions: List['Position'], prices: Dict[str, float], atrs: Dict[str, float]) -> Dict:
        """
        Проверка всех позиций на срабатывание скользящего стопа по Чеботареву
        
        Args:
            positions: Список позиций
            prices: {figi: current_price}
            atrs: {figi: atr}
        
        Returns:
            Dict: {figi: {'stop_price': float, 'action': str, 'reason': str}}
        """
        results = {}
        
        for position in positions:
            figi = position.figi
            if figi not in prices or figi not in atrs:
                continue
            
            # Получаем highest_price из стопа или используем текущую
            highest = self._stops.get(figi, {}).get('highest_price', prices[figi])
            
            result = self.set_chebotarev_trailing_stop(
                position=position,
                current_price=prices[figi],
                highest_price=highest,
                atr=atrs[figi]
            )
            
            results[figi] = result
            
            # Обновляем highest_price
            if prices[figi] > highest:
                self._stops[figi] = self._stops.get(figi, {})
                self._stops[figi]['highest_price'] = prices[figi]
        
        return results