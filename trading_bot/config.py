"""Модуль конфигурации - ПРОДАКШЕН ВЕРСИЯ 24/7 (полностью автоматический)"""

import os
from dataclasses import dataclass, field
from typing import Optional, Tuple, Set, List
from dotenv import load_dotenv

load_dotenv()


@dataclass
class TradingConfig:
    """Конфигурация - продакшен версия (ВСЕ ПАРАМЕТРЫ АВТОМАТИЧЕСКИ)"""

    # ========== API КЛЮЧИ ==========
    tbank_token: str = field(default_factory=lambda: os.getenv("TBANK_TOKEN", ""))
    tbank_account_id: Optional[str] = field(default_factory=lambda: os.getenv("TBANK_ACCOUNT_ID"))
    telegram_token: Optional[str] = field(default_factory=lambda: os.getenv("TELEGRAM_TOKEN"))
    telegram_chat_id: Optional[str] = field(default_factory=lambda: os.getenv("TELEGRAM_CHAT_ID"))

    # ========== РЕЖИМ СИМУЛЯЦИИ ==========
    simulation_mode: bool = field(default_factory=lambda: os.getenv("SIMULATION_MODE", "false").lower() == "true")

    # ========== ТОРГОВЫЕ ПАРАМЕТРЫ ==========
    trading_style: str = "AUTO"
    use_short: bool = False
    is_pre_market: bool = False
    is_weekend_session: bool = False 
    use_limit_orders: bool = False
    use_dynamic_sltp: bool = True

    take_profit_pct: float = 1.5
    stop_loss_pct: float = 1.0
    trailing_stop_pct: float = 0.5
    max_positions: int = 5
    min_trade_amount: int = 500
    min_share_price: float = 5
    max_share_price: float = 2000

    # ========== МУЛЬТИ-ТАЙМФРЕЙМОВЫЙ АНАЛИЗ ==========
    multi_timeframe_enabled: bool = True
    multi_timeframe_list: List[int] = field(default_factory=lambda: [1, 5, 15, 30])
    multi_timeframe_min_agreement: float = 0.6
    delta_check_enabled: bool = True

    # ========== АДАПТИВНЫЕ ПАРАМЕТРЫ ==========
    adaptive_position_size_pct: float = 0.08
    adaptive_timeout_minutes: int = 30
    adaptive_cycle_seconds: int = 30

    # ========== АДАПТИВНЫЕ ПАРАМЕТРЫ ДЛЯ РАЗНЫХ РЕЖИМОВ ==========
    exchange_min_avg_volume: int = 3000  # ✅ ИСПРАВЛЕНО: 3000 вместо 10000
    exchange_min_volume_ratio: float = 0.2
    exchange_min_trade_amount: int = 300

    otc_min_avg_volume: int = 3000
    otc_min_volume_ratio: float = 0.1
    otc_min_trade_amount: int = 150

    is_otc_mode: bool = False

    # ========== ПОРОГИ ==========
    long_score_threshold: float = 2
    short_score_threshold: float = -2

    # ========== ТЕХНИЧЕСКИЕ ПАРАМЕТРЫ ==========
    micro_capital_threshold: int = 50000
    micro_capital_threshold_min: int = 500
    micro_capital_warning: int = 2000
    min_capital_for_trading: int = 500
    min_capital_for_short: int = 5000

    # ========== SHORT ПАРАМЕТРЫ ==========
    short_vwap_threshold_base: float = 1.02
    short_volume_spike_base: float = 2.0
    short_vwap_threshold: float = 1.02
    short_volume_spike: float = 2.0

    # ================================================================
    # ✅ МАРЖИНАЛЬНАЯ ТОРГОВЛЯ (УЛУЧШЕННАЯ) — ВСЁ В ОДНОМ МЕСТЕ
    # ================================================================

    # ---------- БАЗОВЫЕ НАСТРОЙКИ ----------
    use_margin_for_long: bool = True           # ✅ Использовать маржу для LONG
    margin_usage_ratio: float = 0.5            # ✅ 50% от доступной маржи (было 0.3)
    max_margin_usage_pct: float = 0.7          # Максимум 70% маржи (экстренный лимит)
    min_reserve_after_trade: float = 300       # Минимальный резерв после сделки

    # ---------- АДАПТИВНЫЕ КОЭФФИЦИЕНТЫ ОТ СИЛЫ СИГНАЛА ----------
    margin_by_score: dict = field(default_factory=lambda: {
        'strong': {'min_score': 7, 'multiplier': 0.6},   # Сигнал 7+ → 60% маржи
        'good': {'min_score': 4, 'multiplier': 0.4},     # Сигнал 4-6 → 40% маржи
        'weak': {'min_score': 2, 'multiplier': 0.2},     # Сигнал 2-3 → 20% маржи
        'none': {'min_score': 0, 'multiplier': 0.1},     # Сигнал < 2 → 10% маржи
    })

    # ---------- ЗАЩИТА ОТ МАРЖИН-КОЛЛА ----------
    margin_call_warning: float = 70.0           # Предупреждение при 70%
    margin_call_critical: float = 85.0          # Критично при 85% (аварийное закрытие)
    margin_reduce_threshold: float = 60.0       # Начинаем уменьшать позиции при 60%

    # ---------- КОРРЕКТИРОВКА РАЗМЕРА ОТ ТЕКУЩЕЙ МАРЖИ ----------
    position_size_by_margin: dict = field(default_factory=lambda: {
        'safe': {'max_margin': 30, 'multiplier': 1.2},     # < 30% → можно больше
        'normal': {'max_margin': 50, 'multiplier': 1.0},   # 30-50% → стандарт
        'high': {'max_margin': 70, 'multiplier': 0.7},     # 50-70% → уменьшаем
        'critical': {'max_margin': 85, 'multiplier': 0.3}, # 70-85% → сильно уменьшаем
    })

    # ---------- ДОПОЛНИТЕЛЬНЫЕ ОГРАНИЧЕНИЯ ----------
    max_position_pct_of_own: float = 1.5
    max_position_pct_of_effective: float = 0.5
    close_reserve_ratio: float = 0.3
    max_margin_usage: float = 0.5               # ✅ Дублирует margin_usage_ratio

    # ================================================================
    # ✅ ЗАЩИТА ПО КНИГЕ ЧЕБОТАРЕВА (ВТОРОЙ ЭШЕЛОН)
    # ================================================================

    # Правило 11: контроль общей просадки депозита
    max_drawdown_pct: float = 15.0
    drawdown_warning_pct: float = 10.0
    drawdown_recovery_threshold: float = 5.0

    # ========== КОНТРОЛЬ ПРОСАДКИ ПО ТАЙМ-ФРЕЙМАМ ==========
    timeframe_drawdown_limits: dict = field(default_factory=lambda: {
        1: 12.0,
        5: 15.0,
        15: 20.0,
        30: 25.0,
    })
    timeframe_recovery_threshold: float = 5.0

    # ========== ТРИ ПРАВИЛА УСПЕШНОГО ТРЕЙДЕРА (раздел 8.5) ==========
    min_reserve_pct_of_capital: float = 10.0

    # ========== МАКСИМАЛЬНОЕ КОЛИЧЕСТВО ПОЗИЦИЙ ПО ТФ ==========
    max_positions_per_timeframe: dict = field(default_factory=lambda: {
        1: 2,
        5: 3,
        15: 2,
        30: 1,
    })

    # ========== СИСТЕМА БЕЗ ОПТИМИЗАЦИИ (робастность) ==========
    volatility_adjustment: dict = field(default_factory=lambda: {
        'low': {'threshold': 0.005, 'sl_multiplier': 0.7, 'tp_multiplier': 0.8, 'size_multiplier': 1.2},
        'normal': {'threshold': 0.015, 'sl_multiplier': 1.0, 'tp_multiplier': 1.0, 'size_multiplier': 1.0},
        'high': {'threshold': 0.025, 'sl_multiplier': 1.3, 'tp_multiplier': 1.2, 'size_multiplier': 0.7},
    })

    # ========== ДЕЛЬТА (раздел 10.19) ==========
    delta_min_threshold: float = 0.01
    delta_confidence_bonus: float = 1.5
    delta_required_for_low_score: bool = True

    # ========== СКОЛЬЗЯЩИЙ СТОП ПО ПРЕДЫДУЩЕМУ БАРУ ==========
    use_chebotarev_trailing: bool = True
    chebotarev_trailing_buffer: float = 0.001

    # ========== ЕДИНСТВЕННЫЙ ПАРАМЕТР РИСКА ==========
    risk_per_trade_pct: float = 1.0

    # ========== ДИНАМИЧЕСКАЯ НАРЕЗКА ВРЕМЕНИ ==========
    timeframe_step: int = 15
    timeframe_max_count: int = 33

    # ========== ЛОГИРОВАНИЕ ==========
    log_level: str = field(default_factory=lambda: os.getenv("LOG_LEVEL", "INFO"))
    debug_mode: bool = field(default_factory=lambda: os.getenv("DEBUG", "false").lower() == "true")
    force_trading_enabled: bool = field(default_factory=lambda: os.getenv("FORCE_TRADING_ENABLED", "false").lower() == "true")

    # ========== ЗАЩИТА ==========
    max_fee_pct_of_capital: float = 2.0
    emergency_close_on_high_fee: bool = True

    # ========== OTC ==========
    otc_enabled: bool = field(default_factory=lambda: os.getenv("ENABLE_OTC_TRADING", "false").lower() == "true")
    otc_only: bool = field(default_factory=lambda: os.getenv("OTC_ONLY", "false").lower() == "true")
    otc_max_price_deviation: float = float(os.getenv("OTC_MAX_PRICE_DEVIATION", "0.03"))

    # ========== ВНУТРЕННИЕ ==========
    total_capital: float = 0
    market_volatility: float = 0.01
    market_trend: float = 0

    # ========== СТИЛИ ТОРГОВЛИ ==========
    trading_styles: dict = field(default_factory=lambda: {
        "micro": {"long_threshold": 3, "position_size": 0.05, "max_positions": 2, "stop_loss": 0.7,
                  "take_profit": 1.2, "timeout": 15, "cycle": 8},
        "small": {"long_threshold": 4, "position_size": 0.07, "max_positions": 3, "stop_loss": 0.9,
                  "take_profit": 1.4, "timeout": 20, "cycle": 6},
        "medium": {"long_threshold": 5, "position_size": 0.09, "max_positions": 4, "stop_loss": 1.0,
                   "take_profit": 1.5, "timeout": 30, "cycle": 5},
        "large": {"long_threshold": 6, "position_size": 0.12, "max_positions": 5, "stop_loss": 1.2,
                  "take_profit": 1.8, "timeout": 45, "cycle": 4},
    })

    # ========== РЕЖИМЫ КАПИТАЛА ==========
    CAPITAL_MODES: dict = field(default_factory=lambda: {
        'critical': {
            'min': 0, 'max': 500,
            'can_trade': False,
            'position_pct': 0.0,
            'take_profit_pct': 0.0,
            'stop_loss_pct': 0.0,
            'max_positions': 0,
            'use_short': False,
            'min_confidence': 10,
            'min_trade_amount': 100,
            'cycle_seconds': 300,
            'short_allowed': False,
            'max_drawdown': 5.0,
            'timeout_minutes': 5,
            'message': '❌ КРИТИЧЕСКИ МАЛО СРЕДСТВ!'
        },

        'micro_grow': {
            'min': 500, 'max': 3000,
            'can_trade': True,
            'position_pct': 0.10,
            'take_profit_pct': 3.0,
            'stop_loss_pct': 1.2,
            'max_positions': 1,
            'use_short': False,
            'min_confidence': 4,
            'min_trade_amount': 150,
            'cycle_seconds': 60,
            'short_allowed': False,
            'max_drawdown': 10.0,
            'timeout_minutes': 15,
            'message': '🟡 РЕЖИМ НАКОПЛЕНИЯ'
        },

        'small_grow': {
            'min': 3000, 'max': 7000,
            'can_trade': True,
            'position_pct': 0.08,
            'take_profit_pct': 2.5,
            'stop_loss_pct': 1.0,
            'max_positions': 2,
            'use_short': False,
            'min_confidence': 3,
            'min_trade_amount': 200,
            'cycle_seconds': 45,
            'short_allowed': False,
            'max_drawdown': 12.0,
            'timeout_minutes': 20,
            'message': '🟢 МАЛЫЙ КАПИТАЛ'
        },

        'normal': {
            'min': 7000, 'max': 15000,
            'can_trade': True,
            'position_pct': 0.07,
            'take_profit_pct': 2.0,
            'stop_loss_pct': 0.8,
            'max_positions': 2,
            'use_short': True,
            'min_confidence': 2,
            'min_trade_amount': 300,
            'cycle_seconds': 30,
            'short_allowed': True,
            'max_drawdown': 15.0,
            'timeout_minutes': 30,
            'message': '🟢 НОРМАЛЬНЫЙ РЕЖИМ'
        },

        'full': {
            'min': 15000, 'max': float('inf'),
            'can_trade': True,
            'position_pct': 0.06,
            'take_profit_pct': 1.5,
            'stop_loss_pct': 0.8,
            'max_positions': 3,
            'use_short': True,
            'min_confidence': 2,
            'min_trade_amount': 500,
            'cycle_seconds': 15,
            'short_allowed': True,
            'max_drawdown': 20.0,
            'timeout_minutes': 45,
            'message': '🔵 ПОЛНЫЙ РЕЖИМ'
        }
    })

    # ================================================================
    # ✅ КЭШ (НОВЫЕ ПАРАМЕТРЫ)
    # ================================================================

    scanner_cache_ttl: int = 60
    confirmation_cache_ttl: int = 300
    tradable_cache_ttl: int = 300
    price_cache_ttl: int = 5
    price_cache_long_ttl: int = 30
    positions_cache_ttl: int = 5
    candles_cache_ttl: int = 30
    margin_cache_ttl: int = 10
    instruments_cache_ttl: int = 300
    cache_max_size: int = 500

    cache_ttl_by_mode: dict = field(default_factory=lambda: {
        'micro_grow': {'scanner': 15, 'confirmation': 120, 'tradable': 120},
        'small_grow': {'scanner': 20, 'confirmation': 180, 'tradable': 180},
        'normal': {'scanner': 30, 'confirmation': 300, 'tradable': 300},
        'full': {'scanner': 30, 'confirmation': 300, 'tradable': 300},
    })

    cache_auto_clear_on_error: bool = True
    cache_auto_clear_interval: int = 3600

    # ================================================================
    # ✅ МЕТОДЫ
    # ================================================================

    def __post_init__(self):
        """Валидация"""
        self.min_trade_amount = int(max(100, min(5000, self.min_trade_amount)))
        self.adaptive_position_size_pct = max(0.02, min(0.20, self.adaptive_position_size_pct))
        # Убираем дублирование
        self.max_margin_usage = self.margin_usage_ratio

    # ---------- ПОЛУЧЕНИЕ РЕЖИМА КАПИТАЛА ----------
    def get_capital_mode(self, capital: float) -> dict:
        for mode_name, mode_config in self.CAPITAL_MODES.items():
            if mode_config['min'] <= capital < mode_config['max']:
                return mode_config
        return self.CAPITAL_MODES['full']

    def get_trading_style_name(self, capital: float) -> str:
        if capital < 3000:
            return "micro"
        elif capital < 10000:
            return "small"
        elif capital < 50000:
            return "medium"
        else:
            return "large"

    # ---------- АДАПТИВНЫЕ ПАРАМЕТРЫ ----------
    def get_adaptive_position_size(self, capital: float) -> float:
        return self.get_capital_mode(capital)['position_pct']

    def get_adaptive_max_positions(self, capital: float) -> int:
        return self.get_capital_mode(capital)['max_positions']

    def get_adaptive_stop_loss(self, capital: float) -> float:
        base = self.get_capital_mode(capital)['stop_loss_pct']
        if self.market_volatility > 0.02:
            return base * 1.3
        elif self.market_volatility < 0.005:
            return base * 0.7
        return base

    def get_adaptive_take_profit(self, capital: float) -> float:
        base = self.get_capital_mode(capital)['take_profit_pct']
        if self.market_volatility > 0.02:
            return base * 1.2
        elif self.market_volatility < 0.005:
            return base * 0.8
        return base

    def get_adaptive_trailing(self, capital: float) -> float:
        return self.get_capital_mode(capital).get('trailing_pct', 0.4)

    def get_adaptive_timeout(self, capital: float) -> int:
        return self.get_capital_mode(capital).get('timeout_minutes', 30)

    def get_adaptive_cycle(self, capital: float) -> int:
        return self.get_capital_mode(capital).get('cycle_seconds', 30)

    def get_adaptive_long_threshold(self, capital: float) -> float:
        mode = self.get_capital_mode(capital)
        if not mode['can_trade']:
            return 10
        base = mode['min_confidence']
        if self.market_volatility > 0.02:
            return min(10, base + 1)
        return base

    def get_adaptive_short_threshold(self, capital: float) -> float:
        mode = self.get_capital_mode(capital)
        if not mode['can_trade'] or not mode.get('short_allowed', False):
            return -20
        if capital < self.min_capital_for_short:
            return -20
        base = -mode['min_confidence']
        if self.market_volatility > 0.02:
            return base - 1
        return base

    def get_adaptive_min_trade_amount(self, capital: float) -> int:
        mode = self.get_capital_mode(capital)
        base = int(mode.get('min_trade_amount', self.min_trade_amount))
        if self.market_volatility > 0.02:
            return int(base * 0.8)
        return base

    def get_adaptive_vwap_threshold(self, capital: float) -> float:
        mode = self.get_capital_mode(capital)
        if not mode.get('short_allowed', False) or capital < self.min_capital_for_short:
            return 999
        if capital < 10000:
            return 1.01
        elif capital < 30000:
            return 1.02
        else:
            return 1.03

    def get_adaptive_volume_spike(self, capital: float) -> float:
        mode = self.get_capital_mode(capital)
        if not mode.get('short_allowed', False) or capital < self.min_capital_for_short:
            return 999
        if capital < 10000:
            return 1.8
        elif capital < 30000:
            return 2.0
        else:
            return 2.2

    # ---------- ПРОВЕРКИ ----------
    def is_trading_allowed_by_capital(self, capital: float) -> Tuple[bool, str]:
        mode = self.get_capital_mode(capital)
        if not mode['can_trade']:
            return False, mode['message']
        if capital < self.micro_capital_warning:
            return True, f"⚠️ микро-капитал {capital:.0f}₽"
        return True, "OK"

    def can_use_margin(self, total_capital: float) -> bool:
        return total_capital >= 5000

    def update_short_settings(self, total_capital: float) -> Tuple[bool, str]:
        mode = self.get_capital_mode(total_capital)
        short_allowed_by_mode = mode.get('short_allowed', False)
        short_allowed_by_capital = total_capital >= self.min_capital_for_short
        new_short_state = short_allowed_by_mode and short_allowed_by_capital

        # ✅ ВСЕГДА обновляем параметры, если SHORT разрешен
        if new_short_state:
            self.short_vwap_threshold = self.get_adaptive_vwap_threshold(total_capital)
            self.short_volume_spike = self.get_adaptive_volume_spike(total_capital)
            self.short_score_threshold = self.get_adaptive_short_threshold(total_capital)

            # ✅ Включаем SHORT, если он еще не включен
            if not self.use_short:
                self.use_short = True
                return True, f"SHORT ВКЛЮЧЁН (капитал: {total_capital:.0f}₽)"
            else:
                # ✅ SHORT уже включен - просто возвращаем статус
                return True, "SHORT УЖЕ ВКЛЮЧЁН"
        else:
            # ✅ Выключаем SHORT, если он включен
            if self.use_short:
                self.use_short = False
                self.short_score_threshold = -20
                self.short_vwap_threshold = 999
                self.short_volume_spike = 999
                return False, f"SHORT ОТКЛЮЧЁН (капитал: {total_capital:.0f}₽)"
            else:
                return False, "SHORT УЖЕ ОТКЛЮЧЁН"

    def emergency_disable_short(self, margin_rate: float, consecutive_losses: int = 0) -> Tuple[bool, str]:
        if not self.use_short:
            return False, ""
        if margin_rate > 85:
            return True, f"КРИТИЧЕСКАЯ МАРЖА {margin_rate:.1f}% > 85%"
        if margin_rate > 70:
            return True, f"высокая маржа {margin_rate:.1f}% > 70%"
        if consecutive_losses >= 5:
            return True, f"серия убытков {consecutive_losses} подряд"
        return False, ""

    def update_market_conditions(self, volatility: float, trend: float):
        self.market_volatility = volatility
        self.market_trend = trend

    # ---------- ЗАЩИТА ПО КНИГЕ ЧЕБОТАРЕВА ----------
    def get_max_drawdown_for_mode(self, capital: float) -> float:
        mode = self.get_capital_mode(capital)
        return mode.get('max_drawdown', self.max_drawdown_pct)

    def get_timeout_for_mode(self, capital: float) -> int:
        mode = self.get_capital_mode(capital)
        return mode.get('timeout_minutes', self.adaptive_timeout_minutes)

    def get_timeframe_drawdown_limit(self, timeframe: int) -> float:
        return self.timeframe_drawdown_limits.get(timeframe, 15.0)

    def get_max_positions_for_timeframe(self, timeframe: int) -> int:
        return self.max_positions_per_timeframe.get(timeframe, 2)

    def get_volatility_adjustment(self, volatility: float) -> dict:
        if volatility < self.volatility_adjustment['low']['threshold']:
            return self.volatility_adjustment['low']
        elif volatility < self.volatility_adjustment['normal']['threshold']:
            return self.volatility_adjustment['normal']
        else:
            return self.volatility_adjustment['high']

    def get_adaptive_params_by_volatility(self, capital: float, volatility: float) -> dict:
        mode = self.get_capital_mode(capital)
        adj = self.get_volatility_adjustment(volatility)
        return {
            'position_size': mode['position_pct'] * adj['size_multiplier'],
            'stop_loss': mode['stop_loss_pct'] * adj['sl_multiplier'],
            'take_profit': mode['take_profit_pct'] * adj['tp_multiplier'],
            'max_positions': mode['max_positions'],
            'max_drawdown': mode.get('max_drawdown', self.max_drawdown_pct),
            'volatility': volatility,
            'volatility_level': 'high' if volatility > 0.025 else ('normal' if volatility > 0.015 else 'low')
        }

    def check_reserve_after_trade(self, available_funds: float, trade_cost: float) -> Tuple[bool, float]:
        remaining = available_funds - trade_cost
        if remaining < self.min_reserve_after_trade:
            return False, remaining
        if available_funds > 0:
            reserve_pct = remaining / available_funds * 100
            if reserve_pct < self.min_reserve_pct_of_capital:
                return False, remaining
        return True, remaining

    def is_timeframe_blocked(self, timeframe: int, drawdown: float) -> bool:
        limit = self.get_timeframe_drawdown_limit(timeframe)
        return drawdown > limit

    def should_recover_timeframe(self, timeframe: int, drawdown: float) -> bool:
        return drawdown < self.timeframe_recovery_threshold

    # ---------- SL/TP ИЗ РИСКА ----------
    def get_sltp_from_risk(self, capital: float, volatility: float = None) -> dict:
        risk = self.risk_per_trade_pct
        if volatility is not None:
            if volatility > 2.0:
                risk = risk * 0.7
            elif volatility < 0.5:
                risk = risk * 1.3
        return {
            'stop_loss_pct': round(risk, 2),
            'take_profit_pct': round(risk * 1.5, 2),
            'trailing_pct': round(risk * 0.4, 2),
            'risk_pct': round(risk, 2)
        }

    # ---------- ДИНАМИЧЕСКАЯ НАРЕЗКА ВРЕМЕНИ ----------
    def get_dynamic_timeframes(self, session_minutes: int = 495, step: int = 15) -> List[int]:
        timeframes = list(range(step, session_minutes + 1, step))
        if len(timeframes) > 33:
            timeframes = timeframes[:33]
        return timeframes

    # ---------- КЭШ ----------
    def get_cache_ttl_for_mode(self, capital: float, cache_type: str = 'scanner') -> int:
        mode = self.get_capital_mode(capital)
        mode_name = None
        for name, cfg in self.CAPITAL_MODES.items():
            if cfg == mode:
                mode_name = name
                break

        if mode_name and mode_name in self.cache_ttl_by_mode:
            return self.cache_ttl_by_mode[mode_name].get(cache_type, self.scanner_cache_ttl)
        return self.scanner_cache_ttl

    def get_cache_settings(self, capital: float) -> dict:
        mode = self.get_capital_mode(capital)
        mode_name = None
        for name, cfg in self.CAPITAL_MODES.items():
            if cfg == mode:
                mode_name = name
                break

        if mode_name and mode_name in self.cache_ttl_by_mode:
            ttl_config = self.cache_ttl_by_mode[mode_name]
            return {
                'scanner_ttl': ttl_config.get('scanner', self.scanner_cache_ttl),
                'confirmation_ttl': ttl_config.get('confirmation', self.confirmation_cache_ttl),
                'tradable_ttl': ttl_config.get('tradable', self.tradable_cache_ttl),
                'mode': mode_name,
                'capital': capital,
            }
        return {
            'scanner_ttl': self.scanner_cache_ttl,
            'confirmation_ttl': self.confirmation_cache_ttl,
            'tradable_ttl': self.tradable_cache_ttl,
            'mode': mode_name,
            'capital': capital,
        }
    
    def get_sltp_from_analysis(self, volatility: float = None, atr_pct: float = None, 
                                score: int = 0, side: str = "LONG") -> dict:
        """
        Расчёт SL/TP на основе анализа (НЕ КАПИТАЛА!)
        
        Args:
            volatility: Волатильность в процентах (std)
            atr_pct: ATR в процентах
            score: Сила сигнала
            side: "LONG" или "SHORT"
        
        Returns:
            dict: {stop_loss_pct, take_profit_pct, trailing_pct}
        """
        # ========== 1. БАЗОВЫЙ РИСК ==========
        base_risk = self.risk_per_trade_pct  # 1.0%
        
        # ========== 2. КОРРЕКТИРОВКА ПО ATR ==========
        if atr_pct is not None and atr_pct > 0:
            # ATR определяет ширину стопа
            if atr_pct > 2.0:
                atr_mult = 1.2  # высокая волатильность — шире стоп
            elif atr_pct > 1.0:
                atr_mult = 1.0
            else:
                atr_mult = 0.8  # низкая волатильность — уже стоп
        else:
            atr_mult = 1.0
        
        # ========== 3. КОРРЕКТИРОВКА ПО СИЛЕ СИГНАЛА ==========
        if abs(score) >= 7:
            signal_mult = 0.7   # сильный сигнал — уже стоп
        elif abs(score) >= 4:
            signal_mult = 0.85
        elif abs(score) >= 2:
            signal_mult = 1.0
        else:
            signal_mult = 1.2   # слабый сигнал — шире стоп
        
        # ========== 4. КОРРЕКТИРОВКА ПО ВОЛАТИЛЬНОСТИ ==========
        if volatility is not None and volatility > 0:
            if volatility > 2.0:
                vol_mult = 1.3
            elif volatility < 0.5:
                vol_mult = 0.7
            else:
                vol_mult = 1.0
        else:
            vol_mult = 1.0
        
        # ========== 5. ИТОГОВЫЙ РАСЧЁТ ==========
        stop_loss = base_risk * atr_mult * signal_mult * vol_mult
        stop_loss = max(0.3, min(3.0, stop_loss))  # Ограничения
        
        # TP = SL × (1.5 + коэффициент от силы сигнала)
        if abs(score) >= 5:
            tp_multiplier = 2.0
        elif abs(score) >= 3:
            tp_multiplier = 1.8
        elif abs(score) >= 1:
            tp_multiplier = 1.5
        else:
            tp_multiplier = 1.2
        
        take_profit = stop_loss * tp_multiplier
        take_profit = max(0.5, min(5.0, take_profit))
        
        # Трейлинг-стоп = SL × 0.3-0.5
        trailing = stop_loss * (0.3 if abs(score) >= 5 else 0.5)
        trailing = max(0.1, min(1.0, trailing))
        
        return {
            'stop_loss_pct': round(stop_loss, 2),
            'take_profit_pct': round(take_profit, 2),
            'trailing_pct': round(trailing, 2),
            'atr_pct': round(atr_pct, 2) if atr_pct else 0,
            'volatility': round(volatility, 2) if volatility else 0,
            'risk_reward_ratio': round(take_profit / stop_loss, 2) if stop_loss > 0 else 0
        }

    # ---------- ПЕЧАТЬ КОНФИГУРАЦИИ ----------
    def print_protection_config(self):
        """Вывод конфигурации защиты в консоль"""
        print("\n" + "═" * 60)
        print("🛡️ КОНФИГУРАЦИЯ ЗАЩИТНЫХ МЕХАНИЗМОВ")
        print("═" * 60)

        print("\n📊 ВТОРОЙ ЭШЕЛОН ЗАЩИТЫ:")
        print(f"   Макс. просадка: {self.max_drawdown_pct}%")
        print(f"   Предупреждение: {self.drawdown_warning_pct}%")
        print(f"   Восстановление: {self.drawdown_recovery_threshold}%")

        print("\n⏰ ТАЙМ-ФРЕЙМЫ:")
        for tf, limit in self.timeframe_drawdown_limits.items():
            print(f"   {tf}мин: макс. просадка {limit}%")

        print("\n📋 ТРИ ПРАВИЛА:")
        print(f"   Правило 2 (резерв): {self.min_reserve_after_trade}₽ / {self.min_reserve_pct_of_capital}%")
        print(f"   Правило 3 (диверсификация): {self.max_positions} позиций")

        print("\n📐 ДЕЛЬТА:")
        print(f"   Мин. порог: {self.delta_min_threshold}")
        print(f"   Бонус к скору: {self.delta_confidence_bonus}")

        print("\n📈 АДАПТАЦИЯ К ВОЛАТИЛЬНОСТИ:")
        for level, params in self.volatility_adjustment.items():
            print(f"   {level}: SL={params['sl_multiplier']}x, TP={params['tp_multiplier']}x, Size={params['size_multiplier']}x")

        print("\n💰 МАРЖА:")
        print(f"   Использовать для LONG: {self.use_margin_for_long}")
        print(f"   Коэффициент: {self.margin_usage_ratio}")
        print(f"   Предупреждение: {self.margin_call_warning}%")
        print(f"   Критично: {self.margin_call_critical}%")

        print("═" * 60 + "\n")


# ================================================================
# ГЛОБАЛЬНЫЙ ЭКЗЕМПЛЯР
# ================================================================
config = TradingConfig()