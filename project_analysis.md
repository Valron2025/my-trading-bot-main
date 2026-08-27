# АНАЛИЗ ПРОЕКТА ТОРГОВОГО БОТА

*Сгенерировано: 2026-08-24 11:01:18*

## 📊 Общая статистика

| Показатель | Значение |
|-----------|----------|
| Python файлов | 341 |
| Импортируемых файлов | 207 (60.7%) |
| Классов | 1124 |
| Методов | 2137 |
| Функций | 2472 |

## 📂 Структура файлов

### ❌ `analyze_project.py`

**Классы:**

- `MethodInfo` (0 методов)
- `ClassInfo` (0 методов)
- `FileInfo` (0 методов)
- `ProjectAnalyzer` (7 методов)
  - `__init__(root_dir)`
  - `scan(self)`
    *Сканирование всех файлов*
  - `_find_python_files(self)`
    *Поиск всех Python файлов*
  - `_analyze_file(file_path)`
    *Анализ одного Python файла*
  - `_parse_function(node)`
    *Парсинг функции*
  - `_parse_class(node, content)`
    *Парсинг класса*
  - `find_broken_methods(self)`
    *Поиск неработающих методов*

**Функции:**

- `generate_full_report(analyzer)`
- `generate_markdown_report(analyzer)`
- `main()`
- `__init__(root_dir)`
- `scan()`
- `_find_python_files()`
- `_analyze_file(file_path)`
- `_parse_function(node)`
- `_parse_class(node, content)`
- `find_broken_methods()`

### ❌ `app.py`

**Функции:**

- `now_msk()`
- `update_bot_status(running, cycle_count, positions, capital)`
- `set_telegram_bot(bot)`
- `_get_fundamental_bot()`
- `_get_watchlist(bot)`
- `_get_ticker_sector(ticker)`
- `health_check()`
- `bot_status()`
- `health_detailed()`
- `internal_update_status()`
- `validation_status()`
- `validation_clear()`
- `moex_status()`
- `ping()`
- `metrics()`
- `readiness_check()`
- `liveness_check()`
- `fundamental_status()`
- `fundamental_multipliers()`
- `fundamental_ticker(ticker)`
- `fundamental_history(ticker)`
- `fundamental_trends()`
- `fundamental_watchlist()`
- `fundamental_watchlist_add()`
- `fundamental_watchlist_clear()`
- `fundamental_summary()`
- `fundamental_update()`
- `not_found(error)`
- `internal_error(error)`
- `init_app()`
- `run_update()`
- `update_single()`

### ❌ `bot_diagnostic.py`

**Классы:**

- `IssueSeverity` (0 методов)
- `Issue` (0 методов)
- `MethodInfo` (0 методов)
- `ClassInfo` (0 методов)
- `FileInfo` (0 методов)
- `DiagnosticReport` (3 методов)
  - `add_issue(issue)`
  - `add_pass(self)`
  - `get_summary(self)`
- `BotDiagnostic` (14 методов)
  - `__init__(self)`
  - `_load_known_issues(self)`
    *Загрузка известных проблем*
  - `scan_project(self)`
    *Сканирование всех файлов проекта*
  - `_find_python_files(self)`
    *Поиск всех Python файлов*
  - `_analyze_file(file_path)`
    *Анализ одного Python файла*
  - `_parse_function(node)`
    *Парсинг функции*
  - `_parse_class(node, content)`
    *Парсинг класса*
  - `run_diagnostics(self)`
    *Запуск всех диагностик*
  - `find_broken_methods(self)`
    *Поиск неработающих методов*
  - `check_config(self)`
    *Проверка конфигурации*
  - `check_book_compliance(self)`
    *Проверка соответствия книге Чеботарева*
  - `analyze_logs(self)`
    *Анализ логов*
  - `generate_report(output_file)`
    *Генерация JSON отчета*
  - `generate_markdown_report(output_file)`
    *Генерация Markdown отчета*

**Функции:**

- `print_header(title, char)`
- `add_issue(issue)`
- `add_pass()`
- `get_summary()`
- `__init__()`
- `_load_known_issues()`
- `scan_project()`
- `_find_python_files()`
- `_analyze_file(file_path)`
- `_parse_function(node)`
- `_parse_class(node, content)`
- `run_diagnostics()`
- `find_broken_methods()`
- `check_config()`
- `check_book_compliance()`
- `analyze_logs()`
- `generate_report(output_file)`
- `generate_markdown_report(output_file)`

### ❌ `check_book_compliance.py`

**Классы:**

- `DummyBot` (1 методов)
  - `is_market_open(ticker)`
- `DummyBot` (0 методов)
- `DummyBot` (1 методов)
  - `is_market_open(ticker)`

**Функции:**

- `print_header(text, char)`
- `check_section(title, checks)`
- `check_config()`
- `check_technical_analyzer()`
- `check_position_manager()`
- `check_position_opener()`
- `check_stock_scanner()`
- `test_delta_calculation()`
- `test_protection_status()`
- `test_multi_timeframe()`
- `check_book_compliance()`
- `is_market_open(ticker)`
- `is_market_open(ticker)`

### ❌ `gunicorn.conf.py`

### ❌ `main.py`

**Функции:**

- `signal_handler(sig, frame)`
- `main()`

### ❌ `run.py`

**Функции:**

- `init_trading_bot()`
- `init_telegram()`
- `run_bot()`

### ❌ `test_all_methods.py`

**Классы:**

- `DummyBot` (0 методов)
- `DummyBot` (1 методов)
  - `is_market_open(ticker)`

**Функции:**

- `test_technical_analyzer()`
- `test_position_manager()`
- `test_config()`
- `test_stock_scanner()`
- `test_position_opener()`
- `test_time_utils()`
- `test_models()`
- `print_results(title, results)`
- `main()`
- `is_market_open(ticker)`

### ❌ `test_analyzer.py`

**Функции:**

- `test_get_shares()`
- `test_filter_shares(shares)`
- `test_fetch_candles(stock)`
- `test_analyze_stock(stock)`
- `test_multi_timeframe(ticker, figi)`
- `main()`

### ❌ `test_new_architecture.py`

**Функции:**

- `test_cache_manager()`
- `test_signal_analyzer()`
- `test_trading_orchestrator()`
- `test_bot_integration()`
- `test_capital_manager()`
- `test_circuit_breaker()`
- `test_order_emulator()`
- `test_price_rounder()`
- `run_all_tests()`

### ✅ `trading_bot\analysis\adaptive_tp_sl.py`

**Классы:**

- `AdaptiveTPSLCalculator` (9 методов)
  - `calculate(figi, current_price, side, days)`
    *Расчёт адаптивных TP/SL.*
  - `_get_candles(figi, days)`
  - `_extract_ohlc(candles)`
  - `_calculate_atr(highs, lows, closes, period)`
  - `_calculate_rsi(closes, period)`
  - `_detect_trend(closes)`
  - `_find_support_resistance(closes, current_price)`
  - `_calculate_levels(current_price, side, atr_pct, rsi, trend, trend_strength, support, resistance)`
  - `_default_levels(side)`

**Функции:**

- `calculate(figi, current_price, side, days)`
- `_get_candles(figi, days)`
- `_extract_ohlc(candles)`
- `_calculate_atr(highs, lows, closes, period)`
- `_calculate_rsi(closes, period)`
- `_detect_trend(closes)`
- `_find_support_resistance(closes, current_price)`
- `_calculate_levels(current_price, side, atr_pct, rsi, trend, trend_strength, support, resistance)`
- `_default_levels(side)`

### ✅ `trading_bot\analysis\advanced_strategy.py`

**Классы:**

- `MultiTimeframeSignal` (0 методов)
- `MultiTimeframeAnalyzer` (3 методов)
  - `__init__(self)`
  - `analyze_trend(prices)`
  - `get_signal(candles_by_tf)`
- `VolumeProfilePoint` (0 методов)
- `VolumeProfileAnalyzer` (3 методов)
  - `__init__(price_buckets)`
  - `calculate_profile(candles)`
  - `get_key_levels(current_price, profile_points)`
- `VolatilityHarvester` (3 методов)
  - `__init__(self)`
  - `calculate_volatility(prices)`
  - `get_entry_signal(prices, current_volatility)`
- `EnhancedLevelFinder` (5 методов)
  - `__init__(lookback_candles)`
  - `find_levels(candles)`
  - `find_round_levels(current_price)`
  - `_cluster(prices, tolerance)`
  - `get_nearest_levels(price, supports, resistances)`
- `SignalAggregator` (2 методов)
  - `__init__(self)`
  - `aggregate(mtf_signal, volume_profile_signal, volatility_signal, levels_signal, technical_signal)`
- `ElliottWaveAnalyzer` (3 методов)
  - `__init__(self)`
  - `find_waves(prices)`
  - `identify_impulse(waves)`

**Функции:**

- `__init__()`
- `analyze_trend(prices)`
- `get_signal(candles_by_tf)`
- `__init__(price_buckets)`
- `calculate_profile(candles)`
- `get_key_levels(current_price, profile_points)`
- `__init__()`
- `calculate_volatility(prices)`
- `get_entry_signal(prices, current_volatility)`
- `__init__(lookback_candles)`
- `find_levels(candles)`
- `find_round_levels(current_price)`
- `_cluster(prices, tolerance)`
- `get_nearest_levels(price, supports, resistances)`
- `__init__()`
- `aggregate(mtf_signal, volume_profile_signal, volatility_signal, levels_signal, technical_signal)`
- `__init__()`
- `find_waves(prices)`
- `identify_impulse(waves)`

### ✅ `trading_bot\analysis\candle_extractor.py`

**Классы:**

- `CandleExtractor` (3 методов)
  - `extract(candles, prices)`
    *Извлекает high, low, close, open из свечей.*
  - `extract_closes(candles)`
    *Извлекает только цены закрытия.*
  - `extract_prices(candles)`
    *Извлекает цены из свечей (универсальный метод).*

**Функции:**

- `extract(candles, prices)`
- `extract_closes(candles)`
- `extract_prices(candles)`

### ✅ `trading_bot\analysis\candle_parsers.py`

**Классы:**

- `CandleParser` (2 методов)
  - `parse(candle)`
    *Парсит одну свечу в формат (high, low, close, open).*
  - `supports(candle)`
    *Проверяет, поддерживает ли парсер данный формат свечи.*
- `ObjectCandleParser` (2 методов)
  - `supports(candle)`
  - `parse(candle)`
- `DictCandleParser` (2 методов)
  - `supports(candle)`
  - `parse(candle)`
- `ListCandleParser` (2 методов)
  - `supports(candle)`
  - `parse(candle)`
- `CandleParserFactory` (3 методов)
  - `__init__(self)`
  - `get_parser(candle)`
    *Возвращает подходящий парсер для свечи.*
  - `parse_candle(candle, prices, index)`
    *Парсит одну свечу, возвращает (high, low, close, open).*

**Функции:**

- `parse_candle_simple(candle)`
- `parse(candle)`
- `supports(candle)`
- `supports(candle)`
- `parse(candle)`
- `supports(candle)`
- `parse(candle)`
- `supports(candle)`
- `parse(candle)`
- `__init__()`
- `get_parser(candle)`
- `parse_candle(candle, prices, index)`

### ✅ `trading_bot\analysis\entry_precision.py`

**Классы:**

- `EntryDecision` (1 методов)
  - `summary(self)`
- `EntryPrecision` (9 методов)
  - `__init__(self)`
  - `set_min_score(value)`
  - `analyze(figi, side, current_price)`
    *Полный анализ точки входа.*
  - `_analyze_factors(closes, volumes, price, side)`
  - `_calculate_rsi(closes, period)`
  - `_calculate_vwap(closes, volumes)`
  - `_find_optimal_price(figi, current_price, side)`
  - `_calculate_sltp(closes, current_price, entry_price, side)`
  - `_calculate_atr(closes, period)`

**Функции:**

- `summary()`
- `__init__()`
- `set_min_score(value)`
- `analyze(figi, side, current_price)`
- `_analyze_factors(closes, volumes, price, side)`
- `_calculate_rsi(closes, period)`
- `_calculate_vwap(closes, volumes)`
- `_find_optimal_price(figi, current_price, side)`
- `_calculate_sltp(closes, current_price, entry_price, side)`
- `_calculate_atr(closes, period)`

### ✅ `trading_bot\analysis\fundamental_analyzer.py`

**Классы:**

- `ColorLogger` (9 методов)
  - `info(msg)`
  - `success(msg)`
  - `error(msg)`
  - `warning(msg)`
  - `debug(msg)`
  - `data(msg)`
  - `money(msg)`
  - `chart(msg)`
  - `separator(char, length)`
- `FundamentalMetrics` (7 методов)
  - `value_score(self)`
    *Оценка стоимости (0-100)*
  - `quality_score(self)`
    *Оценка качества (0-100)*
  - `safety_score(self)`
    *Оценка безопасности (0-100)*
  - `liquidity_score(self)`
    *Оценка ликвидности (0-100)*
  - `overall_score(self)`
    *Итоговая оценка (0-100)*
  - `recommendation(self)`
    *Торговая рекомендация*
  - `to_dict(self)`
- `FundamentalSignal` (0 методов)
- `FundamentalAnalyzer` (14 методов)
  - `__init__(enable_cache, cache_ttl_hours)`
  - `async _fetch_from_moex(ticker)`
    *Получение данных через MOEX ISS API - БЕЗ SSL ПРОВЕРКИ*
  - `async _estimate_multipliers(ticker, metrics)`
    *Эвристическая оценка мультипликаторов на основе капитализаци*
  - `async _fetch_current_price(ticker, metrics)`
    *Получение текущей цены через свечной эндпоинт*
  - `async _fetch_multipliers(ticker, metrics)`
    *Получение мультипликаторов из MOEX - РАБОЧАЯ ВЕРСИЯ*
  - `async _fetch_aggregates(ticker, metrics)`
    *Получение агрегированных показателей*
  - `async _fetch_index_stats(ticker, metrics)`
    *Получение статистики через индексный эндпоинт*
  - `async fetch_metrics(ticker)`
    *Получение метрик с кэшированием*
  - `async analyze(ticker, technical_score)`
    *Полный фундаментальный анализ*
  - `_generate_reasons(metrics, action)`
    *Генерация причин для сигнала*
  - `async enhance_technical_signal(ticker, technical_score, technical_signals)`
    *Усиление технического сигнала фундаментальными данными*
  - `clear_cache(self)`
    *Очистка кэша*
  - `get_stats(self)`
    *Статистика анализатора*
  - `_get_hit_rate(self)`
    *Процент попаданий в кэш*

**Функции:**

- `info(msg)`
- `success(msg)`
- `error(msg)`
- `warning(msg)`
- `debug(msg)`
- `data(msg)`
- `money(msg)`
- `chart(msg)`
- `separator(char, length)`
- `value_score()`
- `quality_score()`
- `safety_score()`
- `liquidity_score()`
- `overall_score()`
- `recommendation()`
- `to_dict()`
- `__init__(enable_cache, cache_ttl_hours)`
- `_generate_reasons(metrics, action)`
- `clear_cache()`
- `get_stats()`
- `_get_hit_rate()`

### ✅ `trading_bot\analysis\fundamental_db.py`

**Классы:**

- `FundamentalDatabase` (12 методов)
  - `__init__(db_path)`
  - `_init_tables(self)`
    *Инициализация таблиц*
  - `save_metrics(ticker, metrics, source)`
    *Сохранение фундаментальных метрик в историю*
  - `get_history(ticker, days)`
    *Получение истории фундаментальных показателей*
  - `get_current_multipliers(ticker)`
    *Получение текущих мультипликаторов*
  - `get_all_current_multipliers(self)`
    *Получение всех текущих мультипликаторов*
  - `get_sector_multipliers(sector)`
    *Получение мультипликаторов по сектору*
  - `update_sector_multipliers(sector, multipliers)`
    *Обновление мультипликаторов сектора на основе реальных данны*
  - `get_stale_tickers(self)`
    *Получение тикеров, у которых мультипликаторы устарели*
  - `get_trend(ticker, metric, days)`
    *Анализ тренда фундаментального показателя*
  - `get_summary(self)`
    *Получение сводной информации по БД*
  - `cleanup_old_records(days)`
    *Очистка старых записей (старше days дней)*

**Функции:**

- `__init__(db_path)`
- `_init_tables()`
- `save_metrics(ticker, metrics, source)`
- `get_history(ticker, days)`
- `get_current_multipliers(ticker)`
- `get_all_current_multipliers()`
- `get_sector_multipliers(sector)`
- `update_sector_multipliers(sector, multipliers)`
- `get_stale_tickers()`
- `get_trend(ticker, metric, days)`
- `get_summary()`
- `cleanup_old_records(days)`

### ✅ `trading_bot\analysis\fundamental_updater.py`

**Классы:**

- `FundamentalUpdater` (12 методов)
  - `__init__(db, analyzer)`
  - `_get_dynamic_watchlist(self)`
    *Динамическое получение watchlist из БД*
  - `async update_ticker(ticker)`
    *Обновление данных для одного тикера*
  - `async update_all(tickers)`
    *Обновление всех тикеров*
  - `async _update_sector_multipliers(results)`
    *Обновление секторных мультипликаторов на основе реальных дан*
  - `async run_daily_update(self)`
    *Ежедневное обновление (запускать по расписанию)*
  - `get_update_report(self)`
    *Получение отчёта об обновлениях*
  - `print_report(self)`
    *Вывод отчёта в консоль*
  - `async start_scheduler(interval_hours)`
    *Запуск планировщика обновлений (асинхронный)*
  - `async stop(self)`
    *Остановка планировщика*
  - `is_running(self)`
    *Проверка, запущен ли планировщик*
  - `get_status(self)`
    *Получение статуса планировщика*

**Функции:**

- `__init__(db, analyzer)`
- `_get_dynamic_watchlist()`
- `get_update_report()`
- `print_report()`
- `is_running()`
- `get_status()`

### ✅ `trading_bot\analysis\instrument_filter.py`

**Классы:**

- `InstrumentFilter` (17 методов)
  - `__init__(self)`
  - `update_for_otc_mode(is_otc)`
    *Обновление параметров в зависимости от режима торгов*
  - `_get_from_cache(cache, cache_time, key)`
  - `_set_cache(cache, cache_time, key, value)`
  - `_get_figi_by_ticker(ticker)`
    *Получение FIGI по тикеру с кэшированием*
  - `_get_candles_direct(ticker, days)`
    *Прямое получение свечей через T-Bank API (обход CandleBuilde*
  - `is_instrument_tradable(figi, ticker)`
    *Проверка доступности инструмента для торговли через API*
  - `is_otc_instrument(figi)`
    *Проверка OTC инструмента через API*
  - `check_liquidity(ticker, candles)`
    *Проверка ликвидности инструмента по свечам*
  - `check_spread(figi)`
    *Проверка спреда через API*
  - `check_trading_quality(ticker)`
    *Проверка качества торговли через API*
  - `filter_candidates(candidates, is_otc_mode)`
    *Фильтрация списка кандидатов через API*
  - `check_liquidity_with_thresholds(ticker, candles, min_volume, min_ratio)`
  - `get_blocked_reason(ticker)`
  - `get_stats(self)`
  - `_get_candles_for_candidate(cand)`
    *Получение свечей для кандидата*
  - `clear_cache(self)`

**Функции:**

- `_get_tbank()`
- `__init__()`
- `update_for_otc_mode(is_otc)`
- `_get_from_cache(cache, cache_time, key)`
- `_set_cache(cache, cache_time, key, value)`
- `_get_figi_by_ticker(ticker)`
- `_get_candles_direct(ticker, days)`
- `is_instrument_tradable(figi, ticker)`
- `is_otc_instrument(figi)`
- `check_liquidity(ticker, candles)`
- `check_spread(figi)`
- `check_trading_quality(ticker)`
- `filter_candidates(candidates, is_otc_mode)`
- `check_liquidity_with_thresholds(ticker, candles, min_volume, min_ratio)`
- `get_blocked_reason(ticker)`
- `get_stats()`
- `_get_candles_for_candidate(cand)`
- `clear_cache()`

### ✅ `trading_bot\analysis\market_analyzer.py`

**Классы:**

- `TradingStyle` (1 методов)
  - `emoji(self)`
- `MarketAnalyzer` (5 методов)
  - `__init__(self)`
  - `analyze_market_conditions(self)`
    *Анализ текущих рыночных условий*
  - `select_trading_style(total_capital, market)`
    *АВТОМАТИЧЕСКИЙ ВЫБОР СТИЛЯ ТОРГОВЛИ*
  - `calculate_adaptive_parameters(total_capital, market)`
    *ПОЛНОСТЬЮ АВТОМАТИЧЕСКИЙ РАСЧЁТ ВСЕХ ПАРАМЕТРОВ*
  - `_calculate_price_filters(self)`
    *Расчёт ценовых фильтров на основе рыночных данных*

**Функции:**

- `_get_tbank()`
- `emoji()`
- `__init__()`
- `analyze_market_conditions()`
- `select_trading_style(total_capital, market)`
- `calculate_adaptive_parameters(total_capital, market)`
- `_calculate_price_filters()`

### ✅ `trading_bot\analysis\performance.py`

**Классы:**

- `PerformanceAnalyzer` (2 методов)
  - `__init__(bot)`
  - `analyze(self)`
    *Анализ эффективности за последние сделки*

**Функции:**

- `_get_telegram()`
- `__init__(bot)`
- `analyze()`

### ✅ `trading_bot\analysis\pivot_analyzer.py`

**Классы:**

- `PivotPoint` (0 методов)
- `PivotLevels` (0 методов)
- `PivotAnalyzer` (5 методов)
  - `__init__(left_bars, right_bars)`
  - `find_pivot_highs(high, left_bars, right_bars)`
  - `find_pivot_lows(low, left_bars, right_bars)`
  - `calculate_pivot_levels(high, low, close, open_price, method)`
  - `find_nearest_levels(current_price, levels)`

**Функции:**

- `__init__(left_bars, right_bars)`
- `find_pivot_highs(high, left_bars, right_bars)`
- `find_pivot_lows(low, left_bars, right_bars)`
- `calculate_pivot_levels(high, low, close, open_price, method)`
- `find_nearest_levels(current_price, levels)`

### ✅ `trading_bot\analysis\score_adjustment\calculator.py`

**Классы:**

- `AdjustmentResult` (2 методов)
  - `total_change(self)`
  - `reasons(self)`
- `ScoreAdjustmentCalculator` (2 методов)
  - `__init__(self)`
  - `adjust(score, patterns, supports, resistances, current_price, round_support, round_resistance)`

**Функции:**

- `total_change()`
- `reasons()`
- `__init__()`
- `adjust(score, patterns, supports, resistances, current_price, round_support, round_resistance)`

### ✅ `trading_bot\analysis\score_adjustment\rules.py`

**Классы:**

- `AdjustmentContext` (3 методов)
  - `is_bullish_pattern(self)`
  - `is_bearish_pattern(self)`
  - `has_doji(self)`
- `ScoreAdjustmentRule` (2 методов)
  - `__init__(weight)`
  - `apply(context)`
    *Применяет правило к score.*
- `BullishPatternRule` (1 методов)
  - `apply(context)`
- `BearishPatternRule` (1 методов)
  - `apply(context)`
- `DojiRule` (1 методов)
  - `apply(context)`
- `SupportRule` (1 методов)
  - `apply(context)`
- `ResistanceRule` (1 методов)
  - `apply(context)`

**Функции:**

- `is_bullish_pattern()`
- `is_bearish_pattern()`
- `has_doji()`
- `__init__(weight)`
- `apply(context)`
- `apply(context)`
- `apply(context)`
- `apply(context)`
- `apply(context)`
- `apply(context)`

### ✅ `trading_bot\analysis\stock_scanner.py`

**Классы:**

- `StockScanner` (11 методов)
  - `__init__(bot)`
  - `get_cache_stats(self)`
    *Получение статистики кэша*
  - `print_cache_stats(self)`
    *Вывод статистики кэша в консоль*
  - `_is_tradable_cached(figi, ticker)`
    *Кэшированная проверка доступности инструмента через API*
  - `scan(available_funds, force_refresh)`
    *Автоматический поиск доступных акций - ТОЛЬКО ЧЕРЕЗ API*
  - `_fast_filter(all_shares, max_lot_allowed, min_price, max_price)`
    *Быстрая фильтрация акций через API.*
  - `_get_prices_parallel(stocks)`
    *Многопоточное получение цен через API*
  - `_analyze_parallel(stocks, prices, is_short_disabled, min_price, max_price, max_lot_allowed)`
    *Многопоточный анализ акций с МУЛЬТИ-ТАЙМФРЕЙМОВОЙ ПРОВЕРКОЙ.*
  - `async _analyze_multi_timeframe(ticker, figi, timeframes)`
    *Мульти-таймфреймовый анализ через API.*
  - `async _check_delta_condition(ticker, figi)`
    *Проверка условия Δ (дельты) через API.*
  - `clear_cache(self)`
    *Очистка кэша сканера*

**Функции:**

- `_get_tbank()`
- `_get_analyzer()`
- `_get_validator()`
- `_get_instrument_filter()`
- `__init__(bot)`
- `get_cache_stats()`
- `print_cache_stats()`
- `_is_tradable_cached(figi, ticker)`
- `scan(available_funds, force_refresh)`
- `_fast_filter(all_shares, max_lot_allowed, min_price, max_price)`
- `_get_prices_parallel(stocks)`
- `_analyze_parallel(stocks, prices, is_short_disabled, min_price, max_price, max_lot_allowed)`
- `clear_cache()`
- `get_price(figi)`

### ✅ `trading_bot\analysis\strategy_engine.py`

**Классы:**

- `StrategyEngine` (6 методов)
  - `__init__(config)`
  - `analyze_signal(prices, volumes, name, candles)`
  - `_calculate_rsi(prices, period)`
  - `_calculate_macd(prices)`
  - `_calculate_bollinger(prices, period, std_devs)`
  - `_calculate_atr(candles, period)`

**Функции:**

- `std_dev(data)`
- `create_strategy_engine(capital, market_volatility)`
- `__init__(config)`
- `analyze_signal(prices, volumes, name, candles)`
- `_calculate_rsi(prices, period)`
- `_calculate_macd(prices)`
- `_calculate_bollinger(prices, period, std_devs)`
- `_calculate_atr(candles, period)`
- `std_dev(data)`
- `ema(data, period)`

### ✅ `trading_bot\analysis\technical_analyzer.py`

**Классы:**

- `TechnicalAnalyzer` (23 методов)
  - `__init__(engine, capital)`
  - `_get_figi_by_ticker(ticker, tbank)`
  - `_fetch_candles_moex(ticker, interval_minutes, days)`
  - `_fetch_candles_candlebuilder(ticker, interval_minutes, days)`
  - `fetch_candles(ticker, interval_minutes, days)`
    *Получение свечей с приоритетом T-Invest API*
  - `_get_optimal_interval(ticker, days)`
  - `async analyze_stock(figi, name, ticker, is_backtest)`
    *Профессиональный анализ акции*
  - `calculate_dynamic_sltp(prices, volumes, side)`
  - `_calculate_atr(prices, period)`
  - `_find_support_resistance(prices)`
  - `_cluster_levels(levels, tolerance)`
  - `_calculate_rsi(prices, period)`
  - `analyze_candle_patterns(candles)`
  - `find_support_resistance_advanced(candles)`
  - `_cluster_levels_advanced(levels, tolerance)`
  - `log_candle_patterns(patterns, ticker)`
  - `analyze_stock_sync(figi, name, ticker, is_backtest)`
  - `calculate_delta(high, low, open_price, close)`
  - `should_enter_long_by_delta(candle)`
  - `should_enter_short_by_delta(candle)`
  - `get_volatility_adjusted_params(prices, base_params)`
  - `analyze_timeframe(candles, timeframe_minutes)`
  - `analyze_multi_timeframe(ticker, timeframes)`

**Функции:**

- `_get_tbank()`
- `__init__(engine, capital)`
- `_get_figi_by_ticker(ticker, tbank)`
- `_fetch_candles_moex(ticker, interval_minutes, days)`
- `_fetch_candles_candlebuilder(ticker, interval_minutes, days)`
- `fetch_candles(ticker, interval_minutes, days)`
- `_get_optimal_interval(ticker, days)`
- `calculate_dynamic_sltp(prices, volumes, side)`
- `_calculate_atr(prices, period)`
- `_find_support_resistance(prices)`
- `_cluster_levels(levels, tolerance)`
- `_calculate_rsi(prices, period)`
- `analyze_candle_patterns(candles)`
- `find_support_resistance_advanced(candles)`
- `_cluster_levels_advanced(levels, tolerance)`
- `log_candle_patterns(patterns, ticker)`
- `analyze_stock_sync(figi, name, ticker, is_backtest)`
- `calculate_delta(high, low, open_price, close)`
- `should_enter_long_by_delta(candle)`
- `should_enter_short_by_delta(candle)`
- `get_volatility_adjusted_params(prices, base_params)`
- `analyze_timeframe(candles, timeframe_minutes)`
- `analyze_multi_timeframe(ticker, timeframes)`

### ✅ `trading_bot\analysis\validator.py`

**Классы:**

- `TickerValidator` (6 методов)
  - `__init__(bot)`
  - `validate(ticker, force)`
    *Валидация тикера через API*
  - `_perform_validation(ticker)`
    *Выполнение валидации через API*
  - `get_cached_validation(ticker)`
    *Получение кэшированной валидации*
  - `clear_cache(self)`
    *Очистка кэша валидации*
  - `get_stats(self)`
    *Получение статистики валидатора*

**Функции:**

- `_get_tbank()`
- `_get_instrument_filter()`
- `__init__(bot)`
- `validate(ticker, force)`
- `_perform_validation(ticker)`
- `get_cached_validation(ticker)`
- `clear_cache()`
- `get_stats()`

### ✅ `trading_bot\api\api_gateway.py`

**Классы:**

- `APIGateway` (19 методов)
  - `__init__(token)`
  - `account_id(self)`
    *Получение ID счета*
  - `client(self)`
    *Контекстный менеджер для клиента*
  - `post_order(figi, quantity, direction, price, order_type, confirm_margin)`
    *Отправка заявки (сырой вызов)*
  - `cancel_order(order_id)`
    *Отмена заявки*
  - `get_orders(self)`
    *Получение активных заявок*
  - `post_stop_order(figi, quantity, stop_price, direction, confirm_margin)`
    *Установка стоп-приказа*
  - `cancel_stop_order(stop_order_id)`
    *Отмена стоп-приказа*
  - `get_stop_orders(self)`
    *Получение активных стоп-приказов*
  - `get_candles(figi, from_date, to_date, interval)`
    *Получение свечей*
  - `get_current_price(figi)`
    *Получение текущей цены*
  - `get_trading_status(figi)`
    *Получение торгового статуса*
  - `get_margin_attributes(self)`
    *Получение маржинальных атрибутов*
  - `get_positions(self)`
    *Получение позиций*
  - `get_all_shares(limit)`
    *Получение всех акций*
  - `get_instrument_by_figi(figi)`
    *Получение информации об инструменте по FIGI*
  - `get_max_lots(figi, price)`
    *Получение максимального количества лотов*
  - `get_order_price(figi, direction, quantity, price)`
    *Расчет стоимости заявки*
  - `get_user_info(self)`
    *Информация о пользователе*

**Функции:**

- `__init__(token)`
- `account_id()`
- `client()`
- `post_order(figi, quantity, direction, price, order_type, confirm_margin)`
- `cancel_order(order_id)`
- `get_orders()`
- `post_stop_order(figi, quantity, stop_price, direction, confirm_margin)`
- `cancel_stop_order(stop_order_id)`
- `get_stop_orders()`
- `get_candles(figi, from_date, to_date, interval)`
- `get_current_price(figi)`
- `get_trading_status(figi)`
- `get_margin_attributes()`
- `get_positions()`
- `get_all_shares(limit)`
- `get_instrument_by_figi(figi)`
- `get_max_lots(figi, price)`
- `get_order_price(figi, direction, quantity, price)`
- `get_user_info()`

### ✅ `trading_bot\api\candles_client.py`

**Классы:**

- `TInvestCandlesClient` (5 методов)
  - `__init__(token)`
  - `_get_client(self)`
    *Ленивое создание клиента*
  - `get_figi_by_ticker(ticker)`
    *Получение FIGI по тикеру через глобальный клиент*
  - `get_candles(figi, interval_minutes, days, limit)`
    *Получение свечей через T-Invest API (делегирует tbank)*
  - `get_current_price(figi)`
    *Получение текущей цены (делегирует tbank)*

**Функции:**

- `get_candles_client()`
- `__init__(token)`
- `_get_client()`
- `get_figi_by_ticker(ticker)`
- `get_candles(figi, interval_minutes, days, limit)`
- `get_current_price(figi)`

### ✅ `trading_bot\api\data_fetcher.py`

**Классы:**

- `DataFetcher` (17 методов)
  - `__init__(gateway, rate_limiter)`
  - `get_current_price(figi)`
    *Получение текущей цены*
  - `get_candles(figi, days, interval_minutes)`
    *Получение свечей с кэшированием*
  - `get_candles_fast(figi, interval_seconds, days)`
    *Получение быстрых свечей (секундные интервалы)*
  - `get_all_shares(limit)`
    *Получение всех акций с кэшированием*
  - `get_positions(self)`
    *Получение позиций*
  - `get_trading_status(figi)`
    *Получение торгового статуса*
  - `get_available_funds(self)`
    *Получение доступных средств*
  - `get_margin_info(self)`
    *Получение информации о марже с кэшированием*
  - `check_margin_trading_allowed(self)`
    *Проверка доступности маржинальной торговли*
  - `get_max_lots(figi, direction, price)`
    *Получение максимального количества лотов*
  - `get_ticker_by_figi(figi)`
    *Получение тикера по FIGI*
  - `get_figi_by_ticker(ticker)`
    *Получение FIGI по тикеру*
  - `is_instrument_tradable(figi)`
    *Проверка, доступен ли инструмент для торговли*
  - `can_place_stop_orders(figi)`
    *Проверка, можно ли разместить стоп-приказ*
  - `get_operations_by_cursor(from_date, to_date, cursor, limit)`
    *Получение операций с курсором*
  - `clear_cache(self)`
    *Очистка всех кэшей*

**Функции:**

- `__init__(gateway, rate_limiter)`
- `get_current_price(figi)`
- `get_candles(figi, days, interval_minutes)`
- `get_candles_fast(figi, interval_seconds, days)`
- `get_all_shares(limit)`
- `get_positions()`
- `get_trading_status(figi)`
- `get_available_funds()`
- `get_margin_info()`
- `check_margin_trading_allowed()`
- `get_max_lots(figi, direction, price)`
- `get_ticker_by_figi(figi)`
- `get_figi_by_ticker(ticker)`
- `is_instrument_tradable(figi)`
- `can_place_stop_orders(figi)`
- `get_operations_by_cursor(from_date, to_date, cursor, limit)`
- `clear_cache()`

### ✅ `trading_bot\api\order_emulator.py`

**Классы:**

- `OrderEmulator` (6 методов)
  - `__init__(self)`
  - `emulate(figi, quantity, direction, price, ticker)`
    *Эмуляция заявки*
  - `_register_position(figi, ticker, quantity, price, direction)`
    *Регистрация позиции в менеджере*
  - `_send_notification(figi, ticker, quantity, price, direction)`
    *Отправка уведомления в Telegram*
  - `get_emulated_orders(self)`
    *Получение всех эмулированных заявок*
  - `clear_emulated_orders(self)`
    *Очистка эмулированных заявок*

**Функции:**

- `__init__()`
- `emulate(figi, quantity, direction, price, ticker)`
- `_register_position(figi, ticker, quantity, price, direction)`
- `_send_notification(figi, ticker, quantity, price, direction)`
- `get_emulated_orders()`
- `clear_emulated_orders()`

### ✅ `trading_bot\api\order_executor.py`

**Классы:**

- `OrderExecutor` (21 методов)
  - `__init__(gateway, rate_limiter, price_rounder, validation_service, order_emulator, data_fetcher)`
  - `buy(figi, quantity, use_market)`
    *Покупка*
  - `sell(figi, quantity, use_market)`
    *Продажа*
  - `sell_short(figi, quantity)`
    *Открытие SHORT позиции*
  - `place_limit_order(figi, quantity, direction, target_price)`
    *Лимитная заявка*
  - `place_stop_loss_order(figi, quantity, stop_price, side)`
    *Установка стоп-лосса*
  - `place_take_profit_order(figi, quantity, take_profit_price, side)`
    *Установка тейк-профита*
  - `place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
    *Отложенная заявка (реализована как лимитная)*
  - `is_confirmation_required(figi)`
    *Проверка, требует ли инструмент подтверждения сделок*
  - `get_recommended_order_type(figi, score)`
    *Рекомендация типа заявки*
  - `_should_use_market(figi)`
    *Определение, использовать ли рыночную заявку*
  - `_is_market_order_available(figi)`
    *Проверка доступности рыночных заявок*
  - `_is_otc_mode(figi)`
    *Проверка OTC режима*
  - `_place_market_order(figi, quantity, direction, is_short)`
    *Рыночная заявка*
  - `_place_order_direct(figi, quantity, direction, price, use_market)`
    *Прямое размещение заявки (для OTC)*
  - `_needs_margin(figi, direction)`
    *Определение, нужна ли маржа для заявки*
  - `_adjust_stop_price(figi, stop_price, side)`
    *Корректировка цены стоп-лосса*
  - `_adjust_take_profit_price(figi, tp_price, side)`
    *Корректировка цены тейк-профита*
  - `_handle_order_error(e, figi, ticker, direction, quantity, price)`
    *Обработка ошибок при отправке заявок*
  - `_get_ticker(figi)`
    *Получение тикера по FIGI*
  - `_is_shutting_down(self)`
    *Проверка, останавливается ли бот*

**Функции:**

- `__init__(gateway, rate_limiter, price_rounder, validation_service, order_emulator, data_fetcher)`
- `buy(figi, quantity, use_market)`
- `sell(figi, quantity, use_market)`
- `sell_short(figi, quantity)`
- `place_limit_order(figi, quantity, direction, target_price)`
- `place_stop_loss_order(figi, quantity, stop_price, side)`
- `place_take_profit_order(figi, quantity, take_profit_price, side)`
- `place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
- `is_confirmation_required(figi)`
- `get_recommended_order_type(figi, score)`
- `_should_use_market(figi)`
- `_is_market_order_available(figi)`
- `_is_otc_mode(figi)`
- `_place_market_order(figi, quantity, direction, is_short)`
- `_place_order_direct(figi, quantity, direction, price, use_market)`
- `_needs_margin(figi, direction)`
- `_adjust_stop_price(figi, stop_price, side)`
- `_adjust_take_profit_price(figi, tp_price, side)`
- `_handle_order_error(e, figi, ticker, direction, quantity, price)`
- `_get_ticker(figi)`
- `_is_shutting_down()`

### ✅ `trading_bot\api\price_rounder.py`

**Классы:**

- `PriceRounder` (5 методов)
  - `__init__(gateway)`
  - `get_min_price_increment(figi)`
    *Получение минимального шага цены для инструмента*
  - `round_price(figi, price)`
    *Округление цены до минимального шага инструмента*
  - `round_price_safe(figi, price)`
    *Безопасное округление с логированием отклонений*
  - `clear_cache(self)`
    *Очистка кэша шагов цен*

**Функции:**

- `__init__(gateway)`
- `get_min_price_increment(figi)`
- `round_price(figi, price)`
- `round_price_safe(figi, price)`
- `clear_cache()`

### ✅ `trading_bot\api\rate_limiter.py`

**Классы:**

- `RateLimiter` (5 методов)
  - `__init__(self)`
  - `wait(operation_type)`
    *Ожидание перед запросом (с учетом ошибок)*
  - `record_error(operation_type)`
    *Запись ошибки (увеличивает пенальти)*
  - `reset_errors(operation_type)`
    *Сброс счетчика ошибок*
  - `get_stats(self)`
    *Статистика rate limiter*

**Функции:**

- `__init__()`
- `wait(operation_type)`
- `record_error(operation_type)`
- `reset_errors(operation_type)`
- `get_stats()`

### ✅ `trading_bot\api\tbank_client.py`

**Классы:**

- `TBankClient` (38 методов)
  - `__init__(self)`
  - `account_id(self)`
  - `buy(figi, quantity, use_market)`
  - `sell(figi, quantity, use_market)`
  - `sell_short(figi, quantity)`
  - `place_limit_order(figi, quantity, direction, target_price)`
  - `place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
  - `cancel_order(order_id)`
  - `get_active_orders(self)`
  - `place_stop_loss_order(figi, quantity, stop_price, side)`
  - `place_take_profit_order(figi, quantity, take_profit_price, side)`
  - `get_stop_orders(self)`
  - `cancel_stop_order(stop_order_id)`
  - `get_current_price(figi)`
  - `get_candles(figi, days, interval_minutes)`
  - `get_candles_fast(figi, interval_seconds, days)`
  - `get_all_shares(limit)`
  - `get_positions(self)`
  - `get_trading_status(figi)`
  - `get_available_funds(self)`
  - `get_margin_info(self)`
  - `get_max_lots(figi, direction, price)`
  - `get_order_price(figi, direction, quantity, price)`
  - `get_order_price_info(figi, direction, quantity, price)`
  - `validate_order_before_send(figi, quantity, direction, price)`
  - `is_instrument_tradable(figi)`
  - `can_place_stop_orders(figi)`
  - `_get_ticker_by_figi(figi)`
    *Получение тикера по FIGI (с кэшированием)*
  - `_get_figi_by_ticker(ticker)`
    *Получение FIGI по тикеру (с кэшированием)*
  - `is_confirmation_required(figi)`
    *Проверка, требует ли инструмент подтверждения*
  - `get_recommended_order_type(figi, score)`
  - `emulate_order(figi, quantity, direction, price)`
  - `get_user_info(self)`
  - `check_qual_status(self)`
  - `get_user_tariff(self)`
  - `check_margin_trading_allowed(self)`
  - `get_timeout_stats(self)`
  - `get_operations_by_cursor(from_date, to_date, cursor, limit)`

**Функции:**

- `__init__()`
- `account_id()`
- `buy(figi, quantity, use_market)`
- `sell(figi, quantity, use_market)`
- `sell_short(figi, quantity)`
- `place_limit_order(figi, quantity, direction, target_price)`
- `place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
- `cancel_order(order_id)`
- `get_active_orders()`
- `place_stop_loss_order(figi, quantity, stop_price, side)`
- `place_take_profit_order(figi, quantity, take_profit_price, side)`
- `get_stop_orders()`
- `cancel_stop_order(stop_order_id)`
- `get_current_price(figi)`
- `get_candles(figi, days, interval_minutes)`
- `get_candles_fast(figi, interval_seconds, days)`
- `get_all_shares(limit)`
- `get_positions()`
- `get_trading_status(figi)`
- `get_available_funds()`
- `get_margin_info()`
- `get_max_lots(figi, direction, price)`
- `get_order_price(figi, direction, quantity, price)`
- `get_order_price_info(figi, direction, quantity, price)`
- `validate_order_before_send(figi, quantity, direction, price)`
- `is_instrument_tradable(figi)`
- `can_place_stop_orders(figi)`
- `_get_ticker_by_figi(figi)`
- `_get_figi_by_ticker(ticker)`
- `is_confirmation_required(figi)`
- `get_recommended_order_type(figi, score)`
- `emulate_order(figi, quantity, direction, price)`
- `get_user_info()`
- `check_qual_status()`
- `get_user_tariff()`
- `check_margin_trading_allowed()`
- `get_timeout_stats()`
- `get_operations_by_cursor(from_date, to_date, cursor, limit)`

### ✅ `trading_bot\api\validation_service.py`

**Классы:**

- `ValidationService` (4 методов)
  - `__init__(gateway, price_rounder)`
  - `validate_order(figi, quantity, direction, price)`
    *Валидация заявки перед отправкой*
  - `_has_position(figi)`
    *Проверка наличия позиции по инструменту*
  - `_check_margin_trading(self)`
    *Проверка доступности маржинальной торговли*

**Функции:**

- `__init__(gateway, price_rounder)`
- `validate_order(figi, quantity, direction, price)`
- `_has_position(figi)`
- `_check_margin_trading()`

### ✅ `trading_bot\backtest\backtest.py`

**Классы:**

- `AdvancedBacktester` (6 методов)
  - `__init__(initial_capital)`
  - `run_backtest(signals, prices, volumes, timestamps)`
    *Запуск бэктеста с динамическим управлением капиталом*
  - `_should_close(signal, position, current_price)`
  - `_calculate_volatility(prices)`
  - `_calculate_stats(self)`
  - `get_report(self)`
- `ProfessionalBacktester` (11 методов)
  - `__init__(initial_balance, risk_per_trade, min_confidence, take_profit_pct, stop_loss_pct, max_positions, commission_pct, slippage_pct, warmup_candles, days, engine)`
  - `_fetch_candles_moex(ticker, interval_minutes, days)`
  - `load_historical_data(ticker)`
  - `_calculate_position_size(price)`
  - `_apply_slippage(price, side)`
  - `run_single(ticker)`
  - `_open_position(ticker, price, time, side, analysis)`
  - `_close_position(pos, price, time, reason)`
  - `_get_stats(ticker)`
  - `export_results(ticker, stats)`
  - `plot_equity_curve(ticker)`
- `ParameterOptimizer` (5 методов)
  - `__init__(ticker, days)`
  - `optimize(self)`
  - `_save_best_params_to_file(best_result)`
  - `_get_best_parameters(best_result)`
  - `export_results(self)`

**Функции:**

- `get_cached_commission()`
- `__init__(initial_capital)`
- `run_backtest(signals, prices, volumes, timestamps)`
- `_should_close(signal, position, current_price)`
- `_calculate_volatility(prices)`
- `_calculate_stats()`
- `get_report()`
- `__init__(initial_balance, risk_per_trade, min_confidence, take_profit_pct, stop_loss_pct, max_positions, commission_pct, slippage_pct, warmup_candles, days, engine)`
- `_fetch_candles_moex(ticker, interval_minutes, days)`
- `load_historical_data(ticker)`
- `_calculate_position_size(price)`
- `_apply_slippage(price, side)`
- `run_single(ticker)`
- `_open_position(ticker, price, time, side, analysis)`
- `_close_position(pos, price, time, reason)`
- `_get_stats(ticker)`
- `export_results(ticker, stats)`
- `plot_equity_curve(ticker)`
- `__init__(ticker, days)`
- `optimize()`
- `_save_best_params_to_file(best_result)`
- `_get_best_parameters(best_result)`
- `export_results()`

### ✅ `trading_bot\backtest\backtest_configs.py`

**Функции:**

- `test_strategies(ticker, days)`
- `mock_info(msg)`
- `mock_success(msg)`
- `mock_error(msg, exc_info)`
- `mock_warning(msg)`
- `mock_debug(msg)`

### ✅ `trading_bot\backtest\backtest_runner.py`

**Функции:**

- `get_auto_commission()`
- `run_backtest(ticker, days, optimize)`
- `mock_info(msg)`
- `mock_success(msg)`
- `mock_error(msg, exc_info)`
- `mock_warning(msg)`
- `mock_debug(msg)`
- `mock_trade(ticker, direction, qty, price)`
- `mock_trade_profit(ticker, profit_pct, profit_amount)`
- `mock_balance(amount)`
- `mock_sep(title)`

### ✅ `trading_bot\backtest\parameter_optimizer.py`

**Классы:**

- `UnifiedParameterOptimizer` (8 методов)
  - `__init__(ticker, capital, days)`
  - `_get_adaptive_param_grid(self)`
    *Адаптивная сетка параметров в зависимости от капитала*
  - `_calculate_score(result, params)`
    *Расчёт оценки с учётом капитала и комиссий*
  - `_load_cached_data(self)`
    *Загрузка и кэширование данных*
  - `optimize(verbose)`
    *Основной процесс оптимизации*
  - `_get_best_parameters(self)`
    *Вывод лучших параметров*
  - `_save_results(self)`
    *Сохранение результатов*
  - `_get_risk_level(self)`

**Функции:**

- `optimize_with_validation(ticker, capital, days)`
- `run_optimization_for_portfolio(tickers, days)`
- `__init__(ticker, capital, days)`
- `_get_adaptive_param_grid()`
- `_calculate_score(result, params)`
- `_load_cached_data()`
- `optimize(verbose)`
- `_get_best_parameters()`
- `_save_results()`
- `_get_risk_level()`

### ✅ `trading_bot\bot.py`

**Классы:**

- `TradingBot` (35 методов)
  - `__init__(self)`
    *Инициализация бота*
  - `start(self)`
    *Запуск бота*
  - `stop(self)`
    *Остановка бота*
  - `health_check(self)`
    *Проверка здоровья системы*
  - `get_detailed_metrics(self)`
    *Получение детальной статистики*
  - `get_available_balance(self)`
    *Получение доступного баланса*
  - `get_portfolio(self)`
    *Получение портфеля*
  - `get_detailed_pnl(self)`
    *Детальный расчет P&L*
  - `clear_cache(self)`
    *Очистка всех кэшей*
  - `get_cache_stats(self)`
    *Статистика кэшей*
  - `print_cache_stats(self)`
    *Вывод статистики кэшей*
  - `_get_tbank(self)`
    *Получение экземпляра T-Bank клиента*
  - `_get_ticker_by_figi(figi)`
    *Получение тикера по FIGI*
  - `_update_flask_status(total)`
    *Обновление статуса в Flask*
  - `_save_state_to_db(self)`
    *Сохранение состояния в БД*
  - `_save_daily_stats(self)`
    *Сохранение дневной статистики*
  - `is_market_open(ticker)`
    *Проверка, открыт ли рынок*
  - `emergency_close_all_positions(self)`
    *Аварийное закрытие всех позиций*
  - `emergency_close_all_shorts(self)`
    *Аварийное закрытие всех SHORT позиций*
  - `check_and_close_if_margin_high(self)`
    *Проверка маржи и закрытие при необходимости*
  - `get_detailed_pnl(self)`
    *Детальный расчет P&L*
  - `get_available_balance(self)`
    *Получение доступного баланса*
  - `get_portfolio(self)`
    *Получение портфеля*
  - `get_margin_status(self)`
    *Получение статуса маржинальной торговли*
  - `get_validation_cache_stats(self)`
    *Статистика кэша валидации*
  - `clear_validation_cache(self)`
    *Очистка кэша валидации*
  - `get_validation_stats(self)`
    *Статистика валидации*
  - `get_scanner_cache_stats(self)`
    *Статистика кэша сканера*
  - `print_scanner_cache_stats(self)`
    *Вывод статистики кэша сканера*
  - `clear_scanner_cache(self)`
    *Очистка кэша сканера*
  - `get_all_cache_stats(self)`
    *Получение статистики всех кэшей*
  - `print_all_cache_stats(self)`
    *Вывод статистики всех кэшей*
  - `_get_available_balance(self)`
    *Внутренний метод для получения баланса*
  - `_get_portfolio(self)`
    *Внутренний метод для получения портфеля*
  - `_get_detailed_pnl(self)`
    *Внутренний метод для расчета P&L*

**Функции:**

- `__init__()`
- `start()`
- `stop()`
- `health_check()`
- `get_detailed_metrics()`
- `get_available_balance()`
- `get_portfolio()`
- `get_detailed_pnl()`
- `clear_cache()`
- `get_cache_stats()`
- `print_cache_stats()`
- `_get_tbank()`
- `_get_ticker_by_figi(figi)`
- `_update_flask_status(total)`
- `_save_state_to_db()`
- `_save_daily_stats()`
- `is_market_open(ticker)`
- `emergency_close_all_positions()`
- `emergency_close_all_shorts()`
- `check_and_close_if_margin_high()`
- `get_detailed_pnl()`
- `get_available_balance()`
- `get_portfolio()`
- `get_margin_status()`
- `get_validation_cache_stats()`
- `clear_validation_cache()`
- `get_validation_stats()`
- `get_scanner_cache_stats()`
- `print_scanner_cache_stats()`
- `clear_scanner_cache()`
- `get_all_cache_stats()`
- `print_all_cache_stats()`
- `_get_available_balance()`
- `_get_portfolio()`
- `_get_detailed_pnl()`

### ✅ `trading_bot\cache\position_cache.py`

**Классы:**

- `PositionCache` (4 методов)
  - `__init__(default_ttl)`
  - `get(key)`
    *Получение данных из кэша*
  - `set(key, data, ttl)`
    *Сохранение данных в кэш*
  - `clear(self)`
    *Очистка кэша*

**Функции:**

- `__init__(default_ttl)`
- `get(key)`
- `set(key, data, ttl)`
- `clear()`

### ✅ `trading_bot\cache\price_cache.py`

**Классы:**

- `PriceCache` (5 методов)
  - `__init__(default_ttl)`
  - `get(figi)`
    *Получение цены из кэша*
  - `set(figi, price, ttl)`
    *Сохранение цены в кэш*
  - `clear(self)`
    *Очистка кэша*
  - `invalidate(figi)`
    *Инвалидация конкретного ключа*

**Функции:**

- `__init__(default_ttl)`
- `get(figi)`
- `set(figi, price, ttl)`
- `clear()`
- `invalidate(figi)`

### ✅ `trading_bot\cache\ttl_cache.py`

**Классы:**

- `TTLCache` (16 методов)
  - `__init__(default_ttl, max_size, name)`
    *Инициализация кэша*
  - `_cleanup_expired(key)`
    *Очистка просроченных записей*
  - `_enforce_max_size(self)`
    *Принудительное соблюдение максимального размера кэша (FIFO)*
  - `set(key, value, ttl)`
    *Установка значения в кэш*
  - `get(key, default)`
    *Получение значения из кэша*
  - `delete(key)`
    *Удаление ключа из кэша*
  - `clear(self)`
    *Полная очистка кэша*
  - `exists(key)`
    *Проверка существования ключа в кэше (без удаления просроченн*
  - `get_ttl(key)`
    *Получение оставшегося времени жизни ключа*
  - `get_stats(self)`
    *Получение статистики кэша*
  - `keys(self)`
    *Получение всех ключей (только активные, непросроченные)*
  - `items(self)`
    *Получение всех элементов (только активные, непросроченные)*
  - `__contains__(key)`
    *Поддержка оператора 'in'*
  - `__len__(self)`
    *Поддержка len()*
  - `__repr__(self)`
  - `clear_all(self)`
    *Очистка ВСЕХ глобальных кэшей*

**Функции:**

- `cached(ttl, key_prefix)`
- `_test_ttl_cache()`
- `__init__(default_ttl, max_size, name)`
- `_cleanup_expired(key)`
- `_enforce_max_size()`
- `set(key, value, ttl)`
- `get(key, default)`
- `delete(key)`
- `clear()`
- `exists(key)`
- `get_ttl(key)`
- `get_stats()`
- `keys()`
- `items()`
- `__contains__(key)`
- `__len__()`
- `__repr__()`
- `clear_all()`
- `decorator(func)`
- `debug(msg)`
- `info(msg)`
- `warning(msg)`
- `wrapper()`

### ✅ `trading_bot\cache\validation_cache.py`

**Классы:**

- `ValidationCache` (4 методов)
  - `__init__(default_ttl_hours)`
  - `get(ticker)`
    *Получение результата валидации из кэша*
  - `set(ticker, passed, stats)`
    *Сохранение результата валидации*
  - `clear(self)`
    *Очистка кэша*

**Функции:**

- `__init__(default_ttl_hours)`
- `get(ticker)`
- `set(ticker, passed, stats)`
- `clear()`

### ✅ `trading_bot\config.py`

**Классы:**

- `TradingConfig` (35 методов)
  - `get_max_drawdown_for_mode(capital)`
    *Получение максимальной просадки для режима капитала*
  - `get_timeout_for_mode(capital)`
    *Получение таймаута для режима капитала*
  - `get_timeframe_drawdown_limit(timeframe)`
    *Получение лимита просадки для конкретного тайм-фрейма*
  - `get_max_positions_for_timeframe(timeframe)`
    *Получение максимального количества позиций для тайм-фрейма*
  - `get_volatility_adjustment(volatility)`
    *Получение коэффициентов корректировки на основе волатильност*
  - `get_adaptive_params_by_volatility(capital, volatility)`
    *Получение адаптивных параметров на основе капитала и волатил*
  - `check_reserve_after_trade(available_funds, trade_cost)`
    *Проверка резерва после сделки (Правило 2).*
  - `is_timeframe_blocked(timeframe, drawdown)`
    *Проверка, заблокирован ли тайм-фрейм из-за просадки.*
  - `should_recover_timeframe(timeframe, drawdown)`
    *Проверка, можно ли разблокировать тайм-фрейм.*
  - `get_protection_config_summary(self)`
    *Сводка конфигурации защитных механизмов*
  - `print_protection_config(self)`
    *Вывод конфигурации защиты в консоль*
  - `get_dynamic_timeframes(session_minutes, step)`
    *Динамическая нарезка времени.*
  - `get_sltp_from_risk(capital, volatility)`
    *Расчёт SL/TP/Trailing из ЕДИНСТВЕННОГО параметра риска.*
  - `__post_init__(self)`
    *Валидация*
  - `get_capital_mode(capital)`
  - `get_trading_style_name(capital)`
  - `get_adaptive_position_size(capital)`
  - `get_adaptive_max_positions(capital)`
  - `get_adaptive_stop_loss(capital)`
  - `get_adaptive_take_profit(capital)`
  - `get_adaptive_trailing(capital)`
  - `get_adaptive_timeout(capital)`
  - `get_adaptive_cycle(capital)`
  - `get_adaptive_long_threshold(capital)`
  - `get_adaptive_short_threshold(capital)`
  - `get_adaptive_min_trade_amount(capital)`
  - `get_adaptive_vwap_threshold(capital)`
  - `get_adaptive_volume_spike(capital)`
  - `is_trading_allowed_by_capital(capital)`
  - `can_use_margin(total_capital)`
  - `update_short_settings(total_capital)`
  - `emergency_disable_short(margin_rate, consecutive_losses)`
  - `update_market_conditions(volatility, trend)`
  - `get_cache_ttl_for_mode(capital, cache_type)`
    *Получение TTL кэша в зависимости от режима капитала*
  - `get_cache_settings(capital)`
    *Получение всех настроек кэша для текущего капитала*

**Функции:**

- `get_max_drawdown_for_mode(capital)`
- `get_timeout_for_mode(capital)`
- `get_timeframe_drawdown_limit(timeframe)`
- `get_max_positions_for_timeframe(timeframe)`
- `get_volatility_adjustment(volatility)`
- `get_adaptive_params_by_volatility(capital, volatility)`
- `check_reserve_after_trade(available_funds, trade_cost)`
- `is_timeframe_blocked(timeframe, drawdown)`
- `should_recover_timeframe(timeframe, drawdown)`
- `get_protection_config_summary()`
- `print_protection_config()`
- `get_dynamic_timeframes(session_minutes, step)`
- `get_sltp_from_risk(capital, volatility)`
- `__post_init__()`
- `get_capital_mode(capital)`
- `get_trading_style_name(capital)`
- `get_adaptive_position_size(capital)`
- `get_adaptive_max_positions(capital)`
- `get_adaptive_stop_loss(capital)`
- `get_adaptive_take_profit(capital)`
- `get_adaptive_trailing(capital)`
- `get_adaptive_timeout(capital)`
- `get_adaptive_cycle(capital)`
- `get_adaptive_long_threshold(capital)`
- `get_adaptive_short_threshold(capital)`
- `get_adaptive_min_trade_amount(capital)`
- `get_adaptive_vwap_threshold(capital)`
- `get_adaptive_volume_spike(capital)`
- `is_trading_allowed_by_capital(capital)`
- `can_use_margin(total_capital)`
- `update_short_settings(total_capital)`
- `emergency_disable_short(margin_rate, consecutive_losses)`
- `update_market_conditions(volatility, trend)`
- `get_cache_ttl_for_mode(capital, cache_type)`
- `get_cache_settings(capital)`

### ✅ `trading_bot\core\cache_manager.py`

**Классы:**

- `CacheManager` (22 методов)
  - `__init__(config)`
  - `get_price(figi)`
    *Получение цены из кэша*
  - `set_price(figi, price, ttl)`
    *Сохранение цены в кэш*
  - `invalidate_price(figi)`
    *Инвалидация цены*
  - `get_positions(self)`
    *Получение позиций из кэша*
  - `set_positions(positions, ttl)`
    *Сохранение позиций в кэш*
  - `invalidate_positions(self)`
    *Инвалидация позиций*
  - `get_validation(ticker)`
    *Получение результата валидации из кэша*
  - `set_validation(ticker, passed, stats)`
    *Сохранение результата валидации*
  - `invalidate_validation(ticker)`
    *Инвалидация валидации*
  - `get_figi_by_ticker(ticker)`
    *Получение FIGI по тикеру*
  - `get_ticker_by_figi(figi)`
    *Получение тикера по FIGI*
  - `set_figi_ticker_mapping(figi, ticker)`
    *Сохранение маппинга FIGI-Ticker*
  - `is_temp_skipped(figi)`
    *Проверка, не заблокирован ли инструмент временно*
  - `add_temp_skip(figi, minutes)`
    *Добавление временной блокировки*
  - `is_blacklisted(figi)`
    *Проверка, не в черном ли списке*
  - `add_to_blacklist(figi, minutes)`
    *Добавление в черный список*
  - `cleanup_expired(self)`
    *Очистка просроченных блокировок*
  - `clear_all(self)`
    *Очистка всех кэшей*
  - `get_stats(self)`
    *Получение статистики всех кэшей*
  - `_get_hit_rate(hits, misses)`
    *Расчет процента попаданий*
  - `print_stats(self)`
    *Вывод статистики в консоль*

**Функции:**

- `__init__(config)`
- `get_price(figi)`
- `set_price(figi, price, ttl)`
- `invalidate_price(figi)`
- `get_positions()`
- `set_positions(positions, ttl)`
- `invalidate_positions()`
- `get_validation(ticker)`
- `set_validation(ticker, passed, stats)`
- `invalidate_validation(ticker)`
- `get_figi_by_ticker(ticker)`
- `get_ticker_by_figi(figi)`
- `set_figi_ticker_mapping(figi, ticker)`
- `is_temp_skipped(figi)`
- `add_temp_skip(figi, minutes)`
- `is_blacklisted(figi)`
- `add_to_blacklist(figi, minutes)`
- `cleanup_expired()`
- `clear_all()`
- `get_stats()`
- `_get_hit_rate(hits, misses)`
- `print_stats()`

### ✅ `trading_bot\core\candle_builder.py`

**Классы:**

- `Candle` (2 методов)
  - `update(price, volume, timestamp)`
    *Обновление свечи новой сделкой*
  - `to_dict(self)`
- `TechnicalIndicators` (7 методов)
  - `calculate_rsi(prices, period)`
    *Расчет RSI (Relative Strength Index)*
  - `calculate_macd(prices, fast, slow, signal)`
    *Расчет MACD (Moving Average Convergence Divergence)*
  - `calculate_bollinger(prices, period, std_dev)`
    *Расчет полос Боллинджера*
  - `calculate_moving_averages(prices, periods)`
    *Расчет скользящих средних*
  - `calculate_atr(candles, period)`
    *Расчет ATR (Average True Range)*
  - `calculate_vwap(candles)`
    *Расчет VWAP (Volume Weighted Average Price)*
  - `calculate_obv(prices, volumes)`
    *Расчет OBV (On-Balance Volume)*
- `MoexAPIClient` (13 методов)
  - `__init__(cache_ttl, max_retries, timeout, rate_limit)`
  - `async _get_session(self)`
    *Получение или создание сессии*
  - `async _rate_limit(self)`
    *Rate limiting для соблюдения лимитов API*
  - `async request(url, params, timeout, retry_on_error)`
    *Универсальный метод для запросов к MOEX API с улучшенной обр*
  - `async get_candles(ticker, interval, days, start_date, end_date, market, board)`
    *Получение исторических свечей с MOEX*
  - `async get_last_price(ticker)`
    *Получение последней цены по тикеру*
  - `async get_security_info(ticker)`
    *Получение полной информации о ценной бумаге*
  - `async find_securities(query, limit)`
    *Поиск ценных бумаг по запросу*
  - `async get_board_info(ticker, board)`
    *Получение информации о доске торгов*
  - `async close(self)`
    *Закрытие клиента*
  - `clear_cache(self)`
    *Очистка кэша*
  - `get_stats(self)`
    *Получение статистики*
  - `async _close_session(self)`
    *Принудительное закрытие сессии при ошибках соединения*
- `CandleBuilder` (33 методов)
  - `__new__(self)`
    *Синглтон — всегда возвращаем один и тот же экземпляр*
  - `__init__(api_client, max_history, instrument_manager, enable_moex, enable_realtime_builder, test_mode)`
  - `async _ensure_moex_client(self)`
    *Гарантированная инициализация MOEX клиента*
  - `async start(self)`
    *Запуск CandleBuilder*
  - `async stop(self)`
    *Остановка CandleBuilder*
  - `async _cleanup_loop(self)`
    *Фоновая очистка кэша с проверкой флага running*
  - `_cleanup_old_cache(self)`
    *Очистка старого кэша*
  - `async get_candles_from_moex(ticker, interval, days, start_date, end_date)`
    *Получение свечей из MOEX ISS API*
  - `_generate_mock_candles(ticker, days)`
    *Генерация тестовых свечей для self-test*
  - `_wait_for_rate_limit(operation_type)`
    *Rate limiting для MOEX запросов*
  - `async get_current_price_from_moex(ticker)`
    *Получение текущей цены из MOEX*
  - `async get_candles_from_alfa(figi, days, interval)`
    *Получение исторических свечей через Alfa API*
  - `_price_to_rub(price)`
    *Конвертация из копеек в рубли*
  - `async get_candles(identifier, source, interval, days, use_cache, cache_ttl)`
    *Универсальное получение свечей из разных источников*
  - `async add_trade(symbol, price, volume, timestamp)`
    *Добавление сделки для построения свечей в реальном времени*
  - `async _process_trade(figi, trade_data)`
    *Внутренняя обработка сделки*
  - `async _update_candle(figi, interval, price, volume, timestamp)`
    *Обновление свечи для указанного интервала*
  - `async get_candles_for_figi(figi, interval, limit)`
    *Получение сформированных свечей для FIGI*
  - `async get_current_candle(figi, interval)`
    *Получение текущей (незакрытой) свечи*
  - `async get_price_history(figi, limit)`
    *Получение истории цен*
  - `async get_volume_history(figi, limit)`
    *Получение истории объемов*
  - `async get_tick_history(figi, limit)`
    *Получение истории тиков*
  - `async get_indicators(figi, interval, force_refresh)`
    *Получение технических индикаторов для инструмента*
  - `_calculate_price_change(prices, days)`
    *Расчет изменения цены за N дней*
  - `async get_ticker_by_figi(figi)`
  - `get_stats(self)`
    *Получение полной статистики*
  - `_get_cache_ratio(self)`
    *Расчет процента попаданий в кэш*
  - `clear_cache(self)`
    *Очистка всех кэшей*
  - `reset_stats(self)`
    *Сброс статистики*
  - `async clear_instrument_data(figi)`
    *Очистка данных по конкретному инструменту*
  - `async shutdown(self)`
    *Полное завершение работы с очисткой всех ресурсов*
  - `calculate_stochastic(candles, period)`
    *Расчет стохастического осциллятора (Stochastic Oscillator)*
  - `calculate_all_indicators(prices, volumes, candles)`
    *Рассчёт ВСЕХ индикаторов одним методом*
- `DummyNumpy` (4 методов)
  - `mean(arr)`
  - `std(arr)`
  - `diff(arr)`
  - `where(condition, x, y)`
- `DummyPandas` (0 методов)
- `Series` (3 методов)
  - `__init__(data)`
  - `ewm(span, adjust)`
  - `mean(self)`

**Функции:**

- `update(price, volume, timestamp)`
- `to_dict()`
- `calculate_rsi(prices, period)`
- `calculate_macd(prices, fast, slow, signal)`
- `calculate_bollinger(prices, period, std_dev)`
- `calculate_moving_averages(prices, periods)`
- `calculate_atr(candles, period)`
- `calculate_vwap(candles)`
- `calculate_obv(prices, volumes)`
- `__init__(cache_ttl, max_retries, timeout, rate_limit)`
- `clear_cache()`
- `get_stats()`
- `__new__()`
- `__init__(api_client, max_history, instrument_manager, enable_moex, enable_realtime_builder, test_mode)`
- `_cleanup_old_cache()`
- `_generate_mock_candles(ticker, days)`
- `_wait_for_rate_limit(operation_type)`
- `_price_to_rub(price)`
- `_calculate_price_change(prices, days)`
- `get_stats()`
- `_get_cache_ratio()`
- `clear_cache()`
- `reset_stats()`
- `calculate_stochastic(candles, period)`
- `calculate_all_indicators(prices, volumes, candles)`
- `mean(arr)`
- `std(arr)`
- `diff(arr)`
- `where(condition, x, y)`
- `__init__(data)`
- `ewm(span, adjust)`
- `mean()`

### ✅ `trading_bot\core\candle_sync_wrapper.py`

**Функции:**

- `_run_loop(loop)`
- `init_candle_builder(test_mode)`
- `get_candles_sync(ticker, interval_minutes, days)`
- `get_current_price_sync(ticker)`
- `shutdown_candle_builder()`
- `get_indicators_sync(ticker, interval_minutes)`
- `calc_rsi(prices, period)`

### ✅ `trading_bot\core\market_checker.py`

**Классы:**

- `MarketChecker` (7 методов)
  - `__init__(self)`
  - `is_otc_mode(figi)`
    *Проверка OTC режима с API проверкой*
  - `_is_otc_by_time(self)`
    *Проверка OTC по времени (fallback)*
  - `is_main_session(self)`
    *Проверка основной сессии*
  - `is_evening_session(self)`
    *Проверка вечерней сессии*
  - `is_morning_session(self)`
    *Проверка утренней сессии*
  - `get_session_name(self)`
    *Получение названия текущей сессии*

**Функции:**

- `__init__()`
- `is_otc_mode(figi)`
- `_is_otc_by_time()`
- `is_main_session()`
- `is_evening_session()`
- `is_morning_session()`
- `get_session_name()`

### ✅ `trading_bot\core\moex_client.py`

**Классы:**

- `MoexClient` (23 методов)
  - `__init__(timeout, min_interval)`
  - `async _get_session(self)`
    *Получение или создание сессии с улучшенной конфигурацией*
  - `async _close_session(self)`
    *Принудительное закрытие сессии с очисткой всех ресурсов*
  - `async _rate_limit(self)`
    *Rate limiting для соблюдения лимитов API*
  - `_should_skip_ticker(ticker)`
    *Проверка, нужно ли пропустить тикер из-за частых ошибок*
  - `_record_error(ticker)`
    *Запись ошибки для тикера*
  - `_record_success(ticker)`
    *Сброс счётчика ошибок при успехе*
  - `_get_cache_key(ticker, interval_minutes, days)`
    *Формирование ключа кэша*
  - `_get_from_cache(key)`
    *Получение данных из кэша*
  - `_set_cache(key, data)`
    *Сохранение данных в кэш*
  - `async _request_context(ticker)`
    *Контекстный менеджер для безопасных запросов*
  - `async get_candles(ticker, interval_minutes, days, market, board, use_cache)`
    *Получение свечей с MOEX с улучшенной обработкой ошибок и кэш*
  - `get_candles_sync(ticker, interval_minutes, days)`
    *Синхронная обёртка для get_candles*
  - `async get_current_price(ticker, market)`
    *Получение текущей цены с MOEX*
  - `get_current_price_sync(ticker, market)`
    *Синхронное получение текущей цены*
  - `async get_ticker_by_figi(figi)`
    *Получение тикера по FIGI с кэшированием*
  - `clear_cache(self)`
    *Очистка всех кэшей*
  - `get_stats(self)`
    *Получение статистики клиента*
  - `reset_error_stats(ticker)`
    *Сброс статистики ошибок*
  - `async health_check(self)`
    *Проверка здоровья клиента*
  - `async __aenter__(self)`
    *Контекстный менеджер вход*
  - `async __aexit__(exc_type, exc_val, exc_tb)`
    *Контекстный менеджер выход - гарантированное закрытие*
  - `async close(self)`
    *Полное закрытие клиента с очисткой всех ресурсов*

**Функции:**

- `__init__(timeout, min_interval)`
- `_should_skip_ticker(ticker)`
- `_record_error(ticker)`
- `_record_success(ticker)`
- `_get_cache_key(ticker, interval_minutes, days)`
- `_get_from_cache(key)`
- `_set_cache(key, data)`
- `get_candles_sync(ticker, interval_minutes, days)`
- `get_current_price_sync(ticker, market)`
- `clear_cache()`
- `get_stats()`
- `reset_error_stats(ticker)`

### ✅ `trading_bot\core\moex_sync_fetcher.py`

**Классы:**

- `MoexSyncFetcher` (4 методов)
  - `__init__(self)`
  - `_rate_limit(self)`
    *Rate limiting для соблюдения лимитов API*
  - `get_candles(ticker, interval_minutes, days)`
    *Получение свечей с MOEX*
  - `close(self)`
    *Закрытие сессии*

**Функции:**

- `__init__()`
- `_rate_limit()`
- `get_candles(ticker, interval_minutes, days)`
- `close()`

### ✅ `trading_bot\core\session_manager.py`

**Классы:**

- `SessionManager` (10 методов)
  - `__init__(bot)`
  - `start(trading_bot)`
    *Запуск менеджера сессий*
  - `stop(self)`
    *Остановка менеджера сессий*
  - `_run(self)`
    *Основной цикл*
  - `_on_session_change(old_session, new_session)`
    *Обработка смены сессии*
  - `is_trading_allowed(ticker, figi)`
    *Проверка, можно ли торговать сейчас*
  - `_is_trading_time_by_schedule(self)`
    *Проверка по расписанию (существующая логика)*
  - `_get_evening_session_tickers(self)`
    *Возвращает множество тикеров для вечерней сессии*
  - `get_current_session(self)`
    *Возвращает текущую сессию*
  - `get_minutes_to_end(self)`
    *Возвращает минут до конца сессии и тип сессии*

**Функции:**

- `__init__(bot)`
- `start(trading_bot)`
- `stop()`
- `_run()`
- `_on_session_change(old_session, new_session)`
- `is_trading_allowed(ticker, figi)`
- `_is_trading_time_by_schedule()`
- `_get_evening_session_tickers()`
- `get_current_session()`
- `get_minutes_to_end()`

### ✅ `trading_bot\core\settings_manager.py`

**Классы:**

- `SettingsManager` (9 методов)
  - `__init__(config_file)`
  - `_load(self)`
    *Загрузка настроек из файла*
  - `_save(self)`
    *Сохранение настроек в файл*
  - `_apply_to_config(self)`
    *Применение настроек к глобальному config*
  - `get(key, default)`
    *Получение настройки*
  - `set(key, value)`
    *Установка настройки*
  - `get_all(self)`
    *Получение всех настроек*
  - `get_settings_text(self)`
    *Форматированный текст настроек для Telegram*
  - `reset_to_defaults(self)`
    *Сброс настроек до значений по умолчанию*

**Функции:**

- `__init__(config_file)`
- `_load()`
- `_save()`
- `_apply_to_config()`
- `get(key, default)`
- `set(key, value)`
- `get_all()`
- `get_settings_text()`
- `reset_to_defaults()`

### ✅ `trading_bot\core\shutdown_handler.py`

**Классы:**

- `ShutdownHandler` (5 методов)
  - `__init__(bot)`
  - `shutdown(self)`
    *Корректное завершение*
  - `_save_state(self)`
    *Сохранение состояния в БД*
  - `_should_close_positions(self)`
    *Проверка, нужно ли закрывать позиции при остановке*
  - `_close_all_positions(self)`
    *Закрытие всех позиций*

**Функции:**

- `__init__(bot)`
- `shutdown()`
- `_save_state()`
- `_should_close_positions()`
- `_close_all_positions()`

### ✅ `trading_bot\core\signal_analyzer.py`

**Классы:**

- `SignalAnalyzer` (9 методов)
  - `__init__(bot)`
  - `analyze_stock(figi, ticker, name, is_backtest)`
    *Полный анализ акции*
  - `_get_technical_analysis(figi, ticker, name, is_backtest)`
    *Получение технического анализа*
  - `_get_fundamental_analysis(ticker)`
    *Получение фундаментального анализа*
  - `_calculate_confidence(technical, fundamental)`
    *Расчет уверенности в сигнале*
  - `_get_capital(self)`
    *Получение текущего капитала*
  - `get_cached_analysis(ticker)`
    *Получение кэшированного анализа*
  - `clear_cache(self)`
    *Очистка кэша анализа*
  - `get_cache_stats(self)`
    *Статистика кэша*

**Функции:**

- `__init__(bot)`
- `analyze_stock(figi, ticker, name, is_backtest)`
- `_get_technical_analysis(figi, ticker, name, is_backtest)`
- `_get_fundamental_analysis(ticker)`
- `_calculate_confidence(technical, fundamental)`
- `_get_capital()`
- `get_cached_analysis(ticker)`
- `clear_cache()`
- `get_cache_stats()`

### ✅ `trading_bot\core\trading_loop.py`

**Классы:**

- `TradingLoop` (30 методов)
  - `__init__(bot)`
  - `start(self)`
  - `stop(self)`
  - `_log_final_stats(self)`
    *Логирование финальной статистики*
  - `_run(self)`
    *Основной цикл*
  - `_check_overnight_positions(self)`
    *ШАГ 10: Проверка позиций перед ночью.*
  - `_check_trading_time(self)`
    *Проверка времени торгов с учётом праздников, режимов и откры*
  - `_get_capital(self)`
    *Получение капитала с обработкой ошибок*
  - `_configure_short(total_capital)`
    *Настройка SHORT с детальным логированием*
  - `_update_market_conditions(self)`
    *Обновление рыночных условий*
  - `_get_positions(self)`
    *Получение позиций с детальным логированием*
  - `_log_positions(positions)`
    *Детальное логирование позиций*
  - `_check_margin(self)`
    *Проверка маржи с детальным логированием*
  - `_handle_margin_status(margin_rate)`
    *Обработка статуса маржи с уведомлениями*
  - `_close_positions_if_needed(positions, total_capital)`
    *Закрытие позиций при необходимости с детальным логированием*
  - `_close_by_time(current_time, positions)`
    *Закрытие позиций по времени*
  - `_update_trading_mode(self)`
    *Обновление режима торгов с детальным логированием*
  - `_apply_trading_parameters(self)`
    *Применение параметров торговли в зависимости от режима*
  - `_adaptive_configuration(total_capital)`
    *Адаптивная настройка под капитал с детальным логированием*
  - `_open_positions(total_capital, available_funds, current_positions)`
    *Открытие новых позиций с детальным логированием*
  - `_check_positions(self)`
    *Проверка стоп-лоссов и тейк-профитов*
  - `_calculate_sleep_time(cycle_time)`
    *Расчёт времени паузы с учётом ошибок*
  - `_log_configuration(self)`
    *Логирование текущей конфигурации*
  - `_sync_positions(self)`
    *Синхронизация позиций при старте*
  - `_get_consecutive_losses(self)`
    *Получение количества убыточных сделок подряд через get_opera*
  - `cleanup_memory(self)`
    *Очистка памяти с детальным логированием*
  - `_is_exchange_time(self)`
  - `_is_holiday(self)`
  - `_log_status(total_capital, positions_count, margin_rate)`
    *Логирование статуса*
  - `_update_flask_status(total_capital)`
    *Обновление статуса в Flask*

**Функции:**

- `_get_tbank()`
- `_get_telegram()`
- `__init__(bot)`
- `start()`
- `stop()`
- `_log_final_stats()`
- `_run()`
- `_check_overnight_positions()`
- `_check_trading_time()`
- `_get_capital()`
- `_configure_short(total_capital)`
- `_update_market_conditions()`
- `_get_positions()`
- `_log_positions(positions)`
- `_check_margin()`
- `_handle_margin_status(margin_rate)`
- `_close_positions_if_needed(positions, total_capital)`
- `_close_by_time(current_time, positions)`
- `_update_trading_mode()`
- `_apply_trading_parameters()`
- `_adaptive_configuration(total_capital)`
- `_open_positions(total_capital, available_funds, current_positions)`
- `_check_positions()`
- `_calculate_sleep_time(cycle_time)`
- `_log_configuration()`
- `_sync_positions()`
- `_get_consecutive_losses()`
- `cleanup_memory()`
- `_is_exchange_time()`
- `_is_holiday()`
- `_log_status(total_capital, positions_count, margin_rate)`
- `_update_flask_status(total_capital)`

### ✅ `trading_bot\core\trading_orchestrator.py`

**Классы:**

- `TradingOrchestrator` (20 методов)
  - `__init__(bot)`
  - `start(self)`
    *Запуск оркестратора*
  - `stop(self)`
    *Остановка оркестратора*
  - `_run(self)`
    *Основной цикл оркестратора*
  - `_get_capital(self)`
    *Получение капитала*
  - `_get_available_funds(self)`
    *Получение доступных средств*
  - `_is_trading_time(self)`
    *Проверка торгового времени*
  - `_update_market_conditions(self)`
    *Обновление рыночных условий*
  - `_check_margin(self)`
    *Проверка маржи*
  - `_get_positions(self)`
    *Получение позиций*
  - `_check_positions(self)`
    *Проверка существующих позиций*
  - `_open_positions(total_capital, available, current_positions)`
    *Открытие новых позиций*
  - `_get_available_stocks(available)`
    *Получение доступных акций*
  - `_can_open_position(stock)`
    *Проверка, можно ли открыть позицию*
  - `_open_position(stock, available)`
    *Открытие позиции*
  - `_update_status(total, positions)`
    *Обновление статуса*
  - `_save_state(self)`
    *Сохранение состояния*
  - `_calculate_sleep_time(cycle_duration)`
    *Расчет времени паузы*
  - `_sleep(seconds)`
    *Ожидание с проверкой флага остановки*
  - `get_stats(self)`
    *Получение статистики*

**Функции:**

- `__init__(bot)`
- `start()`
- `stop()`
- `_run()`
- `_get_capital()`
- `_get_available_funds()`
- `_is_trading_time()`
- `_update_market_conditions()`
- `_check_margin()`
- `_get_positions()`
- `_check_positions()`
- `_open_positions(total_capital, available, current_positions)`
- `_get_available_stocks(available)`
- `_can_open_position(stock)`
- `_open_position(stock, available)`
- `_update_status(total, positions)`
- `_save_state()`
- `_calculate_sleep_time(cycle_duration)`
- `_sleep(seconds)`
- `get_stats()`

### ✅ `trading_bot\diagnostic\test_position_opening.py`

**Классы:**

- `PositionDiagnostic` (10 методов)
  - `__init__(self)`
  - `run_diagnostic(self)`
    *Запуск полной диагностики*
  - `_check_api(self)`
    *Проверка API*
  - `_check_capital(self)`
    *Проверка капитала*
  - `_check_instruments(self)`
    *Проверка инструментов*
  - `_test_filtering_detailed(self)`
    *ТЕСТ ФИЛЬТРАЦИИ С ДЕТАЛЬНЫМ ЛОГОМ*
  - `_test_signal_detection(self)`
    *Тест обнаружения сигналов*
  - `_test_direct_purchase(self)`
    *Прямая тестовая покупка*
  - `_print_summary(self)`
    *Итоговый отчёт*
  - `_get_figi_by_ticker(ticker)`
    *Получение FIGI по тикеру*
- `MockCandidate` (1 методов)
  - `__init__(ticker, figi, price)`

**Функции:**

- `separator(char, length)`
- `main()`
- `__init__()`
- `run_diagnostic()`
- `_check_api()`
- `_check_capital()`
- `_check_instruments()`
- `_test_filtering_detailed()`
- `_test_signal_detection()`
- `_test_direct_purchase()`
- `_print_summary()`
- `_get_figi_by_ticker(ticker)`
- `__init__(ticker, figi, price)`

### ✅ `trading_bot\libs\invest-python-sdk\base_service.py`

**Классы:**

- `BaseService` (1 методов)
  - `__init__(channel, metadata)`

**Функции:**

- `__init__(channel, metadata)`

### ❌ `trading_bot\libs\invest-python-sdk\conftest.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `pytest_addoption(parser)`
- `pytest_collection_modifyitems(config, items)`

### ❌ `trading_bot\libs\invest-python-sdk\examples\all_candles.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\async_all_candles.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_candles_with_limit.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_insider_deals.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_last_prices.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_market_values.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_orders.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_risk_rates.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_sandbox_max_lots.py`

*Ошибка импорта: KeyError: 'INVEST_SANDBOX_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_signals.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_strategies.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_tech_analysis.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_get_trading_statuses.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_indicatives.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_instrument_favorites.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_operations_stream.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_order_state_stream.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_post_order_async.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_retrying_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\async_stream_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\cancel_orders.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\download_all_candles.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\easy_async_stream_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\easy_stream_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_active_orders.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_candles_with_limit.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_last_prices.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_last_trades.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_market_values.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_operations_by_cursor.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `get_request(cursor)`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_orders.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_risk_rates.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_sandbox_max_lots.py`

*Ошибка импорта: KeyError: 'INVEST_SANDBOX_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_signals.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_strategies.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_tech_analysis.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\get_trading_statuses.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\instrument_cache.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instrument_cache_warmup.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\async_get_asset_reports.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\async_get_assets.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\async_get_bond_events.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\async_get_bonds.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\async_get_consensus_forecasts.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\async_get_forecast_by.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\async_news.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ✅ `trading_bot\libs\invest-python-sdk\examples\instruments\async_structured_notes.py`

### ✅ `trading_bot\libs\invest-python-sdk\examples\instruments\async_structured_notes_by.py`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_asset_fundamentals.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_asset_reports.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_assets.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_bond_events.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_bonds.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_brands.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_consensus_forecasts.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_dfa_by.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_dfas.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_forecast_by.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_insider_deals.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\get_news.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\indicatives.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\instrument_favorites.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\instrument_find_by_ticker.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\instruments.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\instruments\options.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\examples\instruments\structured_notes.py`

**Функции:**

- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\examples\instruments\structured_notes_by.py`

**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\logger.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\market_order_stop_order.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`
- `post_stop_orders(client, account_id, post_order_response)`

### ❌ `trading_bot\libs\invest-python-sdk\examples\max_lots.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\open_sandbox_account.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\operations_stream.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\order_price.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\order_state_stream.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\porfolio_stream_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\positions_stream.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\post_order.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\post_order_async.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\retrying_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


### ✅ `trading_bot\libs\invest-python-sdk\examples\sandbox\async_sandbox_get_order_price.py`

### ✅ `trading_bot\libs\invest-python-sdk\examples\sandbox\sandbox_cancel_stop_order.py`

**Функции:**

- `main()`
- `cancel_stop_order(sandbox_service, account_id, stop_order_id)`

### ✅ `trading_bot\libs\invest-python-sdk\examples\sandbox\sandbox_get_accounts.py`

**Функции:**

- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\examples\sandbox\sandbox_get_order_price.py`

**Функции:**

- `main()`
- `get_order_price(sandbox_service, account_id, instrument_id, price)`

### ✅ `trading_bot\libs\invest-python-sdk\examples\sandbox\sandbox_get_stop_orders.py`

**Функции:**

- `main()`
- `get_stop_orders(sandbox_service, account_id, status)`

### ✅ `trading_bot\libs\invest-python-sdk\examples\sandbox\sandbox_post_stop_order.py`

**Функции:**

- `main()`
- `post_stop_order(sandbox_service, account_id, instrument_id, stop_order_direction, quantity, price)`

### ❌ `trading_bot\libs\invest-python-sdk\examples\sandbox_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\strategies\moving_average.py`

*Ошибка импорта: No module named 'matplotlib'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\stream_client.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`
- `request_iterator()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\trailing_stop.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\examples\users\async_currency_transfer.py`

### ✅ `trading_bot\libs\invest-python-sdk\examples\users\async_get_bank_accounts.py`

### ✅ `trading_bot\libs\invest-python-sdk\examples\users\async_pay_in.py`

### ✅ `trading_bot\libs\invest-python-sdk\examples\users\currency_transfer.py`

**Функции:**

- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\examples\users\get_bank_accounts.py`

**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\users\get_user_info.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\examples\users\pay_in.py`

**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\wiseplat_cancel_all_stop_orders.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\wiseplat_create_take_profit_stop_order.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\wiseplat_get_figi_for_ticker.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\examples\wiseplat_live_strategy_print_ohlcv.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Классы:**

- `LogOnlyCandlesStrategy` (5 методов)
  - `__init__(figi, timeframe, days_back, check_interval, client)`
  - `async get_historical_data(self)`
    *Gets historical data for the instrument. Returns list of can*
  - `async ensure_market_open(self)`
    *Ensure that the market is open. Loop until the instrument is*
  - `async main_cycle(self)`
    *Main cycle for live strategy.*
  - `async start(self)`
    *Strategy starts from this function.*

**Функции:**

- `__init__(figi, timeframe, days_back, check_interval, client)`

### ❌ `trading_bot\libs\invest-python-sdk\examples\wiseplat_set_get_sandbox_balance.py`

*Ошибка импорта: KeyError: 'INVEST_TOKEN'*


**Функции:**

- `add_money_sandbox(client, account_id, money, currency)`
- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\download_protos.py`

**Функции:**

- `main()`
- `_clear_in_start()`
- `_download_protos()`
- `_extract_protos()`
- `_move_protos()`
- `_clear_in_end()`
- `_modify_protos()`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\__main__.py`

**Функции:**

- `run_executable(original_run)`
- `run(cmd)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\annotation_generator.py`

**Классы:**

- `AnnotationGenerator` (1 методов)
  - `process_annotation(annotation_type)`

**Функции:**

- `process_annotation(annotation_type)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\base_generators.py`

**Классы:**

- `BaseServiceMethodGenerator` (6 методов)
  - `__init__(importer, protobuf_importer, pyfile)`
  - `_add_function_body_imports(self)`
  - `_get_annotation(class_type, is_stream)`
  - `_get_args(input_class)`
  - `create(method)`
  - `_get_dataclass_from_protobuf_call(request_class_name)`
- `BaseSyncServiceAnyUnaryFunctionGenerator` (0 методов)
- `BaseSyncServiceAnyStreamFunctionGenerator` (0 методов)
- `BaseAIOServiceAnyUnaryFunctionGenerator` (0 методов)
- `BaseAIOServiceAnyStreamFunctionGenerator` (0 методов)

**Функции:**

- `__init__(importer, protobuf_importer, pyfile)`
- `_add_function_body_imports()`
- `_get_annotation(class_type, is_stream)`
- `_get_args(input_class)`
- `create(method)`
- `_get_dataclass_from_protobuf_call(request_class_name)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\base_service_source_generator.py`

**Классы:**

- `BaseServiceSourceGenerator` (2 методов)
  - `__init__(importer)`
  - `create_source(self)`

**Функции:**

- `__init__(importer)`
- `create_source()`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\constants.py`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\enum_generator.py`

**Классы:**

- `EnumGenerator` (2 методов)
  - `__init__(importer)`
  - `process_enum(element)`

**Функции:**

- `__init__(importer)`
- `process_enum(element)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\file_generator.py`

**Классы:**

- `SourceGenerator` (3 методов)
  - `__init__(proto_file, out_dir, pyfile, parser, type_mapper, global_importer, protobuf_importer)`
  - `generate_source(self)`
  - `_read_proto(self)`

**Функции:**

- `__init__(proto_file, out_dir, pyfile, parser, type_mapper, global_importer, protobuf_importer)`
- `generate_source()`
- `_read_proto()`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\generators_of_async_methods.py`

**Классы:**

- `ServiceMethodUnaryUnaryFunctionGenerator` (1 методов)
  - `_get_function_body(method)`
- `ServiceMethodStreamUnaryFunctionGenerator` (1 методов)
  - `_get_function_body(method)`
- `ServiceMethodUnaryStreamFunctionGenerator` (1 методов)
  - `_get_function_body(method)`
- `ServiceMethodStreamStreamFunctionGenerator` (1 методов)
  - `_get_function_body(method)`
- `AIOServiceMethodGenerator` (1 методов)
  - `process_service_method(method)`

**Функции:**

- `_get_stub_initialization(request_variable_name, method_name, is_stream)`
- `_get_protobuf_to_dataclass_call(response_class_name)`
- `_get_function_body(method)`
- `_get_function_body(method)`
- `_get_function_body(method)`
- `_get_function_body(method)`
- `process_service_method(method)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\generators_of_sync_methods.py`

**Классы:**

- `ServiceMethodUnaryUnaryFunctionGenerator` (2 методов)
  - `__get_function_body(method)`
  - `_get_function_body(method)`
- `ServiceMethodStreamUnaryFunctionGenerator` (0 методов)
- `ServiceMethodUnaryStreamFunctionGenerator` (2 методов)
  - `__get_function_body(method)`
  - `_get_function_body(method)`
- `ServiceMethodStreamStreamFunctionGenerator` (2 методов)
  - `__get_function_body(method)`
  - `_get_function_body(method)`
- `SyncServiceMethodGenerator` (1 методов)
  - `process_service_method(method)`

**Функции:**

- `__get_function_body(method)`
- `_get_function_body(method)`
- `__get_function_body(method)`
- `_get_function_body(method)`
- `__get_function_body(method)`
- `_get_function_body(method)`
- `process_service_method(method)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\imports_resolver.py`

**Классы:**

- `Importer` (4 методов)
  - `__init__(self)`
  - `define_dependency(name, package)`
  - `import_dependency(name, package)`
  - `remove_circular_dependencies(self)`
- `ProtobufImporter` (4 методов)
  - `__init__(parser, suffix, pyfiles)`
  - `get_attribute(element_name, protobuf_package_name, importer)`
  - `_read_proto(proto_file)`
  - `_init_imports(self)`

**Функции:**

- `__init__()`
- `define_dependency(name, package)`
- `import_dependency(name, package)`
- `remove_circular_dependencies()`
- `__init__(parser, suffix, pyfiles)`
- `get_attribute(element_name, protobuf_package_name, importer)`
- `_read_proto(proto_file)`
- `_init_imports()`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\message_class_field_generator.py`

**Классы:**

- `ClassFieldGenerator` (6 методов)
  - `__init__(importer, type_mapper)`
  - `process_field(field)`
  - `_safe_field_name(unsafe_field_name)`
  - `_construct_field(field, annotation, is_optional)`
  - `_process_repeated_field(field)`
  - `_process_single_field(field, is_optional)`
- `OneOfGenerator` (2 методов)
  - `__init__(class_field_generator)`
  - `process(one_of)`
- `MessageClassGenerator` (4 методов)
  - `__init__(importer, type_mapper)`
  - `process_proto_message(current_element)`
  - `_process_element(element, class_body, inner_classes, class_name, deprecated_fields, outer_class_name)`
  - `_get_post_import_deprecation_warning(deprecated_fields)`

**Функции:**

- `__init__(importer, type_mapper)`
- `process_field(field)`
- `_safe_field_name(unsafe_field_name)`
- `_construct_field(field, annotation, is_optional)`
- `_process_repeated_field(field)`
- `_process_single_field(field, is_optional)`
- `__init__(class_field_generator)`
- `process(one_of)`
- `__init__(importer, type_mapper)`
- `process_proto_message(current_element)`
- `_process_element(element, class_body, inner_classes, class_name, deprecated_fields, outer_class_name)`
- `_get_post_import_deprecation_warning(deprecated_fields)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\package_generator.py`

**Классы:**

- `PackageGenerator` (4 методов)
  - `__init__(self)`
  - `_extende_types(self)`
  - `generate_sources(proto_dir, out_dir, base_lib_dir)`
  - `_create_base_service(importer, out_dir)`

**Функции:**

- `__init__()`
- `_extende_types()`
- `generate_sources(proto_dir, out_dir, base_lib_dir)`
- `_create_base_service(importer, out_dir)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\service_generators.py`

**Классы:**

- `ServiceGenerator` (4 методов)
  - `__init__(importer, pyfile, protobuf_importer)`
  - `_process_service(service, generator_cls)`
  - `process_sync_service(service)`
  - `process_aio_service(service)`

**Функции:**

- `__init__(importer, pyfile, protobuf_importer)`
- `_process_service(service, generator_cls)`
- `process_sync_service(service)`
- `process_aio_service(service)`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\service_method_generator.py`

**Классы:**

- `ServiceMethodGenerator` (2 методов)
  - `__init__(importer, protobuf_importer, pyfile)`
  - `process_service_method(method)`

**Функции:**

- `__init__(importer, protobuf_importer, pyfile)`
- `process_service_method(method)`

### ❌ `trading_bot\libs\invest-python-sdk\scripts\noxfile.py`

*Ошибка импорта: No module named 'nox'*


**Функции:**

- `tests(session)`

### ❌ `trading_bot\libs\invest-python-sdk\scripts\update_issue_templates.py`

*Ошибка импорта: No module named 'yaml'*


**Функции:**

- `add_version(version, file)`
- `main()`

### ✅ `trading_bot\libs\invest-python-sdk\scripts\update_package_version.py`

**Функции:**

- `set_version(new_value, constant_name, file_path)`
- `main()`

### ❌ `trading_bot\libs\invest-python-sdk\scripts\version.py`

*Ошибка импорта: No module named 'tomlkit'*


**Функции:**

- `main()`
- `get_current_version()`
- `parse_version(version)`
- `next_beta_version(version)`
- `version_to_str(version)`
- `remove_prefix(text, prefix)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\_error_hub.py`

**Функции:**

- `sanitize_bearer_tokens(event, hint)`
- `init_error_hub(client)`
- `handle_error_hub_gen()`
- `handle_aio_error_hub_gen()`
- `_sanitize_value(value)`
- `decorator(func)`
- `decorator(func)`
- `wrapper()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\_errors.py`

**Функции:**

- `handle_request_error(name)`
- `handle_request_error_gen(name)`
- `handle_aio_request_error(name)`
- `handle_aio_request_error_gen(name)`
- `decorator(func)`
- `decorator(func)`
- `decorator(func)`
- `decorator(func)`
- `wrapper()`
- `wrapper()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\_grpc_helpers.py`

**Классы:**

- `FieldMetadata` (1 методов)
  - `get(field)`
    *Return the field metadata for a dataclass field.*
- `Enum` (1 методов)
  - `from_string(name)`
- `Message` (0 методов)
- `Service` (1 методов)
  - `__init__(channel, metadata)`
- `UnknownType` (0 методов)

**Функции:**

- `ts_to_datetime(value)`
- `datetime_to_ts(value)`
- `dataclass_field(number, proto_type)`
- `enum_field(number, group, optional)`
- `bool_field(number, group, optional)`
- `int32_field(number, group, optional)`
- `int64_field(number, group, optional)`
- `uint32_field(number, group, optional)`
- `uint64_field(number, group, optional)`
- `sint32_field(number, group, optional)`
- `sint64_field(number, group, optional)`
- `float_field(number, group, optional)`
- `double_field(number, group, optional)`
- `fixed32_field(number, group, optional)`
- `fixed64_field(number, group, optional)`
- `sfixed32_field(number, group, optional)`
- `sfixed64_field(number, group, optional)`
- `string_field(number, group, optional)`
- `bytes_field(number, group, optional)`
- `message_field(number, group, wraps, optional)`
- `map_field(number, key_type, value_type, group)`
- `to_unsafe_field_name(field_name)`
- `_init_enum(enum_class, value)`
- `protobuf_to_dataclass(pb_obj, dataclass_type)`
- `dataclass_to_protobuf(dataclass_obj, protobuf_obj)`
- `_update_field(field_type, protobuf_obj, field_name, field_value)`
- `get(field)`
- `from_string(name)`
- `__init__(channel, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\async_services.py`

**Классы:**

- `AsyncServices` (4 методов)
  - `__init__(channel, token, sandbox_token, app_name)`
  - `create_market_data_stream(self)`
  - `async cancel_all_orders(account_id)`
  - `async get_all_candles(self)`
- `InstrumentsService` (42 методов)
  - `async trading_schedules(self)`
  - `async bond_by(self)`
  - `async bonds(self)`
  - `async currency_by(self)`
  - `async currencies(self)`
  - `async etf_by(self)`
  - `async etfs(self)`
  - `async future_by(self)`
  - `async futures(self)`
  - `async option_by(self)`
  - `async options(self)`
  - `async options_by(self)`
  - `async share_by(self)`
  - `async shares(self)`
  - `async indicatives(request)`
  - `async get_accrued_interests(self)`
  - `async get_futures_margin(self)`
  - `async get_instrument_by(self)`
  - `async get_dividends(self)`
  - `async get_bond_coupons(self)`
  - `async get_bond_events(request)`
  - `async get_asset_by(self)`
  - `async get_assets(request)`
  - `async get_favorites(self)`
  - `async edit_favorites(self)`
  - `async create_favorite_group(request)`
  - `async delete_favorite_group(request)`
  - `async get_favorite_groups(request)`
  - `async get_countries(self)`
  - `async find_instrument(self)`
  - `async get_brands(paging)`
  - `async get_brands_by(id)`
  - `async get_asset_fundamentals(request)`
  - `async get_asset_reports(request)`
  - `async get_consensus_forecasts(request)`
  - `async get_forecast_by(request)`
  - `async get_risk_rates(request)`
  - `async get_insider_deals(request)`
  - `async get_structured_note_by(request)`
  - `async get_structured_notes(request)`
  - `async get_dfas(self)`
  - `async get_dfa_by(request)`
- `MarketDataService` (9 методов)
  - `async get_candles(self)`
  - `async get_last_prices(self)`
  - `async get_order_book(self)`
  - `async get_trading_status(self)`
  - `async get_trading_statuses(self)`
  - `async get_last_trades(self)`
  - `async get_close_prices(self)`
  - `async get_tech_analysis(self)`
  - `async get_market_values(self)`
- `MarketDataStreamService` (4 методов)
  - `async _convert_market_data_stream_request(request_iterator)`
  - `async _convert_market_data_server_side_stream_request(request_iterator)`
  - `async market_data_stream(request_iterator)`
  - `async market_data_server_side_stream(request_iterator)`
- `OperationsService` (7 методов)
  - `async get_operations(self)`
  - `async get_portfolio(self)`
  - `async get_positions(self)`
  - `async get_withdraw_limits(self)`
  - `async get_broker_report(self)`
  - `async get_dividends_foreign_issuer(self)`
  - `async get_operations_by_cursor(request)`
- `OperationsStreamService` (3 методов)
  - `async portfolio_stream(self)`
  - `async positions_stream(self)`
  - `async operations_stream(request)`
- `OrdersStreamService` (2 методов)
  - `async trades_stream(self)`
  - `async order_state_stream(self)`
- `OrdersService` (8 методов)
  - `async post_order(self)`
  - `async post_order_async(request)`
  - `async cancel_order(self)`
  - `async get_order_state(self)`
  - `async get_orders(self)`
  - `async replace_order(request)`
  - `async get_max_lots(request)`
  - `async get_order_price(request)`
- `UsersService` (8 методов)
  - `async get_accounts(self)`
  - `async get_margin_attributes(self)`
  - `async get_user_tariff(self)`
  - `async get_info(self)`
  - `async get_bank_accounts(self)`
  - `async currency_transfer(request)`
  - `async pay_in(request)`
  - `async get_account_values(request)`
- `SandboxService` (19 методов)
  - `async open_sandbox_account(name)`
  - `async get_sandbox_accounts(self)`
  - `async close_sandbox_account(self)`
  - `async post_sandbox_order(self)`
  - `async replace_sandbox_order(request)`
  - `async get_sandbox_orders(self)`
  - `async cancel_sandbox_order(self)`
  - `async get_sandbox_order_state(self)`
  - `async get_sandbox_positions(self)`
  - `async get_sandbox_operations(self)`
  - `async get_sandbox_portfolio(self)`
  - `async sandbox_pay_in(self)`
  - `async get_sandbox_withdraw_limits(self)`
  - `async get_sandbox_max_lots(self)`
  - `async post_sandbox_order_async(self)`
  - `async post_sandbox_stop_order(self)`
  - `async get_sandbox_stop_orders(self)`
  - `async cancel_sandbox_stop_order(self)`
  - `async get_sandbox_order_price(request)`
- `StopOrdersService` (3 методов)
  - `async post_stop_order(self)`
  - `async get_stop_orders(self)`
  - `async cancel_stop_order(self)`
- `SignalsService` (2 методов)
  - `async get_signals(self)`
  - `async get_strategies(self)`

**Функции:**

- `__init__(channel, token, sandbox_token, app_name)`
- `create_market_data_stream()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\instruments_cache\cache.py`

**Классы:**

- `InstrumentCallCacheSettings` (0 методов)
- `InstrumentCallCache` (4 методов)
  - `__init__(settings)`
  - `get(instrument_name, id_type, class_code, id)`
  - `put(instrument_name, response)`
  - `_alias_key(self)`

**Функции:**

- `cache_instrument_call(func)`
- `_get_instrument_name(method_name)`
- `__init__(settings)`
- `get(instrument_name, id_type, class_code, id)`
- `put(instrument_name, response)`
- `_alias_key()`
- `sync_wrapper()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\market_data_cache\cache.py`

**Классы:**

- `MarketDataCache` (7 методов)
  - `__init__(settings, services)`
  - `_get_candles_from_net(figi, interval, from_, to, instrument_id, candle_source_type)`
  - `_with_saving_into_cache(storage, from_net)`
  - `_filter_complete_candles(candles)`
  - `get_all_candles(self)`
  - `_get_figi_cache_storage(figi, interval)`
  - `_round_net_range(net_range, interval_delta)`

**Функции:**

- `__init__(settings, services)`
- `_get_candles_from_net(figi, interval, from_, to, instrument_id, candle_source_type)`
- `_with_saving_into_cache(storage, from_net)`
- `_filter_complete_candles(candles)`
- `get_all_candles()`
- `_get_figi_cache_storage(figi, interval)`
- `_round_net_range(net_range, interval_delta)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\market_data_cache\cache_settings.py`

**Классы:**

- `MarketDataCacheFormat` (0 методов)
- `MarketDataCacheSettings` (0 методов)
- `FileMetaData` (0 методов)

**Функции:**

- `meta_file_context(meta_file_path)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\market_data_cache\datetime_range.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\market_data_cache\instrument_date_range_market_data.py`

**Классы:**

- `InstrumentDateRangeData` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\market_data_cache\instrument_market_data_storage.py`

**Классы:**

- `InstrumentMarketDataStorage` (21 методов)
  - `__init__(figi, interval, settings)`
  - `_get_base_file_path(figi, interval)`
  - `_datetime_to_safe_filename(dt)`
  - `_get_file_path(date_range)`
  - `_get_metafile(file)`
  - `_get_cache_file_for_instrument(instrument_dir, interval)`
  - `_get_cache_dir_for_instrument(figi)`
  - `_get_range_from_file(reader, request_range)`
  - `_get_candles_from_cache(file, request_range)`
  - `_order_rows(dict_reader1, dict_reader2)`
  - `_order_candles(tmp_dict_reader, historic_candles)`
  - `_write_candles_file(data)`
  - `_candle_from_row(row)`
  - `_get_intersection(request_range, cached_range)`
  - `_merge_intersecting_files(file1, range1, file2, range2)`
  - `_get_distinct_product(cached_range_in_file)`
  - `_try_merge_files(cached_range_in_file)`
  - `get(request_range)`
  - `update(data_list)`
  - `merge(self)`
  - `_get_cached_items_sorted_by_start(cached_range_in_file)`

**Функции:**

- `__init__(figi, interval, settings)`
- `_get_base_file_path(figi, interval)`
- `_datetime_to_safe_filename(dt)`
- `_get_file_path(date_range)`
- `_get_metafile(file)`
- `_get_cache_file_for_instrument(instrument_dir, interval)`
- `_get_cache_dir_for_instrument(figi)`
- `_get_range_from_file(reader, request_range)`
- `_get_candles_from_cache(file, request_range)`
- `_order_rows(dict_reader1, dict_reader2)`
- `_order_candles(tmp_dict_reader, historic_candles)`
- `_write_candles_file(data)`
- `_candle_from_row(row)`
- `_get_intersection(request_range, cached_range)`
- `_merge_intersecting_files(file1, range1, file2, range2)`
- `_get_distinct_product(cached_range_in_file)`
- `_try_merge_files(cached_range_in_file)`
- `get(request_range)`
- `update(data_list)`
- `merge()`
- `_get_cached_items_sorted_by_start(cached_range_in_file)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\market_data_cache\interface.py`

**Классы:**

- `IInstrumentMarketDataStorage` (2 методов)
  - `get(request_range)`
  - `update(data_list)`

**Функции:**

- `get(request_range)`
- `update(data_list)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\market_data_cache\serialization.py`

**Функции:**

- `custom_asdict_factory(data)`
- `convert_value(obj)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\caching\overrides.py`

**Классы:**

- `TTLCache` (1 методов)
  - `__init__(maxsize, ttl, timer, getsizeof)`
- `InstrumentIdType` (0 методов)
- `InstrumentCacheableMethodsToWarmup` (0 методов)
- `InstrumentCacheableMethods` (0 методов)

**Функции:**

- `__init__(maxsize, ttl, timer, getsizeof)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\candle_getter_protocol.py`

**Классы:**

- `CandleGetter` (1 методов)
  - `get_all_candles(self)`

**Функции:**

- `get_all_candles()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\channels.py`

**Функции:**

- `create_channel()`
- `_with_options(options, _required_options)`
- `_with_option(options, key, value)`
- `_contains_option(options, expected_option_name)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\clients.py`

**Классы:**

- `Client` (3 методов)
  - `__init__(token)`
  - `__enter__(self)`
  - `__exit__(exc_type, exc_val, exc_tb)`
- `AsyncClient` (3 методов)
  - `__init__(token)`
  - `async __aenter__(self)`
  - `async __aexit__(exc_type, exc_val, exc_tb)`

**Функции:**

- `__init__(token)`
- `__enter__()`
- `__exit__(exc_type, exc_val, exc_tb)`
- `__init__(token)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\constants.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\exceptions.py`

**Классы:**

- `InvestError` (0 методов)
- `RequestError` (1 методов)
  - `__init__(code, details, metadata)`
- `UnauthenticatedError` (0 методов)
- `AioRequestError` (1 методов)
  - `__init__(code, details, metadata)`
- `AioUnauthenticatedError` (0 методов)
- `MarketDataStreamError` (0 методов)
- `IsNotSubscribedError` (0 методов)

**Функции:**

- `__init__(code, details, metadata)`
- `__init__(code, details, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\_quotation_patch.py`

**Функции:**

- `__init__(units, nano)`
- `__add__(other)`
- `__sub__(other)`
- `__hash__()`
- `__eq__(other)`
- `__lt__(other)`
- `__le__(other)`
- `__gt__(other)`
- `__ge__(other)`
- `__abs__()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\base_service.py`

**Классы:**

- `BaseService` (1 методов)
  - `__init__(channel, metadata)`

**Функции:**

- `__init__(channel, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\common.py`

**Классы:**

- `InstrumentType` (0 методов)
- `InstrumentStatus` (0 методов)
- `SecurityTradingStatus` (0 методов)
- `PriceType` (0 методов)
- `ResultSubscriptionStatus` (0 методов)
- `RealExchange` (0 методов)
- `MoneyValue` (0 методов)
- `Quotation` (0 методов)
- `PingRequest` (0 методов)
- `PingDelaySettings` (0 методов)
- `Ping` (0 методов)
- `Page` (0 методов)
- `PageResponse` (0 методов)
- `ResponseMetadata` (0 методов)
- `BrandData` (0 методов)
- `ErrorDetail` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\common_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\common_pb2_grpc.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\google\api\field_behavior.py`

**Классы:**

- `FieldBehavior` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\google\api\field_behavior_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\google\api\field_behavior_pb2_grpc.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\instruments.py`

**Классы:**

- `CouponType` (0 методов)
- `OptionDirection` (0 методов)
- `OptionPaymentType` (0 методов)
- `OptionStyle` (0 методов)
- `OptionSettlementType` (0 методов)
- `InstrumentIdType` (0 методов)
- `ShareType` (0 методов)
- `AssetType` (0 методов)
- `StructuredProductType` (0 методов)
- `EditFavoritesActionType` (0 методов)
- `Recommendation` (0 методов)
- `RiskLevel` (0 методов)
- `BondType` (0 методов)
- `InstrumentExchangeType` (0 методов)
- `TradingSchedulesRequest` (0 методов)
- `TradingSchedulesResponse` (0 методов)
- `TradingSchedule` (0 методов)
- `TradingDay` (0 методов)
- `InstrumentRequest` (0 методов)
- `InstrumentsRequest` (0 методов)
- `FilterOptionsRequest` (0 методов)
- `NewsRequest` (0 методов)
- `BondResponse` (0 методов)
- `BondsResponse` (0 методов)
- `GetBondCouponsRequest` (1 методов)
  - `__post_init__(self)`
- `GetBondCouponsResponse` (0 методов)
- `GetBondEventsRequest` (0 методов)
- `GetBondEventsResponse` (0 методов)
- `Coupon` (0 методов)
- `CurrencyResponse` (0 методов)
- `CurrenciesResponse` (0 методов)
- `EtfResponse` (0 методов)
- `EtfsResponse` (0 методов)
- `FutureResponse` (0 методов)
- `FuturesResponse` (0 методов)
- `OptionResponse` (0 методов)
- `OptionsResponse` (0 методов)
- `Option` (1 методов)
  - `__post_init__(self)`
- `ShareResponse` (0 методов)
- `SharesResponse` (0 методов)
- `StructuredNoteResponse` (0 методов)
- `StructuredNotesResponse` (0 методов)
- `NewsResponse` (0 методов)
- `NewsItem` (0 методов)
- `Table` (0 методов)
- `NewsInstrument` (0 методов)
- `NewsInstrumentInfo` (0 методов)
- `Bond` (1 методов)
  - `__post_init__(self)`
- `Currency` (1 методов)
  - `__post_init__(self)`
- `Etf` (1 методов)
  - `__post_init__(self)`
- `Future` (1 методов)
  - `__post_init__(self)`
- `Share` (1 методов)
  - `__post_init__(self)`
- `StructuredNote` (0 методов)
- `GetAccruedInterestsRequest` (1 методов)
  - `__post_init__(self)`
- `GetAccruedInterestsResponse` (0 методов)
- `AccruedInterest` (0 методов)
- `GetFuturesMarginRequest` (1 методов)
  - `__post_init__(self)`
- `GetFuturesMarginResponse` (0 методов)
- `InstrumentResponse` (0 методов)
- `Instrument` (1 методов)
  - `__post_init__(self)`
- `GetDividendsRequest` (1 методов)
  - `__post_init__(self)`
- `GetDividendsResponse` (0 методов)
- `Dividend` (0 методов)
- `AssetRequest` (0 методов)
- `AssetResponse` (0 методов)
- `AssetsRequest` (0 методов)
- `AssetsResponse` (0 методов)
- `AssetFull` (0 методов)
- `Asset` (0 методов)
- `AssetCurrency` (0 методов)
- `AssetSecurity` (0 методов)
- `AssetShare` (0 методов)
- `AssetBond` (0 методов)
- `AssetStructuredProduct` (0 методов)
- `AssetEtf` (0 методов)
- `AssetClearingCertificate` (0 методов)
- `Brand` (0 методов)
- `AssetInstrument` (0 методов)
- `InstrumentLink` (0 методов)
- `GetFavoritesRequest` (0 методов)
- `GetFavoritesResponse` (0 методов)
- `FavoriteInstrument` (0 методов)
- `EditFavoritesRequest` (0 методов)
- `EditFavoritesRequestInstrument` (1 методов)
  - `__post_init__(self)`
- `EditFavoritesResponse` (0 методов)
- `CreateFavoriteGroupRequest` (0 методов)
- `CreateFavoriteGroupResponse` (0 методов)
- `DeleteFavoriteGroupRequest` (0 методов)
- `DeleteFavoriteGroupResponse` (0 методов)
- `GetFavoriteGroupsRequest` (0 методов)
- `GetFavoriteGroupsResponse` (0 методов)
- `GetCountriesRequest` (0 методов)
- `GetCountriesResponse` (0 методов)
- `IndicativesRequest` (0 методов)
- `IndicativesResponse` (0 методов)
- `IndicativeResponse` (0 методов)
- `IndexInstrument` (0 методов)
- `CountryResponse` (0 методов)
- `FindInstrumentRequest` (0 методов)
- `FindInstrumentResponse` (0 методов)
- `InstrumentShort` (0 методов)
- `GetBrandsRequest` (0 методов)
- `GetBrandRequest` (0 методов)
- `GetBrandsResponse` (0 методов)
- `GetAssetFundamentalsRequest` (0 методов)
- `GetAssetFundamentalsResponse` (0 методов)
- `GetAssetReportsRequest` (0 методов)
- `GetAssetReportsResponse` (0 методов)
- `GetConsensusForecastsRequest` (0 методов)
- `GetConsensusForecastsResponse` (0 методов)
- `GetForecastRequest` (0 методов)
- `GetForecastResponse` (0 методов)
- `RiskRatesRequest` (0 методов)
- `RiskRatesResponse` (0 методов)
- `TradingInterval` (0 методов)
- `GetInsiderDealsRequest` (0 методов)
- `GetInsiderDealsResponse` (0 методов)
- `DfasRequest` (0 методов)
- `DfaResponse` (0 методов)
- `DfasResponse` (0 методов)
- `InstrumentsService` (43 методов)
  - `trading_schedules(request)`
  - `bond_by(request)`
  - `bonds(request)`
  - `get_bond_coupons(request)`
  - `get_bond_events(request)`
  - `currency_by(request)`
  - `currencies(request)`
  - `etf_by(request)`
  - `etfs(request)`
  - `future_by(request)`
  - `futures(request)`
  - `option_by(request)`
  - `options(request)`
  - `options_by(request)`
  - `share_by(request)`
  - `shares(request)`
  - `dfa_by(request)`
  - `dfas(request)`
  - `indicatives(request)`
  - `get_accrued_interests(request)`
  - `get_futures_margin(request)`
  - `get_instrument_by(request)`
  - `get_dividends(request)`
  - `get_asset_by(request)`
  - `get_assets(request)`
  - `get_favorites(request)`
  - `edit_favorites(request)`
  - `create_favorite_group(request)`
  - `delete_favorite_group(request)`
  - `get_favorite_groups(request)`
  - `get_countries(request)`
  - `find_instrument(request)`
  - `get_brands(request)`
  - `get_brand_by(request)`
  - `get_asset_fundamentals(request)`
  - `get_asset_reports(request)`
  - `get_consensus_forecasts(request)`
  - `get_forecast_by(request)`
  - `get_risk_rates(request)`
  - `get_insider_deals(request)`
  - `structured_note_by(request)`
  - `structured_notes(request)`
  - `news(request)`
- `AsyncInstrumentsService` (43 методов)
  - `async trading_schedules(request)`
  - `async bond_by(request)`
  - `async bonds(request)`
  - `async get_bond_coupons(request)`
  - `async get_bond_events(request)`
  - `async currency_by(request)`
  - `async currencies(request)`
  - `async etf_by(request)`
  - `async etfs(request)`
  - `async future_by(request)`
  - `async futures(request)`
  - `async option_by(request)`
  - `async options(request)`
  - `async options_by(request)`
  - `async share_by(request)`
  - `async shares(request)`
  - `async dfa_by(request)`
  - `async dfas(request)`
  - `async indicatives(request)`
  - `async get_accrued_interests(request)`
  - `async get_futures_margin(request)`
  - `async get_instrument_by(request)`
  - `async get_dividends(request)`
  - `async get_asset_by(request)`
  - `async get_assets(request)`
  - `async get_favorites(request)`
  - `async edit_favorites(request)`
  - `async create_favorite_group(request)`
  - `async delete_favorite_group(request)`
  - `async get_favorite_groups(request)`
  - `async get_countries(request)`
  - `async find_instrument(request)`
  - `async get_brands(request)`
  - `async get_brand_by(request)`
  - `async get_asset_fundamentals(request)`
  - `async get_asset_reports(request)`
  - `async get_consensus_forecasts(request)`
  - `async get_forecast_by(request)`
  - `async get_risk_rates(request)`
  - `async get_insider_deals(request)`
  - `async structured_note_by(request)`
  - `async structured_notes(request)`
  - `async news(request)`
- `EventType` (0 методов)
- `BondEvent` (0 методов)
- `LogicPortfolio` (0 методов)
- `ObservationPrinciple` (0 методов)
- `YieldType` (0 методов)
- `BasicAsset` (0 методов)
- `Yield` (0 методов)
- `FavoriteGroup` (0 методов)
- `StatisticResponse` (0 методов)
- `AssetReportPeriodType` (0 методов)
- `GetAssetReportsEvent` (0 методов)
- `ConsensusForecastsItem` (0 методов)
- `TargetItem` (0 методов)
- `ConsensusItem` (0 методов)
- `RiskRateResult` (0 методов)
- `RiskRate` (0 методов)
- `TimeInterval` (0 методов)
- `TradeDirection` (0 методов)
- `InsiderDeal` (0 методов)
- `BasicAsset` (0 методов)
- `ForecastYield` (0 методов)

**Функции:**

- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `trading_schedules(request)`
- `bond_by(request)`
- `bonds(request)`
- `get_bond_coupons(request)`
- `get_bond_events(request)`
- `currency_by(request)`
- `currencies(request)`
- `etf_by(request)`
- `etfs(request)`
- `future_by(request)`
- `futures(request)`
- `option_by(request)`
- `options(request)`
- `options_by(request)`
- `share_by(request)`
- `shares(request)`
- `dfa_by(request)`
- `dfas(request)`
- `indicatives(request)`
- `get_accrued_interests(request)`
- `get_futures_margin(request)`
- `get_instrument_by(request)`
- `get_dividends(request)`
- `get_asset_by(request)`
- `get_assets(request)`
- `get_favorites(request)`
- `edit_favorites(request)`
- `create_favorite_group(request)`
- `delete_favorite_group(request)`
- `get_favorite_groups(request)`
- `get_countries(request)`
- `find_instrument(request)`
- `get_brands(request)`
- `get_brand_by(request)`
- `get_asset_fundamentals(request)`
- `get_asset_reports(request)`
- `get_consensus_forecasts(request)`
- `get_forecast_by(request)`
- `get_risk_rates(request)`
- `get_insider_deals(request)`
- `structured_note_by(request)`
- `structured_notes(request)`
- `news(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\instruments_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\instruments_pb2_grpc.py`

**Классы:**

- `InstrumentsServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `InstrumentsServiceServicer` (43 методов)
  - `TradingSchedules(request, context)`
    *TradingSchedules — расписания торговых площадок*
  - `BondBy(request, context)`
    *BondBy — получить облигацию по ее идентификатору*
  - `Bonds(request, context)`
    *Bonds — список облигаций*
  - `GetBondCoupons(request, context)`
    *GetBondCoupons — график выплат купонов по облигации*
  - `GetBondEvents(request, context)`
    *GetBondEvents — события по облигации*
  - `CurrencyBy(request, context)`
    *CurrencyBy — получить валюту по ее идентификатору*
  - `Currencies(request, context)`
    *Currencies — список валют*
  - `EtfBy(request, context)`
    *EtfBy — получить инвестиционный фонд по его идентификатору*
  - `Etfs(request, context)`
    *Etfs — список инвестиционных фондов*
  - `FutureBy(request, context)`
    *FutureBy — получить фьючерс по его идентификатору*
  - `Futures(request, context)`
    *Futures — список фьючерсов*
  - `OptionBy(request, context)`
    *OptionBy — получить опцион по его идентификатору*
  - `Options(request, context)`
    *Deprecated Options — список опционов*
  - `OptionsBy(request, context)`
    *OptionsBy — список опционов*
  - `ShareBy(request, context)`
    *ShareBy — получить акцию по ее идентификатору*
  - `Shares(request, context)`
    *Shares — список акций*
  - `DfaBy(request, context)`
    *DfaBy — получить цифровой актив по его идентификатору*
  - `Dfas(request, context)`
    *Dfas — список цифровых активов*
  - `Indicatives(request, context)`
    *Indicatives — индикативные инструменты — индексы, товары и д*
  - `GetAccruedInterests(request, context)`
    *GetAccruedInterests — накопленный купонный доход по облигаци*
  - `GetFuturesMargin(request, context)`
    *GetFuturesMargin — размера гарантийного обеспечения по фьюче*
  - `GetInstrumentBy(request, context)`
    *GetInstrumentBy — основная информация об инструменте*
  - `GetDividends(request, context)`
    *GetDividends — события выплаты дивидендов по инструменту*
  - `GetAssetBy(request, context)`
    *GetAssetBy — получить актив по его идентификатору*
  - `GetAssets(request, context)`
    *GetAssets — список активов*
  - `GetFavorites(request, context)`
    *GetFavorites — получить список избранных инструментов*
  - `EditFavorites(request, context)`
    *EditFavorites — отредактировать список избранных инструменто*
  - `CreateFavoriteGroup(request, context)`
    *CreateFavoriteGroup — создать новую группу избранных инструм*
  - `DeleteFavoriteGroup(request, context)`
    *DeleteFavoriteGroup — удалить группу избранных инструментов*
  - `GetFavoriteGroups(request, context)`
    *GetFavoriteGroups — список групп избранных инструментов*
  - `GetCountries(request, context)`
    *GetCountries — список стран*
  - `FindInstrument(request, context)`
    *FindInstrument — найти инструмент*
  - `GetBrands(request, context)`
    *GetBrands — список брендов*
  - `GetBrandBy(request, context)`
    *GetBrandBy — получить бренд по его идентификатору*
  - `GetAssetFundamentals(request, context)`
    *GetAssetFundamentals — фундаментальные показатели по активу*
  - `GetAssetReports(request, context)`
    *GetAssetReports — расписания выхода отчетностей эмитентов*
  - `GetConsensusForecasts(request, context)`
    *GetConsensusForecasts — мнения аналитиков по инструменту*
  - `GetForecastBy(request, context)`
    *GetForecastBy — прогнозы инвестдомов по инструменту*
  - `GetRiskRates(request, context)`
    *GetRiskRates — ставки риска по инструменту*
  - `GetInsiderDeals(request, context)`
    *GetInsiderDeals —  сделки инсайдеров по инструментам*
  - `StructuredNoteBy(request, context)`
    *StructuredNoteBy — получить структурную ноту по ее идентифик*
  - `StructuredNotes(request, context)`
    *StructuredNotes — список структурных нот*
  - `News(request, context)`
    *News — получение актуальных новостей*
- `InstrumentsService` (43 методов)
  - `TradingSchedules(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `BondBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Bonds(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetBondCoupons(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetBondEvents(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CurrencyBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Currencies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `EtfBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Etfs(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `FutureBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Futures(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `OptionBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Options(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `OptionsBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `ShareBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Shares(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `DfaBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Dfas(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `Indicatives(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetAccruedInterests(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetFuturesMargin(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetInstrumentBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetDividends(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetAssetBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetAssets(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `EditFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CreateFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `DeleteFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetFavoriteGroups(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetCountries(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `FindInstrument(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetBrands(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetBrandBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetAssetFundamentals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetAssetReports(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetConsensusForecasts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetForecastBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetRiskRates(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetInsiderDeals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `StructuredNoteBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `StructuredNotes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `News(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_InstrumentsServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `TradingSchedules(request, context)`
- `BondBy(request, context)`
- `Bonds(request, context)`
- `GetBondCoupons(request, context)`
- `GetBondEvents(request, context)`
- `CurrencyBy(request, context)`
- `Currencies(request, context)`
- `EtfBy(request, context)`
- `Etfs(request, context)`
- `FutureBy(request, context)`
- `Futures(request, context)`
- `OptionBy(request, context)`
- `Options(request, context)`
- `OptionsBy(request, context)`
- `ShareBy(request, context)`
- `Shares(request, context)`
- `DfaBy(request, context)`
- `Dfas(request, context)`
- `Indicatives(request, context)`
- `GetAccruedInterests(request, context)`
- `GetFuturesMargin(request, context)`
- `GetInstrumentBy(request, context)`
- `GetDividends(request, context)`
- `GetAssetBy(request, context)`
- `GetAssets(request, context)`
- `GetFavorites(request, context)`
- `EditFavorites(request, context)`
- `CreateFavoriteGroup(request, context)`
- `DeleteFavoriteGroup(request, context)`
- `GetFavoriteGroups(request, context)`
- `GetCountries(request, context)`
- `FindInstrument(request, context)`
- `GetBrands(request, context)`
- `GetBrandBy(request, context)`
- `GetAssetFundamentals(request, context)`
- `GetAssetReports(request, context)`
- `GetConsensusForecasts(request, context)`
- `GetForecastBy(request, context)`
- `GetRiskRates(request, context)`
- `GetInsiderDeals(request, context)`
- `StructuredNoteBy(request, context)`
- `StructuredNotes(request, context)`
- `News(request, context)`
- `TradingSchedules(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `BondBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Bonds(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetBondCoupons(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetBondEvents(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CurrencyBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Currencies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `EtfBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Etfs(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `FutureBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Futures(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OptionBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Options(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OptionsBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `ShareBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Shares(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `DfaBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Dfas(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `Indicatives(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetAccruedInterests(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetFuturesMargin(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetInstrumentBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetDividends(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetAssetBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetAssets(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `EditFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CreateFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `DeleteFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetFavoriteGroups(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetCountries(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `FindInstrument(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetBrands(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetBrandBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetAssetFundamentals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetAssetReports(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetConsensusForecasts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetForecastBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetRiskRates(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetInsiderDeals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `StructuredNoteBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `StructuredNotes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `News(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\marketdata.py`

**Классы:**

- `SubscriptionAction` (0 методов)
- `SubscriptionInterval` (0 методов)
- `SubscriptionStatus` (0 методов)
- `TradeSourceType` (0 методов)
- `TradeDirection` (0 методов)
- `CandleInterval` (0 методов)
- `CandleSource` (0 методов)
- `MarketValueType` (0 методов)
- `OrderBookType` (0 методов)
- `LastPriceType` (0 методов)
- `MarketDataRequest` (0 методов)
- `MarketDataServerSideStreamRequest` (0 методов)
- `MarketDataResponse` (0 методов)
- `SubscribeCandlesRequest` (0 методов)
- `CandleInstrument` (1 методов)
  - `__post_init__(self)`
- `SubscribeCandlesResponse` (0 методов)
- `CandleSubscription` (0 методов)
- `SubscribeOrderBookRequest` (0 методов)
- `OrderBookInstrument` (1 методов)
  - `__post_init__(self)`
- `SubscribeOrderBookResponse` (0 методов)
- `OrderBookSubscription` (0 методов)
- `SubscribeTradesRequest` (0 методов)
- `TradeInstrument` (1 методов)
  - `__post_init__(self)`
- `SubscribeTradesResponse` (0 методов)
- `TradeSubscription` (0 методов)
- `SubscribeInfoRequest` (0 методов)
- `InfoInstrument` (1 методов)
  - `__post_init__(self)`
- `SubscribeInfoResponse` (0 методов)
- `InfoSubscription` (0 методов)
- `SubscribeLastPriceRequest` (0 методов)
- `LastPriceInstrument` (1 методов)
  - `__post_init__(self)`
- `SubscribeLastPriceResponse` (0 методов)
- `LastPriceSubscription` (0 методов)
- `Candle` (0 методов)
- `OrderBook` (0 методов)
- `Order` (0 методов)
- `Trade` (0 методов)
- `TradingStatus` (0 методов)
- `GetCandlesRequest` (1 методов)
  - `__post_init__(self)`
- `GetCandlesResponse` (0 методов)
- `HistoricCandle` (0 методов)
- `GetLastPricesRequest` (1 методов)
  - `__post_init__(self)`
- `GetLastPricesResponse` (0 методов)
- `LastPrice` (0 методов)
- `OpenInterest` (0 методов)
- `GetOrderBookRequest` (1 методов)
  - `__post_init__(self)`
- `GetOrderBookResponse` (0 методов)
- `GetTradingStatusRequest` (1 методов)
  - `__post_init__(self)`
- `GetTradingStatusesRequest` (0 методов)
- `GetTradingStatusesResponse` (0 методов)
- `GetTradingStatusResponse` (0 методов)
- `GetLastTradesRequest` (1 методов)
  - `__post_init__(self)`
- `GetLastTradesResponse` (0 методов)
- `GetMySubscriptions` (0 методов)
- `GetClosePricesRequest` (0 методов)
- `InstrumentClosePriceRequest` (0 методов)
- `GetClosePricesResponse` (0 методов)
- `InstrumentClosePriceResponse` (0 методов)
- `GetTechAnalysisRequest` (0 методов)
- `GetTechAnalysisResponse` (0 методов)
- `GetMarketValuesRequest` (0 методов)
- `GetMarketValuesResponse` (0 методов)
- `MarketValueInstrument` (0 методов)
- `MarketValue` (0 методов)
- `MarketDataService` (9 методов)
  - `get_candles(request)`
  - `get_last_prices(request)`
  - `get_order_book(request)`
  - `get_trading_status(request)`
  - `get_trading_statuses(request)`
  - `get_last_trades(request)`
  - `get_close_prices(request)`
  - `get_tech_analysis(request)`
  - `get_market_values(request)`
- `AsyncMarketDataService` (9 методов)
  - `async get_candles(request)`
  - `async get_last_prices(request)`
  - `async get_order_book(request)`
  - `async get_trading_status(request)`
  - `async get_trading_statuses(request)`
  - `async get_last_trades(request)`
  - `async get_close_prices(request)`
  - `async get_tech_analysis(request)`
  - `async get_market_values(request)`
- `MarketDataStreamService` (2 методов)
  - `market_data_stream(requests)`
  - `market_data_server_side_stream(request)`
- `AsyncMarketDataStreamService` (2 методов)
  - `async market_data_stream(request_iterator)`
  - `async market_data_server_side_stream(request)`
- `CandleSource` (0 методов)
- `IndicatorInterval` (0 методов)
- `TypeOfPrice` (0 методов)
- `IndicatorType` (0 методов)
- `Smoothing` (0 методов)
- `Deviation` (0 методов)
- `TechAnalysisItem` (0 методов)

**Функции:**

- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `__post_init__()`
- `get_candles(request)`
- `get_last_prices(request)`
- `get_order_book(request)`
- `get_trading_status(request)`
- `get_trading_statuses(request)`
- `get_last_trades(request)`
- `get_close_prices(request)`
- `get_tech_analysis(request)`
- `get_market_values(request)`
- `market_data_stream(requests)`
- `market_data_server_side_stream(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\marketdata_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\marketdata_pb2_grpc.py`

**Классы:**

- `MarketDataServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `MarketDataServiceServicer` (9 методов)
  - `GetCandles(request, context)`
    *GetCandles — исторические свечи по инструменту*
  - `GetLastPrices(request, context)`
    *GetLastPrices — цены последних сделок по инструментам*
  - `GetOrderBook(request, context)`
    *GetOrderBook — стакан по инструменту*
  - `GetTradingStatus(request, context)`
    *GetTradingStatus — статус торгов по инструменту*
  - `GetTradingStatuses(request, context)`
    *GetTradingStatuses — статус торгов по инструментам*
  - `GetLastTrades(request, context)`
    *GetLastTrades — обезличенные сделки*
  - `GetClosePrices(request, context)`
    *GetClosePrices — цены закрытия торговой сессии по инструмент*
  - `GetTechAnalysis(request, context)`
    *GetTechAnalysis — технические индикаторы по инструменту*
  - `GetMarketValues(request, context)`
    *GetMarketValues — рыночные данные по инструментам*
- `MarketDataService` (9 методов)
  - `GetCandles(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetLastPrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetOrderBook(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetTradingStatus(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetTradingStatuses(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetLastTrades(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetClosePrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetTechAnalysis(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetMarketValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataStreamServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `MarketDataStreamServiceServicer` (2 методов)
  - `MarketDataStream(request_iterator, context)`
    *MarketDataStream — bidirectional стрим предоставления биржев*
  - `MarketDataServerSideStream(request, context)`
    *MarketDataServerSideStream — server-side стрим предоставлени*
- `MarketDataStreamService` (2 методов)
  - `MarketDataStream(request_iterator, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `MarketDataServerSideStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_MarketDataServiceServicer_to_server(servicer, server)`
- `add_MarketDataStreamServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `GetCandles(request, context)`
- `GetLastPrices(request, context)`
- `GetOrderBook(request, context)`
- `GetTradingStatus(request, context)`
- `GetTradingStatuses(request, context)`
- `GetLastTrades(request, context)`
- `GetClosePrices(request, context)`
- `GetTechAnalysis(request, context)`
- `GetMarketValues(request, context)`
- `GetCandles(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetLastPrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetOrderBook(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetTradingStatus(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetTradingStatuses(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetLastTrades(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetClosePrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetTechAnalysis(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetMarketValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `__init__(channel)`
- `MarketDataStream(request_iterator, context)`
- `MarketDataServerSideStream(request, context)`
- `MarketDataStream(request_iterator, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataServerSideStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\operations.py`

**Классы:**

- `OperationState` (0 методов)
- `OperationType` (0 методов)
- `PortfolioSubscriptionStatus` (0 методов)
- `PositionsAccountSubscriptionStatus` (0 методов)
- `OperationsAccountSubscriptionStatus` (0 методов)
- `OperationsRequest` (0 методов)
- `OperationsResponse` (0 методов)
- `Operation` (0 методов)
- `OperationTrade` (0 методов)
- `PortfolioRequest` (0 методов)
- `PortfolioResponse` (0 методов)
- `PositionsRequest` (0 методов)
- `PositionsResponse` (0 методов)
- `WithdrawLimitsRequest` (0 методов)
- `WithdrawLimitsResponse` (0 методов)
- `PortfolioPosition` (1 методов)
  - `__post_init__(self)`
- `VirtualPortfolioPosition` (0 методов)
- `PositionsSecurities` (0 методов)
- `PositionsFutures` (0 методов)
- `PositionsOptions` (0 методов)
- `BrokerReportRequest` (0 методов)
- `BrokerReportResponse` (0 методов)
- `GenerateBrokerReportRequest` (0 методов)
- `GenerateBrokerReportResponse` (0 методов)
- `GetBrokerReportRequest` (0 методов)
- `GetBrokerReportResponse` (0 методов)
- `BrokerReport` (0 методов)
- `GetDividendsForeignIssuerRequest` (0 методов)
- `GetDividendsForeignIssuerResponse` (0 методов)
- `GenerateDividendsForeignIssuerReportRequest` (0 методов)
- `GetDividendsForeignIssuerReportRequest` (0 методов)
- `GenerateDividendsForeignIssuerReportResponse` (0 методов)
- `GetDividendsForeignIssuerReportResponse` (0 методов)
- `DividendsForeignIssuerReport` (0 методов)
- `PortfolioStreamRequest` (0 методов)
- `PortfolioStreamResponse` (0 методов)
- `PortfolioSubscriptionResult` (0 методов)
- `AccountSubscriptionStatus` (0 методов)
- `GetOperationsByCursorRequest` (0 методов)
- `GetOperationsByCursorResponse` (0 методов)
- `OperationItem` (0 методов)
- `OperationItemTrades` (0 методов)
- `OperationItemTrade` (0 методов)
- `PositionsStreamRequest` (0 методов)
- `PositionsStreamResponse` (0 методов)
- `PositionsSubscriptionResult` (0 методов)
- `PositionsSubscriptionStatus` (0 методов)
- `PositionData` (0 методов)
- `PositionsMoney` (0 методов)
- `ChildOperationItem` (0 методов)
- `OperationsStreamRequest` (0 методов)
- `OperationsStreamResponse` (0 методов)
- `OperationsSubscriptionResult` (0 методов)
- `OperationData` (0 методов)
- `OperationsService` (7 методов)
  - `get_operations(request)`
  - `get_portfolio(request)`
  - `get_positions(request)`
  - `get_withdraw_limits(request)`
  - `get_broker_report(request)`
  - `get_dividends_foreign_issuer(request)`
  - `get_operations_by_cursor(request)`
- `AsyncOperationsService` (7 методов)
  - `async get_operations(request)`
  - `async get_portfolio(request)`
  - `async get_positions(request)`
  - `async get_withdraw_limits(request)`
  - `async get_broker_report(request)`
  - `async get_dividends_foreign_issuer(request)`
  - `async get_operations_by_cursor(request)`
- `OperationsStreamService` (3 методов)
  - `portfolio_stream(request)`
  - `positions_stream(request)`
  - `operations_stream(request)`
- `AsyncOperationsStreamService` (3 методов)
  - `async portfolio_stream(request)`
  - `async positions_stream(request)`
  - `async operations_stream(request)`
- `CurrencyRequest` (0 методов)

**Функции:**

- `__post_init__()`
- `get_operations(request)`
- `get_portfolio(request)`
- `get_positions(request)`
- `get_withdraw_limits(request)`
- `get_broker_report(request)`
- `get_dividends_foreign_issuer(request)`
- `get_operations_by_cursor(request)`
- `portfolio_stream(request)`
- `positions_stream(request)`
- `operations_stream(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\operations_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\operations_pb2_grpc.py`

**Классы:**

- `OperationsServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `OperationsServiceServicer` (7 методов)
  - `GetOperations(request, context)`
    *Deprecated GetOperations — список операций по счету*
  - `GetPortfolio(request, context)`
    *GetPortfolio — портфель по счету*
  - `GetPositions(request, context)`
    *GetPositions — список позиций по счету*
  - `GetWithdrawLimits(request, context)`
    *GetWithdrawLimits — доступный остаток для вывода средств*
  - `GetBrokerReport(request, context)`
    *GetBrokerReport — брокерский отчет.*
  - `GetDividendsForeignIssuer(request, context)`
    *GetDividendsForeignIssuer — отчет «Справка о доходах за пред*
  - `GetOperationsByCursor(request, context)`
    *GetOperationsByCursor — список операций по счету с пагинацие*
- `OperationsService` (7 методов)
  - `GetOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetBrokerReport(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetDividendsForeignIssuer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsStreamServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `OperationsStreamServiceServicer` (3 методов)
  - `PortfolioStream(request, context)`
    *PortfolioStream — стрим обновлений портфеля*
  - `PositionsStream(request, context)`
    *PositionsStream — стрим обновлений информации по изменению п*
  - `OperationsStream(request, context)`
    *OperationsStream — стрим обновлений операций*
- `OperationsStreamService` (3 методов)
  - `PortfolioStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `PositionsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `OperationsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_OperationsServiceServicer_to_server(servicer, server)`
- `add_OperationsStreamServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `GetOperations(request, context)`
- `GetPortfolio(request, context)`
- `GetPositions(request, context)`
- `GetWithdrawLimits(request, context)`
- `GetBrokerReport(request, context)`
- `GetDividendsForeignIssuer(request, context)`
- `GetOperationsByCursor(request, context)`
- `GetOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetBrokerReport(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetDividendsForeignIssuer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `__init__(channel)`
- `PortfolioStream(request, context)`
- `PositionsStream(request, context)`
- `OperationsStream(request, context)`
- `PortfolioStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `PositionsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\orders.py`

**Классы:**

- `OrderDirection` (0 методов)
- `OrderType` (0 методов)
- `OrderExecutionReportStatus` (0 методов)
- `TimeInForceType` (0 методов)
- `OrderIdType` (0 методов)
- `TradesStreamRequest` (0 методов)
- `TradesStreamResponse` (0 методов)
- `OrderTrades` (0 методов)
- `OrderTrade` (0 методов)
- `PostOrderRequest` (1 методов)
  - `__post_init__(self)`
- `PostOrderResponse` (0 методов)
- `PostOrderAsyncRequest` (0 методов)
- `PostOrderAsyncResponse` (0 методов)
- `CancelOrderRequest` (0 методов)
- `CancelOrderResponse` (0 методов)
- `GetOrderStateRequest` (0 методов)
- `GetOrdersRequest` (0 методов)
- `GetOrdersResponse` (0 методов)
- `OrderState` (0 методов)
- `OrderStage` (0 методов)
- `ReplaceOrderRequest` (0 методов)
- `GetMaxLotsRequest` (0 методов)
- `GetMaxLotsResponse` (0 методов)
- `GetOrderPriceRequest` (0 методов)
- `GetOrderPriceResponse` (0 методов)
- `OrderStateStreamRequest` (0 методов)
- `SubscriptionResponse` (0 методов)
- `OrderStateStreamResponse` (0 методов)
- `OrdersStreamService` (2 методов)
  - `trades_stream(request)`
  - `order_state_stream(request)`
- `AsyncOrdersStreamService` (2 методов)
  - `async trades_stream(request)`
  - `async order_state_stream(request)`
- `OrdersService` (8 методов)
  - `post_order(request)`
  - `post_order_async(request)`
  - `cancel_order(request)`
  - `get_order_state(request)`
  - `get_orders(request)`
  - `replace_order(request)`
  - `get_max_lots(request)`
  - `get_order_price(request)`
- `AsyncOrdersService` (8 методов)
  - `async post_order(request)`
  - `async post_order_async(request)`
  - `async cancel_order(request)`
  - `async get_order_state(request)`
  - `async get_orders(request)`
  - `async replace_order(request)`
  - `async get_max_lots(request)`
  - `async get_order_price(request)`
- `GetOrdersRequestFilters` (0 методов)
- `BuyLimitsView` (0 методов)
- `SellLimitsView` (0 методов)
- `ExtraBond` (0 методов)
- `ExtraFuture` (0 методов)
- `MarkerType` (0 методов)
- `StatusCauseInfo` (0 методов)
- `OrderState` (0 методов)
- `StopOrderState` (0 методов)

**Функции:**

- `__post_init__()`
- `trades_stream(request)`
- `order_state_stream(request)`
- `post_order(request)`
- `post_order_async(request)`
- `cancel_order(request)`
- `get_order_state(request)`
- `get_orders(request)`
- `replace_order(request)`
- `get_max_lots(request)`
- `get_order_price(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\orders_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\orders_pb2_grpc.py`

**Классы:**

- `OrdersStreamServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `OrdersStreamServiceServicer` (2 методов)
  - `TradesStream(request, context)`
    *TradesStream — стрим сделок пользователя*
  - `OrderStateStream(request, context)`
    *OrderStateStream — стрим поручений пользователя*
- `OrdersStreamService` (2 методов)
  - `TradesStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `OrderStateStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `OrdersServiceServicer` (8 методов)
  - `PostOrder(request, context)`
    *PostOrder — выставить заявку*
  - `PostOrderAsync(request, context)`
    *PostOrderAsync — выставить заявку асинхронным методом*
  - `CancelOrder(request, context)`
    *CancelOrder — отменить заявку*
  - `GetOrderState(request, context)`
    *GetOrderState — получить статус торгового поручения*
  - `GetOrders(request, context)`
    *GetOrders — получить список активных заявок по счету*
  - `ReplaceOrder(request, context)`
    *ReplaceOrder — изменить выставленную заявку*
  - `GetMaxLots(request, context)`
    *GetMaxLots — расчет количества доступных для покупки/продажи*
  - `GetOrderPrice(request, context)`
    *GetOrderPrice — получить предварительную стоимость для лимит*
- `OrdersService` (8 методов)
  - `PostOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `PostOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CancelOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `ReplaceOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_OrdersStreamServiceServicer_to_server(servicer, server)`
- `add_OrdersServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `TradesStream(request, context)`
- `OrderStateStream(request, context)`
- `TradesStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrderStateStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `__init__(channel)`
- `PostOrder(request, context)`
- `PostOrderAsync(request, context)`
- `CancelOrder(request, context)`
- `GetOrderState(request, context)`
- `GetOrders(request, context)`
- `ReplaceOrder(request, context)`
- `GetMaxLots(request, context)`
- `GetOrderPrice(request, context)`
- `PostOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `PostOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CancelOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `ReplaceOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\sandbox.py`

**Классы:**

- `OpenSandboxAccountRequest` (0 методов)
- `OpenSandboxAccountResponse` (0 методов)
- `CloseSandboxAccountRequest` (0 методов)
- `CloseSandboxAccountResponse` (0 методов)
- `SandboxPayInRequest` (0 методов)
- `SandboxPayInResponse` (0 методов)
- `SandboxService` (20 методов)
  - `open_sandbox_account(request)`
  - `get_sandbox_accounts(request)`
  - `close_sandbox_account(request)`
  - `post_sandbox_order(request)`
  - `post_sandbox_order_async(request)`
  - `replace_sandbox_order(request)`
  - `get_sandbox_orders(request)`
  - `cancel_sandbox_order(request)`
  - `get_sandbox_order_state(request)`
  - `get_sandbox_order_price(request)`
  - `get_sandbox_positions(request)`
  - `get_sandbox_operations(request)`
  - `get_sandbox_operations_by_cursor(request)`
  - `get_sandbox_portfolio(request)`
  - `sandbox_pay_in(request)`
  - `get_sandbox_withdraw_limits(request)`
  - `get_sandbox_max_lots(request)`
  - `post_sandbox_stop_order(request)`
  - `get_sandbox_stop_orders(request)`
  - `cancel_sandbox_stop_order(request)`
- `AsyncSandboxService` (20 методов)
  - `async open_sandbox_account(request)`
  - `async get_sandbox_accounts(request)`
  - `async close_sandbox_account(request)`
  - `async post_sandbox_order(request)`
  - `async post_sandbox_order_async(request)`
  - `async replace_sandbox_order(request)`
  - `async get_sandbox_orders(request)`
  - `async cancel_sandbox_order(request)`
  - `async get_sandbox_order_state(request)`
  - `async get_sandbox_order_price(request)`
  - `async get_sandbox_positions(request)`
  - `async get_sandbox_operations(request)`
  - `async get_sandbox_operations_by_cursor(request)`
  - `async get_sandbox_portfolio(request)`
  - `async sandbox_pay_in(request)`
  - `async get_sandbox_withdraw_limits(request)`
  - `async get_sandbox_max_lots(request)`
  - `async post_sandbox_stop_order(request)`
  - `async get_sandbox_stop_orders(request)`
  - `async cancel_sandbox_stop_order(request)`

**Функции:**

- `open_sandbox_account(request)`
- `get_sandbox_accounts(request)`
- `close_sandbox_account(request)`
- `post_sandbox_order(request)`
- `post_sandbox_order_async(request)`
- `replace_sandbox_order(request)`
- `get_sandbox_orders(request)`
- `cancel_sandbox_order(request)`
- `get_sandbox_order_state(request)`
- `get_sandbox_order_price(request)`
- `get_sandbox_positions(request)`
- `get_sandbox_operations(request)`
- `get_sandbox_operations_by_cursor(request)`
- `get_sandbox_portfolio(request)`
- `sandbox_pay_in(request)`
- `get_sandbox_withdraw_limits(request)`
- `get_sandbox_max_lots(request)`
- `post_sandbox_stop_order(request)`
- `get_sandbox_stop_orders(request)`
- `cancel_sandbox_stop_order(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\sandbox_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\sandbox_pb2_grpc.py`

**Классы:**

- `SandboxServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `SandboxServiceServicer` (20 методов)
  - `OpenSandboxAccount(request, context)`
    *OpenSandboxAccount — зарегистрировать счет*
  - `GetSandboxAccounts(request, context)`
    *GetSandboxAccounts — счета пользователя*
  - `CloseSandboxAccount(request, context)`
    *CloseSandboxAccount — закрыть счет*
  - `PostSandboxOrder(request, context)`
    *PostSandboxOrder — выставить заявку*
  - `PostSandboxOrderAsync(request, context)`
    *PostSandboxOrderAsync — выставить заявку асинхронным методом*
  - `ReplaceSandboxOrder(request, context)`
    *ReplaceSandboxOrder — изменить выставленную заявку*
  - `GetSandboxOrders(request, context)`
    *GetSandboxOrders — получить список активных заявок по счету*
  - `CancelSandboxOrder(request, context)`
    *CancelSandboxOrder — отменить заявку*
  - `GetSandboxOrderState(request, context)`
    *GetSandboxOrderState — получить статус торгового поручения*
  - `GetSandboxOrderPrice(request, context)`
    *GetSandboxOrderPrice — получить предварительную стоимость дл*
  - `GetSandboxPositions(request, context)`
    *GetSandboxPositions — список позиций по счету*
  - `GetSandboxOperations(request, context)`
    *GetSandboxOperations — список операций по счету*
  - `GetSandboxOperationsByCursor(request, context)`
    *GetSandboxOperationsByCursor — список операций по счету с па*
  - `GetSandboxPortfolio(request, context)`
    *GetSandboxPortfolio — портфель по счету*
  - `SandboxPayIn(request, context)`
    *SandboxPayIn — пополнить счет.*
  - `GetSandboxWithdrawLimits(request, context)`
    *GetSandboxWithdrawLimits — доступный остаток для вывода сред*
  - `GetSandboxMaxLots(request, context)`
    *GetSandboxMaxLots — расчет количества доступных для покупки/*
  - `PostSandboxStopOrder(request, context)`
    *PostSandboxStopOrder — выставить стоп-заявку*
  - `GetSandboxStopOrders(request, context)`
    *GetSandboxStopOrders — получить список активных стоп-заявок *
  - `CancelSandboxStopOrder(request, context)`
    *CancelSandboxStopOrder — отменить стоп-заявку*
- `SandboxService` (20 методов)
  - `OpenSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CloseSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `PostSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `PostSandboxOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `ReplaceSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CancelSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `SandboxPayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `PostSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSandboxStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CancelSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_SandboxServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `OpenSandboxAccount(request, context)`
- `GetSandboxAccounts(request, context)`
- `CloseSandboxAccount(request, context)`
- `PostSandboxOrder(request, context)`
- `PostSandboxOrderAsync(request, context)`
- `ReplaceSandboxOrder(request, context)`
- `GetSandboxOrders(request, context)`
- `CancelSandboxOrder(request, context)`
- `GetSandboxOrderState(request, context)`
- `GetSandboxOrderPrice(request, context)`
- `GetSandboxPositions(request, context)`
- `GetSandboxOperations(request, context)`
- `GetSandboxOperationsByCursor(request, context)`
- `GetSandboxPortfolio(request, context)`
- `SandboxPayIn(request, context)`
- `GetSandboxWithdrawLimits(request, context)`
- `GetSandboxMaxLots(request, context)`
- `PostSandboxStopOrder(request, context)`
- `GetSandboxStopOrders(request, context)`
- `CancelSandboxStopOrder(request, context)`
- `OpenSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CloseSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `PostSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `PostSandboxOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `ReplaceSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CancelSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxPayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `PostSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSandboxStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CancelSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\schemas.py`

**Функции:**

- `_get_all_classes()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\signals.py`

**Классы:**

- `StrategyType` (0 методов)
- `SignalDirection` (0 методов)
- `SignalState` (0 методов)
- `GetStrategiesRequest` (0 методов)
- `GetStrategiesResponse` (0 методов)
- `Strategy` (0 методов)
- `GetSignalsRequest` (0 методов)
- `GetSignalsResponse` (0 методов)
- `Signal` (0 методов)
- `SignalService` (2 методов)
  - `get_strategies(request)`
  - `get_signals(request)`
- `AsyncSignalService` (2 методов)
  - `async get_strategies(request)`
  - `async get_signals(request)`

**Функции:**

- `get_strategies(request)`
- `get_signals(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\signals_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\signals_pb2_grpc.py`

**Классы:**

- `SignalServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `SignalServiceServicer` (2 методов)
  - `GetStrategies(request, context)`
    *GetStrategies — стратегии*
  - `GetSignals(request, context)`
    *GetSignals — сигналы*
- `SignalService` (2 методов)
  - `GetStrategies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetSignals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_SignalServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `GetStrategies(request, context)`
- `GetSignals(request, context)`
- `GetStrategies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetSignals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\stoporders.py`

**Классы:**

- `StopOrderDirection` (0 методов)
- `StopOrderExpirationType` (0 методов)
- `StopOrderType` (0 методов)
- `StopOrderStatusOption` (0 методов)
- `ExchangeOrderType` (0 методов)
- `TakeProfitType` (0 методов)
- `TrailingValueType` (0 методов)
- `TrailingStopStatus` (0 методов)
- `PostStopOrderRequest` (1 методов)
  - `__post_init__(self)`
- `PostStopOrderResponse` (0 методов)
- `GetStopOrdersRequest` (0 методов)
- `GetStopOrdersResponse` (0 методов)
- `CancelStopOrderRequest` (0 методов)
- `CancelStopOrderResponse` (0 методов)
- `StopOrder` (0 методов)
- `StopOrdersService` (3 методов)
  - `post_stop_order(request)`
  - `get_stop_orders(request)`
  - `cancel_stop_order(request)`
- `AsyncStopOrdersService` (3 методов)
  - `async post_stop_order(request)`
  - `async get_stop_orders(request)`
  - `async cancel_stop_order(request)`
- `TrailingData` (0 методов)
- `TrailingData` (0 методов)

**Функции:**

- `__post_init__()`
- `post_stop_order(request)`
- `get_stop_orders(request)`
- `cancel_stop_order(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\stoporders_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\stoporders_pb2_grpc.py`

**Классы:**

- `StopOrdersServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `StopOrdersServiceServicer` (3 методов)
  - `PostStopOrder(request, context)`
    *PostStopOrder — выставить стоп-заявку*
  - `GetStopOrders(request, context)`
    *GetStopOrders — получить список стоп-заявок по счету*
  - `CancelStopOrder(request, context)`
    *CancelStopOrder — отменить стоп-заявку*
- `StopOrdersService` (3 методов)
  - `PostStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CancelStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_StopOrdersServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `PostStopOrder(request, context)`
- `GetStopOrders(request, context)`
- `CancelStopOrder(request, context)`
- `PostStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CancelStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\users.py`

**Классы:**

- `AccountType` (0 методов)
- `AccountStatus` (0 методов)
- `AccessLevel` (0 методов)
- `AccountValue` (0 методов)
- `GetAccountsRequest` (0 методов)
- `GetAccountsResponse` (0 методов)
- `Account` (0 методов)
- `GetMarginAttributesRequest` (0 методов)
- `GetMarginAttributesResponse` (0 методов)
- `GetUserTariffRequest` (0 методов)
- `GetUserTariffResponse` (0 методов)
- `UnaryLimit` (0 методов)
- `StreamLimit` (0 методов)
- `GetInfoRequest` (0 методов)
- `GetInfoResponse` (0 методов)
- `GetBankAccountsRequest` (0 методов)
- `GetBankAccountsResponse` (0 методов)
- `BankAccount` (0 методов)
- `CurrencyTransferRequest` (0 методов)
- `CurrencyTransferResponse` (0 методов)
- `PayInRequest` (0 методов)
- `PayInResponse` (0 методов)
- `GetAccountValuesRequest` (0 методов)
- `GetAccountValuesResponse` (0 методов)
- `AccountValuesWithParameters` (0 методов)
- `InstrumentParameter` (0 методов)
- `UsersService` (8 методов)
  - `get_accounts(request)`
  - `get_margin_attributes(request)`
  - `get_user_tariff(request)`
  - `get_info(request)`
  - `get_bank_accounts(request)`
  - `currency_transfer(request)`
  - `pay_in(request)`
  - `get_account_values(request)`
- `AsyncUsersService` (8 методов)
  - `async get_accounts(request)`
  - `async get_margin_attributes(request)`
  - `async get_user_tariff(request)`
  - `async get_info(request)`
  - `async get_bank_accounts(request)`
  - `async currency_transfer(request)`
  - `async pay_in(request)`
  - `async get_account_values(request)`

**Функции:**

- `get_accounts(request)`
- `get_margin_attributes(request)`
- `get_user_tariff(request)`
- `get_info(request)`
- `get_bank_accounts(request)`
- `currency_transfer(request)`
- `pay_in(request)`
- `get_account_values(request)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\users_pb2.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\users_pb2_grpc.py`

**Классы:**

- `UsersServiceStub` (1 методов)
  - `__init__(channel)`
    *Constructor.*
- `UsersServiceServicer` (8 методов)
  - `GetAccounts(request, context)`
    *GetAccounts — счета пользователя*
  - `GetMarginAttributes(request, context)`
    *GetMarginAttributes — маржинальные показатели по счeту*
  - `GetUserTariff(request, context)`
    *GetUserTariff — тариф пользователя*
  - `GetInfo(request, context)`
    *GetInfo — информация о пользователе*
  - `GetBankAccounts(request, context)`
    *GetBankAccounts — банковские счета пользователя*
  - `CurrencyTransfer(request, context)`
    *CurrencyTransfer — перевод денежных средств между счетами*
  - `PayIn(request, context)`
    *PayIn — пополнение брокерского счета*
  - `GetAccountValues(request, context)`
    *GetAccountValues — дополнительные показатели счетов*
- `UsersService` (8 методов)
  - `GetAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetMarginAttributes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetUserTariff(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetInfo(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetBankAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `CurrencyTransfer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `PayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
  - `GetAccountValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

**Функции:**

- `add_UsersServiceServicer_to_server(servicer, server)`
- `__init__(channel)`
- `GetAccounts(request, context)`
- `GetMarginAttributes(request, context)`
- `GetUserTariff(request, context)`
- `GetInfo(request, context)`
- `GetBankAccounts(request, context)`
- `CurrencyTransfer(request, context)`
- `PayIn(request, context)`
- `GetAccountValues(request, context)`
- `GetAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetMarginAttributes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetUserTariff(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetInfo(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetBankAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `CurrencyTransfer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `PayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `GetAccountValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\utils\clients.py`

**Классы:**

- `Client` (3 методов)
  - `__init__(token)`
  - `__enter__(self)`
  - `__exit__(exc_type, exc_val, exc_tb)`
- `SandboxClient` (1 методов)
  - `__init__(token)`
- `AsyncClient` (3 методов)
  - `__init__(token)`
  - `async __aenter__(self)`
  - `async __aexit__(exc_type, exc_val, exc_tb)`
- `AsyncSandboxClient` (1 методов)
  - `__init__(token)`

**Функции:**

- `__init__(token)`
- `__enter__()`
- `__exit__(exc_type, exc_val, exc_tb)`
- `__init__(token)`
- `__init__(token)`
- `__init__(token)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\grpc\utils\grpc_services.py`

**Классы:**

- `Services` (5 методов)
  - `__init__(channel, token, sandbox_token, app_name, instrument_methods_to_cache, warmup_cache_methods)`
  - `create_market_data_stream(self)`
  - `cancel_all_orders(account_id)`
  - `get_all_candles(self)`
  - `warmup_instruments_cache(self)`
- `AsyncServices` (5 методов)
  - `__init__(channel, token, sandbox_token, app_name, instrument_methods_to_cache, warmup_cache_methods)`
  - `create_market_data_stream(self)`
  - `async cancel_all_orders(account_id)`
  - `async get_all_candles(self)`
  - `async warmup_instruments_cache(self)`
- `Quotation` (10 методов)
  - `__init__(units, nano)`
  - `__add__(other)`
  - `__sub__(other)`
  - `__hash__(self)`
  - `__eq__(other)`
  - `__lt__(other)`
  - `__le__(other)`
  - `__gt__(other)`
  - `__ge__(other)`
  - `__abs__(self)`

**Функции:**

- `init_instruments_cache(instruments_service, method_names, warmup_cache_methods)`
- `__init__(channel, token, sandbox_token, app_name, instrument_methods_to_cache, warmup_cache_methods)`
- `create_market_data_stream()`
- `cancel_all_orders(account_id)`
- `get_all_candles()`
- `warmup_instruments_cache()`
- `__init__(channel, token, sandbox_token, app_name, instrument_methods_to_cache, warmup_cache_methods)`
- `create_market_data_stream()`
- `__init__(units, nano)`
- `__add__(other)`
- `__sub__(other)`
- `__hash__()`
- `__eq__(other)`
- `__lt__(other)`
- `__le__(other)`
- `__gt__(other)`
- `__ge__(other)`
- `__abs__()`
- `make_candle_fields_tuple(candle)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\logging.py`

**Функции:**

- `get_current_tracking_id()`
- `log_request(tracking_id, name)`
- `log_error(tracking_id, name, text)`
- `get_tracking_id_from_call(call)`
- `get_metadata_from_call(call)`
- `get_metadata_from_aio_error(err)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\market_data_stream\async_market_data_stream_manager.py`

**Классы:**

- `AsyncMarketDataStreamManager` (10 методов)
  - `__init__(market_data_stream)`
  - `subscribe(market_data_request)`
  - `unsubscribe(market_data_request)`
  - `stop(self)`
  - `async _get_request_generator(self)`
  - `_enqueue_resubscribe_requests(self)`
  - `__aiter__(self)`
  - `_open_new_stream(self)`
  - `__anext__(self)`
  - `async _next_impl(self)`

**Функции:**

- `__init__(market_data_stream)`
- `subscribe(market_data_request)`
- `unsubscribe(market_data_request)`
- `stop()`
- `_enqueue_resubscribe_requests()`
- `__aiter__()`
- `_open_new_stream()`
- `__anext__()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\market_data_stream\market_data_stream_interface.py`

**Классы:**

- `BaseMarketDataStreamManager` (11 методов)
  - `__init__(self)`
  - `candles(self)`
  - `order_book(self)`
  - `trades(self)`
  - `info(self)`
  - `last_price(self)`
  - `_update_state_from_request(request, subscribe)`
  - `_update_list(request, subscribe, subscribe_field, active_field)`
  - `subscribe(market_data_request)`
  - `unsubscribe(market_data_request)`
  - `stop(self)`

**Функции:**

- `__init__()`
- `candles()`
- `order_book()`
- `trades()`
- `info()`
- `last_price()`
- `_update_state_from_request(request, subscribe)`
- `_update_list(request, subscribe, subscribe_field, active_field)`
- `subscribe(market_data_request)`
- `unsubscribe(market_data_request)`
- `stop()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\market_data_stream\market_data_stream_manager.py`

**Классы:**

- `MarketDataStreamManager` (9 методов)
  - `__init__(market_data_stream_service)`
  - `subscribe(market_data_request)`
  - `unsubscribe(market_data_request)`
  - `stop(self)`
  - `_get_request_generator(self)`
  - `_enqueue_resubscribe_requests(self)`
  - `__iter__(self)`
  - `_open_new_stream(self)`
  - `__next__(self)`

**Функции:**

- `__init__(market_data_stream_service)`
- `subscribe(market_data_request)`
- `unsubscribe(market_data_request)`
- `stop()`
- `_get_request_generator()`
- `_enqueue_resubscribe_requests()`
- `__iter__()`
- `_open_new_stream()`
- `__next__()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\market_data_stream\stream_managers.py`

**Классы:**

- `BaseStreamManager` (4 методов)
  - `__init__(parent_manager)`
  - `_get_request(subscription_action, instruments)`
  - `subscribe(instruments)`
  - `unsubscribe(instruments)`
- `CandlesStreamManager` (3 методов)
  - `__init__(parent_manager, waiting_close)`
  - `_get_request(subscription_action, instruments)`
  - `waiting_close(enabled)`
    *Добавить флаг ожидания завершения интервала минутной свечи.*
- `OrderBookStreamManager` (2 методов)
  - `__init__(parent_manager)`
  - `_get_request(subscription_action, instruments)`
- `TradesStreamManager` (2 методов)
  - `__init__(parent_manager)`
  - `_get_request(subscription_action, instruments)`
- `InfoStreamManager` (2 методов)
  - `__init__(parent_manager)`
  - `_get_request(subscription_action, instruments)`
- `LastPriceStreamManager` (2 методов)
  - `__init__(parent_manager)`
  - `_get_request(subscription_action, instruments)`

**Функции:**

- `__init__(parent_manager)`
- `_get_request(subscription_action, instruments)`
- `subscribe(instruments)`
- `unsubscribe(instruments)`
- `__init__(parent_manager, waiting_close)`
- `_get_request(subscription_action, instruments)`
- `waiting_close(enabled)`
- `__init__(parent_manager)`
- `_get_request(subscription_action, instruments)`
- `__init__(parent_manager)`
- `_get_request(subscription_action, instruments)`
- `__init__(parent_manager)`
- `_get_request(subscription_action, instruments)`
- `__init__(parent_manager)`
- `_get_request(subscription_action, instruments)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\market_data_stream\typevars.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\metadata.py`

**Функции:**

- `get_metadata(token, app_name)`

### ❌ `trading_bot\libs\invest-python-sdk\t_tech\invest\mock_services.py`

*Ошибка импорта: No module named 'pytest_freezegun'*


**Классы:**

- `MockedServices` (10 методов)
  - `__init__(channel, token, settings, frozen_datetime, real_market_data_test_from, real_market_data_test_start, real_market_data_test_end, balance)`
  - `_mocked_orders_post_order(self)`
  - `_portfolio_response(self)`
  - `_mocked_operations_get_portfolio(self)`
  - `_mocked_market_data_stream(self)`
  - `_real_market_data(self)`
  - `_initial_candles(self)`
  - `_after_start_candles(self)`
  - `_mocked_market_data_get_candles(self)`
  - `_mocked_users_get_margin_attributes(self)`
- `MockedSandboxServices` (8 методов)
  - `__init__(channel, token, balance)`
  - `_pay_in(amount)`
  - `_open_account(self)`
  - `__del__(self)`
  - `_close_account(self)`
  - `_mocked_orders_post_order(self)`
  - `_mocked_operations_get_portfolio(self)`
  - `_mocked_users_get_margin_attributes(self)`

**Функции:**

- `MockedClient(token)`
- `MockedSandboxClient(token)`
- `__init__(channel, token, settings, frozen_datetime, real_market_data_test_from, real_market_data_test_start, real_market_data_test_end, balance)`
- `_mocked_orders_post_order()`
- `_portfolio_response()`
- `_mocked_operations_get_portfolio()`
- `_mocked_market_data_stream()`
- `_real_market_data()`
- `_initial_candles()`
- `_after_start_candles()`
- `_mocked_market_data_get_candles()`
- `_mocked_users_get_margin_attributes()`
- `__init__(channel, token, balance)`
- `_pay_in(amount)`
- `_open_account()`
- `__del__()`
- `_close_account()`
- `_mocked_orders_post_order()`
- `_mocked_operations_get_portfolio()`
- `_mocked_users_get_margin_attributes()`
- `_post_order()`
- `_get_portfolio()`
- `_market_data_stream()`
- `_get_candles()`
- `_get_margin_attributes()`
- `_post_order()`
- `_get_sandbox_portfolio()`
- `_get_margin_attributes()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\aio\client.py`

**Классы:**

- `AsyncRetryingClient` (1 методов)
  - `__init__(token, settings)`

**Функции:**

- `__init__(token, settings)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\aio\grpc_interceptor.py`

**Классы:**

- `AsyncRetryClientInterceptor` (3 методов)
  - `__init__(retry_manager)`
  - `async _intercept_with_retry(continuation, client_call_details, request)`
  - `async intercept_unary_unary(continuation, client_call_details, request)`

**Функции:**

- `__init__(retry_manager)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\aio\retry_manager.py`

**Классы:**

- `AsyncRetryManager` (2 методов)
  - `async call_with_retries(call)`
  - `async _sleep(seconds_to_sleep)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\base_retry_manager.py`

**Классы:**

- `BaseRetryManager` (3 методов)
  - `__init__(settings)`
  - `get_initial_retries(self)`
  - `extract_seconds_to_sleep(metadata)`

**Функции:**

- `__init__(settings)`
- `get_initial_retries()`
- `extract_seconds_to_sleep(metadata)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\settings.py`

**Классы:**

- `RetryClientSettings` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\settings_protocol.py`

**Классы:**

- `RetryClientSettingsProtocol` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\sync\client.py`

**Классы:**

- `RetryingClient` (1 методов)
  - `__init__(token, settings)`

**Функции:**

- `__init__(token, settings)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\sync\grpc_interceptor.py`

**Классы:**

- `RetryClientInterceptor` (3 методов)
  - `__init__(retry_manager)`
  - `_intercept_with_retry(continuation, client_call_details, request)`
  - `intercept_unary_unary(continuation, client_call_details, request)`

**Функции:**

- `__init__(retry_manager)`
- `_intercept_with_retry(continuation, client_call_details, request)`
- `intercept_unary_unary(continuation, client_call_details, request)`
- `call()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\retrying\sync\retry_manager.py`

**Классы:**

- `RetryManager` (2 методов)
  - `call_with_retries(call)`
  - `_sleep(seconds_to_sleep)`

**Функции:**

- `call_with_retries(call)`
- `_sleep(seconds_to_sleep)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\sandbox\async_client.py`

**Классы:**

- `AsyncSandboxClient` (1 методов)
  - `__init__(token)`

**Функции:**

- `__init__(token)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\sandbox\client.py`

**Классы:**

- `SandboxClient` (1 методов)
  - `__init__(token)`

**Функции:**

- `__init__(token)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\schemas.py`

**Классы:**

- `SecurityTradingStatus` (0 методов)
- `InstrumentIdType` (0 методов)
- `InstrumentStatus` (0 методов)
- `ShareType` (0 методов)
- `SubscriptionAction` (0 методов)
- `SubscriptionInterval` (0 методов)
- `SubscriptionStatus` (0 методов)
- `TradeDirection` (0 методов)
- `CandleInterval` (0 методов)
- `CandleSource` (0 методов)
- `OperationState` (0 методов)
- `OrderDirection` (0 методов)
- `OrderType` (0 методов)
- `OrderExecutionReportStatus` (0 методов)
- `AccountType` (0 методов)
- `AccountStatus` (0 методов)
- `StopOrderDirection` (0 методов)
- `StopOrderExpirationType` (0 методов)
- `StopOrderType` (0 методов)
- `OperationType` (0 методов)
- `AccessLevel` (0 методов)
- `CouponType` (0 методов)
- `AssetType` (0 методов)
- `StructuredProductType` (0 методов)
- `EditFavoritesActionType` (0 методов)
- `RealExchange` (0 методов)
- `PortfolioSubscriptionStatus` (0 методов)
- `InstrumentType` (0 методов)
- `OptionDirection` (0 методов)
- `OptionPaymentType` (0 методов)
- `OptionStyle` (0 методов)
- `OptionSettlementType` (0 методов)
- `PositionsAccountSubscriptionStatus` (0 методов)
- `RiskLevel` (0 методов)
- `StopOrderStatusOption` (0 методов)
- `ExchangeOrderType` (0 методов)
- `TakeProfitType` (0 методов)
- `TrailingValueType` (0 методов)
- `TrailingStopStatus` (0 методов)
- `PriceType` (0 методов)
- `TimeInForceType` (0 методов)
- `OrderIdType` (0 методов)
- `EventType` (0 методов)
- `AssetReportPeriodType` (0 методов)
- `Recommendation` (0 методов)
- `OrderBookType` (0 методов)
- `BondType` (0 методов)
- `InstrumentExchangeType` (0 методов)
- `TradeSourceType` (0 методов)
- `ResultSubscriptionStatus` (0 методов)
- `MarkerType` (0 методов)
- `StatusCauseInfo` (0 методов)
- `LastPriceType` (0 методов)
- `StrategyType` (0 методов)
- `SignalDirection` (0 методов)
- `SignalState` (0 методов)
- `MoneyValue` (0 методов)
- `Quotation` (10 методов)
  - `__init__(units, nano)`
  - `__add__(other)`
  - `__sub__(other)`
  - `__hash__(self)`
  - `__eq__(other)`
  - `__lt__(other)`
  - `__le__(other)`
  - `__gt__(other)`
  - `__ge__(other)`
  - `__abs__(self)`
- `PingRequest` (0 методов)
- `PingDelaySettings` (0 методов)
- `Ping` (0 методов)
- `TradingSchedulesRequest` (0 методов)
- `TradingSchedulesResponse` (0 методов)
- `TradingSchedule` (0 методов)
- `TradingDay` (0 методов)
- `InstrumentRequest` (0 методов)
- `InstrumentsRequest` (0 методов)
- `FilterOptionsRequest` (0 методов)
- `BondResponse` (0 методов)
- `BondsResponse` (0 методов)
- `GetBondCouponsRequest` (0 методов)
- `GetBondCouponsResponse` (0 методов)
- `GetBondEventsRequest` (0 методов)
- `BondEvent` (0 методов)
- `GetBondEventsResponse` (0 методов)
- `Coupon` (0 методов)
- `CurrencyResponse` (0 методов)
- `CurrenciesResponse` (0 методов)
- `EtfResponse` (0 методов)
- `EtfsResponse` (0 методов)
- `FutureResponse` (0 методов)
- `FuturesResponse` (0 методов)
- `OptionResponse` (0 методов)
- `OptionsResponse` (0 методов)
- `Option` (0 методов)
- `ShareResponse` (0 методов)
- `SharesResponse` (0 методов)
- `Bond` (0 методов)
- `Currency` (0 методов)
- `Etf` (0 методов)
- `Future` (0 методов)
- `Share` (0 методов)
- `GetAccruedInterestsRequest` (0 методов)
- `GetAccruedInterestsResponse` (0 методов)
- `AccruedInterest` (0 методов)
- `GetFuturesMarginRequest` (0 методов)
- `GetFuturesMarginResponse` (0 методов)
- `InstrumentResponse` (0 методов)
- `Instrument` (0 методов)
- `GetDividendsRequest` (0 методов)
- `GetDividendsResponse` (0 методов)
- `Dividend` (0 методов)
- `AssetRequest` (0 методов)
- `AssetResponse` (0 методов)
- `AssetsRequest` (0 методов)
- `AssetsResponse` (0 методов)
- `AssetFull` (0 методов)
- `Asset` (0 методов)
- `AssetCurrency` (0 методов)
- `AssetSecurity` (0 методов)
- `AssetShare` (0 методов)
- `AssetBond` (0 методов)
- `AssetStructuredProduct` (0 методов)
- `AssetEtf` (0 методов)
- `AssetClearingCertificate` (0 методов)
- `Brand` (0 методов)
- `AssetInstrument` (0 методов)
- `InstrumentLink` (0 методов)
- `GetFavoritesRequest` (0 методов)
- `GetFavoritesResponse` (0 методов)
- `FavoriteInstrument` (0 методов)
- `EditFavoritesRequest` (0 методов)
- `EditFavoritesRequestInstrument` (0 методов)
- `EditFavoritesResponse` (0 методов)
- `CreateFavoriteGroupRequest` (0 методов)
- `CreateFavoriteGroupResponse` (0 методов)
- `DeleteFavoriteGroupRequest` (0 методов)
- `DeleteFavoriteGroupResponse` (0 методов)
- `GetFavoriteGroupsRequest` (0 методов)
- `GetFavoriteGroupsResponse` (0 методов)
- `FavoriteGroup` (0 методов)
- `GetCountriesRequest` (0 методов)
- `GetCountriesResponse` (0 методов)
- `IndicativesRequest` (0 методов)
- `IndicativeResponse` (0 методов)
- `IndicativesResponse` (0 методов)
- `CountryResponse` (0 методов)
- `FindInstrumentRequest` (0 методов)
- `FindInstrumentResponse` (0 методов)
- `InstrumentShort` (0 методов)
- `GetBrandsRequest` (0 методов)
- `GetBrandRequest` (0 методов)
- `GetBrandsResponse` (0 методов)
- `MarketDataRequest` (0 методов)
- `MarketDataServerSideStreamRequest` (0 методов)
- `MarketDataResponse` (0 методов)
- `SubscribeCandlesRequest` (0 методов)
- `CandleInstrument` (0 методов)
- `SubscribeCandlesResponse` (0 методов)
- `CandleSubscription` (0 методов)
- `SubscribeOrderBookRequest` (0 методов)
- `OrderBookInstrument` (0 методов)
- `SubscribeOrderBookResponse` (0 методов)
- `OrderBookSubscription` (0 методов)
- `SubscribeTradesRequest` (0 методов)
- `SubscribeLastPriceRequest` (0 методов)
- `LastPriceInstrument` (0 методов)
- `SubscribeLastPriceResponse` (0 методов)
- `LastPriceSubscription` (0 методов)
- `TradeInstrument` (0 методов)
- `SubscribeTradesResponse` (0 методов)
- `TradeSubscription` (0 методов)
- `SubscribeInfoRequest` (0 методов)
- `InfoInstrument` (0 методов)
- `SubscribeInfoResponse` (0 методов)
- `InfoSubscription` (0 методов)
- `Candle` (0 методов)
- `OrderBook` (0 методов)
- `Order` (0 методов)
- `Trade` (0 методов)
- `TradingStatus` (0 методов)
- `GetCandlesRequest` (0 методов)
- `GetCandlesResponse` (0 методов)
- `HistoricCandle` (0 методов)
- `GetLastPricesRequest` (0 методов)
- `GetLastPricesResponse` (0 методов)
- `LastPrice` (0 методов)
- `OpenInterest` (0 методов)
- `GetOrderBookRequest` (0 методов)
- `GetOrderBookResponse` (0 методов)
- `GetTradingStatusRequest` (0 методов)
- `GetTradingStatusesRequest` (0 методов)
- `GetTradingStatusesResponse` (0 методов)
- `GetTradingStatusResponse` (0 методов)
- `GetLastTradesRequest` (0 методов)
- `GetLastTradesResponse` (0 методов)
- `GetMySubscriptions` (0 методов)
- `GetClosePricesRequest` (0 методов)
- `InstrumentClosePriceRequest` (0 методов)
- `GetClosePricesResponse` (0 методов)
- `InstrumentClosePriceResponse` (0 методов)
- `GetMarketValuesRequest` (0 методов)
- `MarketValueType` (0 методов)
- `GetMarketValuesResponse` (0 методов)
- `MarketValueInstrument` (0 методов)
- `MarketValue` (0 методов)
- `Smoothing` (0 методов)
- `Deviation` (0 методов)
- `IndicatorInterval` (0 методов)
- `TypeOfPrice` (0 методов)
- `IndicatorType` (0 методов)
- `GetTechAnalysisRequest` (0 методов)
- `TechAnalysisItem` (0 методов)
- `GetTechAnalysisResponse` (0 методов)
- `OperationsRequest` (0 методов)
- `OperationsResponse` (0 методов)
- `OperationTrade` (0 методов)
- `ChildOperationItem` (0 методов)
- `OperationsStreamRequest` (0 методов)
- `OperationsStreamResponse` (0 методов)
- `OperationsSubscriptionResult` (0 методов)
- `OperationsAccountSubscriptionStatus` (0 методов)
- `OperationData` (0 методов)
- `Operation` (0 методов)
- `CurrencyRequest` (0 методов)
- `PortfolioRequest` (0 методов)
- `VirtualPortfolioPosition` (0 методов)
- `PortfolioResponse` (0 методов)
- `PositionsRequest` (0 методов)
- `PositionsResponse` (0 методов)
- `WithdrawLimitsRequest` (0 методов)
- `WithdrawLimitsResponse` (0 методов)
- `PortfolioPosition` (0 методов)
- `PositionsSecurities` (0 методов)
- `TradesStreamRequest` (0 методов)
- `TradesStreamResponse` (0 методов)
- `OrderTrades` (0 методов)
- `OrderTrade` (0 методов)
- `PostOrderRequest` (0 методов)
- `PostOrderResponse` (0 методов)
- `PostOrderAsyncRequest` (0 методов)
- `PostOrderAsyncResponse` (0 методов)
- `CancelOrderRequest` (0 методов)
- `CancelOrderResponse` (0 методов)
- `GetOrderStateRequest` (0 методов)
- `GetOrdersRequest` (0 методов)
- `GetOrdersRequestFilters` (0 методов)
- `GetOrdersResponse` (0 методов)
- `OrderState` (0 методов)
- `OrderStage` (0 методов)
- `ReplaceOrderRequest` (0 методов)
- `GetAccountsRequest` (0 методов)
- `GetAccountsResponse` (0 методов)
- `Account` (1 методов)
  - `loads(obj)`
- `GetMarginAttributesRequest` (0 методов)
- `GetMarginAttributesResponse` (0 методов)
- `GetUserTariffRequest` (0 методов)
- `GetUserTariffResponse` (0 методов)
- `UnaryLimit` (0 методов)
- `StreamLimit` (0 методов)
- `GetInfoRequest` (0 методов)
- `GetInfoResponse` (0 методов)
- `OpenSandboxAccountRequest` (0 методов)
- `OpenSandboxAccountResponse` (0 методов)
- `CloseSandboxAccountRequest` (0 методов)
- `CloseSandboxAccountResponse` (0 методов)
- `SandboxPayInRequest` (0 методов)
- `SandboxPayInResponse` (0 методов)
- `PostStopOrderRequest` (0 методов)
- `PostStopOrderRequestTrailingData` (0 методов)
- `PostStopOrderResponse` (0 методов)
- `GetStopOrdersRequest` (0 методов)
- `GetStopOrdersResponse` (0 методов)
- `CancelStopOrderRequest` (0 методов)
- `CancelStopOrderResponse` (0 методов)
- `StopOrder` (0 методов)
- `StopOrderTrailingData` (0 методов)
- `BrokerReportRequest` (0 методов)
- `BrokerReportResponse` (0 методов)
- `GenerateBrokerReportRequest` (0 методов)
- `GenerateBrokerReportResponse` (0 методов)
- `GetBrokerReportRequest` (0 методов)
- `GetBrokerReportResponse` (0 методов)
- `BrokerReport` (0 методов)
- `PositionsFutures` (0 методов)
- `PositionsOptions` (0 методов)
- `GetDividendsForeignIssuerRequest` (0 методов)
- `GetDividendsForeignIssuerResponse` (0 методов)
- `GenerateDividendsForeignIssuerReportRequest` (0 методов)
- `GetDividendsForeignIssuerReportRequest` (0 методов)
- `GenerateDividendsForeignIssuerReportResponse` (0 методов)
- `GetDividendsForeignIssuerReportResponse` (0 методов)
- `DividendsForeignIssuerReport` (0 методов)
- `PortfolioStreamRequest` (0 методов)
- `PortfolioStreamResponse` (0 методов)
- `PortfolioSubscriptionResult` (0 методов)
- `AccountSubscriptionStatus` (0 методов)
- `GetOperationsByCursorRequest` (0 методов)
- `GetOperationsByCursorResponse` (0 методов)
- `OperationItem` (0 методов)
- `OperationItemTrades` (0 методов)
- `OperationItemTrade` (0 методов)
- `PositionsStreamRequest` (0 методов)
- `PositionsStreamResponse` (0 методов)
- `PositionsSubscriptionResult` (0 методов)
- `PositionsSubscriptionStatus` (0 методов)
- `PositionData` (0 методов)
- `PositionsMoney` (0 методов)
- `Page` (0 методов)
- `PageResponse` (0 методов)
- `ResponseMetadata` (0 методов)
- `BrandData` (0 методов)
- `GetAssetFundamentalsRequest` (0 методов)
- `GetAssetFundamentalsResponse` (0 методов)
- `StatisticResponse` (0 методов)
- `GetAssetReportsRequest` (0 методов)
- `GetAssetReportsEvent` (0 методов)
- `GetAssetReportsResponse` (0 методов)
- `GetConsensusForecastsRequest` (0 методов)
- `ConsensusForecastsItem` (0 методов)
- `GetConsensusForecastsResponse` (0 методов)
- `GetForecastRequest` (0 методов)
- `TargetItem` (0 методов)
- `ConsensusItem` (0 методов)
- `GetForecastResponse` (0 методов)
- `RiskRatesRequest` (0 методов)
- `RiskRatesResponse` (0 методов)
- `RiskRateResult` (0 методов)
- `RiskRate` (0 методов)
- `GetInsiderDealsRequest` (0 методов)
- `GetInsiderDealsResponse` (0 методов)
- `InsiderDeal` (0 методов)
- `TimeInterval` (0 методов)
- `TradingInterval` (0 методов)
- `GetMaxLotsRequest` (0 методов)
- `GetMaxLotsResponse` (0 методов)
- `DfasRequest` (0 методов)
- `DfaResponse` (0 методов)
- `BasicDfaAsset` (0 методов)
- `ForecastYield` (0 методов)
- `DfasResponse` (0 методов)
- `BuyLimitsView` (0 методов)
- `SellLimitsView` (0 методов)
- `GetOrderPriceRequest` (0 методов)
- `GetOrderPriceResponse` (0 методов)
- `OrderStateStreamRequest` (0 методов)
- `ErrorDetail` (0 методов)
- `SubscriptionResponse` (0 методов)
- `OrderStateStreamOrderState` (0 методов)
- `OrderStateStreamResponse` (0 методов)
- `ExtraBond` (0 методов)
- `ExtraFuture` (0 методов)
- `GetStrategiesRequest` (0 методов)
- `GetStrategiesResponse` (0 методов)
- `Strategy` (0 методов)
- `GetSignalsRequest` (0 методов)
- `GetSignalsResponse` (0 методов)
- `Signal` (0 методов)
- `StructuredNoteResponse` (0 методов)
- `StructuredNotesResponse` (0 методов)
- `StructuredNote` (0 методов)
- `BasicAsset` (0 методов)
- `Yield` (0 методов)
- `LogicPortfolio` (0 методов)
- `ObservationPrinciple` (0 методов)
- `YieldType` (0 методов)
- `AccountValue` (0 методов)
- `GetBankAccountsRequest` (0 методов)
- `GetBankAccountsResponse` (0 методов)
- `BankAccount` (0 методов)
- `CurrencyTransferRequest` (0 методов)
- `CurrencyTransferResponse` (0 методов)
- `PayInRequest` (0 методов)
- `PayInResponse` (0 методов)
- `GetAccountValuesRequest` (0 методов)
- `GetAccountValuesResponse` (0 методов)
- `AccountValuesWithParameters` (0 методов)
- `InstrumentParameter` (0 методов)

**Функции:**

- `__init__(units, nano)`
- `__add__(other)`
- `__sub__(other)`
- `__hash__()`
- `__eq__(other)`
- `__lt__(other)`
- `__le__(other)`
- `__gt__(other)`
- `__ge__(other)`
- `__abs__()`
- `loads(obj)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\services.py`

**Классы:**

- `Services` (4 методов)
  - `__init__(channel, token, sandbox_token, app_name)`
  - `create_market_data_stream(self)`
  - `cancel_all_orders(account_id)`
  - `get_all_candles(self)`
- `InstrumentsService` (42 методов)
  - `trading_schedules(self)`
  - `bond_by(self)`
  - `bonds(self)`
  - `currency_by(self)`
  - `currencies(self)`
  - `etf_by(self)`
  - `etfs(self)`
  - `future_by(self)`
  - `futures(self)`
  - `option_by(self)`
  - `options(self)`
  - `options_by(self)`
  - `share_by(self)`
  - `shares(self)`
  - `indicatives(request)`
  - `get_accrued_interests(self)`
  - `get_futures_margin(self)`
  - `get_instrument_by(self)`
  - `get_dividends(self)`
  - `get_bond_coupons(self)`
  - `get_bond_events(request)`
  - `get_asset_by(self)`
  - `get_assets(request)`
  - `get_favorites(self)`
  - `edit_favorites(self)`
  - `create_favorite_group(request)`
  - `delete_favorite_group(request)`
  - `get_favorite_groups(request)`
  - `get_countries(self)`
  - `find_instrument(self)`
  - `get_brands(paging)`
  - `get_brands_by(id)`
  - `get_asset_fundamentals(request)`
  - `get_asset_reports(request)`
  - `get_consensus_forecasts(request)`
  - `get_forecast_by(request)`
  - `get_risk_rates(request)`
  - `get_insider_deals(request)`
  - `structured_note_by(request)`
  - `structured_notes(request)`
  - `dfas(self)`
  - `dfa_by(request)`
- `MarketDataService` (9 методов)
  - `get_candles(self)`
  - `get_last_prices(self)`
  - `get_order_book(self)`
  - `get_trading_status(self)`
  - `get_trading_statuses(self)`
  - `get_last_trades(self)`
  - `get_close_prices(self)`
  - `get_tech_analysis(self)`
  - `get_market_values(self)`
- `MarketDataStreamService` (4 методов)
  - `_convert_market_data_stream_request(request_iterator)`
  - `market_data_stream(request_iterator)`
  - `_convert_market_data_server_side_stream_request(request_iterator)`
  - `market_data_server_side_stream(request_iterator)`
- `OperationsService` (7 методов)
  - `get_operations(self)`
  - `get_portfolio(self)`
  - `get_positions(self)`
  - `get_withdraw_limits(self)`
  - `get_broker_report(self)`
  - `get_dividends_foreign_issuer(self)`
  - `get_operations_by_cursor(request)`
- `OperationsStreamService` (3 методов)
  - `portfolio_stream(self)`
  - `positions_stream(self)`
  - `operations_stream(request)`
- `OrdersStreamService` (2 методов)
  - `trades_stream(self)`
  - `order_state_stream(self)`
- `OrdersService` (8 методов)
  - `post_order(self)`
  - `post_order_async(request)`
  - `cancel_order(self)`
  - `get_order_state(self)`
  - `get_orders(self)`
  - `replace_order(request)`
  - `get_max_lots(request)`
  - `get_order_price(request)`
- `UsersService` (8 методов)
  - `get_accounts(self)`
  - `get_margin_attributes(self)`
  - `get_user_tariff(self)`
  - `get_info(self)`
  - `get_bank_accounts(self)`
  - `currency_transfer(request)`
  - `pay_in(request)`
  - `get_account_values(request)`
- `SandboxService` (20 методов)
  - `open_sandbox_account(name)`
  - `get_sandbox_accounts(self)`
  - `close_sandbox_account(self)`
  - `post_sandbox_order(self)`
  - `replace_sandbox_order(request)`
  - `get_sandbox_orders(self)`
  - `cancel_sandbox_order(self)`
  - `get_sandbox_order_state(self)`
  - `get_sandbox_positions(self)`
  - `get_sandbox_operations(self)`
  - `get_operations_by_cursor(request)`
  - `get_sandbox_portfolio(self)`
  - `sandbox_pay_in(self)`
  - `get_sandbox_withdraw_limits(self)`
  - `get_sandbox_max_lots(self)`
  - `post_sandbox_order_async(self)`
  - `post_sandbox_stop_order(self)`
  - `get_sandbox_stop_orders(self)`
  - `cancel_sandbox_stop_order(self)`
  - `get_sandbox_order_price(request)`
- `StopOrdersService` (3 методов)
  - `post_stop_order(self)`
  - `get_stop_orders(self)`
  - `cancel_stop_order(self)`
- `SignalService` (2 методов)
  - `get_strategies(self)`
  - `get_signals(self)`

**Функции:**

- `__init__(channel, token, sandbox_token, app_name)`
- `create_market_data_stream()`
- `cancel_all_orders(account_id)`
- `get_all_candles()`
- `trading_schedules()`
- `bond_by()`
- `bonds()`
- `currency_by()`
- `currencies()`
- `etf_by()`
- `etfs()`
- `future_by()`
- `futures()`
- `option_by()`
- `options()`
- `options_by()`
- `share_by()`
- `shares()`
- `indicatives(request)`
- `get_accrued_interests()`
- `get_futures_margin()`
- `get_instrument_by()`
- `get_dividends()`
- `get_bond_coupons()`
- `get_bond_events(request)`
- `get_asset_by()`
- `get_assets(request)`
- `get_favorites()`
- `edit_favorites()`
- `create_favorite_group(request)`
- `delete_favorite_group(request)`
- `get_favorite_groups(request)`
- `get_countries()`
- `find_instrument()`
- `get_brands(paging)`
- `get_brands_by(id)`
- `get_asset_fundamentals(request)`
- `get_asset_reports(request)`
- `get_consensus_forecasts(request)`
- `get_forecast_by(request)`
- `get_risk_rates(request)`
- `get_insider_deals(request)`
- `structured_note_by(request)`
- `structured_notes(request)`
- `dfas()`
- `dfa_by(request)`
- `get_candles()`
- `get_last_prices()`
- `get_order_book()`
- `get_trading_status()`
- `get_trading_statuses()`
- `get_last_trades()`
- `get_close_prices()`
- `get_tech_analysis()`
- `get_market_values()`
- `_convert_market_data_stream_request(request_iterator)`
- `market_data_stream(request_iterator)`
- `_convert_market_data_server_side_stream_request(request_iterator)`
- `market_data_server_side_stream(request_iterator)`
- `get_operations()`
- `get_portfolio()`
- `get_positions()`
- `get_withdraw_limits()`
- `get_broker_report()`
- `get_dividends_foreign_issuer()`
- `get_operations_by_cursor(request)`
- `portfolio_stream()`
- `positions_stream()`
- `operations_stream(request)`
- `trades_stream()`
- `order_state_stream()`
- `post_order()`
- `post_order_async(request)`
- `cancel_order()`
- `get_order_state()`
- `get_orders()`
- `replace_order(request)`
- `get_max_lots(request)`
- `get_order_price(request)`
- `get_accounts()`
- `get_margin_attributes()`
- `get_user_tariff()`
- `get_info()`
- `get_bank_accounts()`
- `currency_transfer(request)`
- `pay_in(request)`
- `get_account_values(request)`
- `open_sandbox_account(name)`
- `get_sandbox_accounts()`
- `close_sandbox_account()`
- `post_sandbox_order()`
- `replace_sandbox_order(request)`
- `get_sandbox_orders()`
- `cancel_sandbox_order()`
- `get_sandbox_order_state()`
- `get_sandbox_positions()`
- `get_sandbox_operations()`
- `get_operations_by_cursor(request)`
- `get_sandbox_portfolio()`
- `sandbox_pay_in()`
- `get_sandbox_withdraw_limits()`
- `get_sandbox_max_lots()`
- `post_sandbox_order_async()`
- `post_sandbox_stop_order()`
- `get_sandbox_stop_orders()`
- `cancel_sandbox_stop_order()`
- `get_sandbox_order_price(request)`
- `post_stop_order()`
- `get_stop_orders()`
- `cancel_stop_order()`
- `get_strategies()`
- `get_signals()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\account_manager.py`

**Классы:**

- `AccountManager` (3 методов)
  - `__init__(services, strategy_settings)`
  - `get_current_balance(self)`
  - `ensure_marginal_trade(self)`

**Функции:**

- `__init__(services, strategy_settings)`
- `get_current_balance()`
- `ensure_marginal_trade()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\errors.py`

**Классы:**

- `StrategyError` (0 методов)
- `NotEnoughData` (0 методов)
- `MarginalTradeIsNotActive` (0 методов)
- `InsufficientMarginalTradeFunds` (0 методов)
- `CandleEventForDateNotFound` (0 методов)
- `UnknownSignal` (0 методов)
- `OldCandleObservingError` (0 методов)
- `MarketDataNotAvailableError` (0 методов)
- `StrategySupervisorError` (0 методов)
- `EventsWereNotSupervised` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\event.py`

**Классы:**

- `StrategyEvent` (0 методов)
- `DataEvent` (0 методов)
- `SignalEvent` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\models.py`

**Классы:**

- `Candle` (0 методов)
- `CandleEvent` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\signal.py`

**Классы:**

- `SignalDirection` (0 методов)
- `Signal` (0 методов)
- `OrderSignal` (0 методов)
- `CloseSignal` (0 методов)
- `OpenSignal` (0 методов)
- `OpenLongMarketOrder` (0 методов)
- `CloseLongMarketOrder` (0 методов)
- `OpenShortMarketOrder` (0 методов)
- `CloseShortMarketOrder` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\signal_executor_base.py`

**Классы:**

- `SignalExecutor` (5 методов)
  - `__init__(services, settings)`
  - `execute_open_long_market_order(signal)`
  - `execute_close_long_market_order(signal)`
  - `execute_open_short_market_order(signal)`
  - `execute_close_short_market_order(signal)`

**Функции:**

- `__init__(services, settings)`
- `execute_open_long_market_order(signal)`
- `execute_close_long_market_order(signal)`
- `execute_open_short_market_order(signal)`
- `execute_close_short_market_order(signal)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\strategy_interface.py`

**Классы:**

- `InvestStrategy` (3 методов)
  - `fit(candles)`
  - `observe(candle)`
  - `predict(self)`

**Функции:**

- `fit(candles)`
- `observe(candle)`
- `predict()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\strategy_settings_base.py`

**Классы:**

- `StrategySettings` (1 методов)
  - `candle_interval_timedelta(self)`

**Функции:**

- `candle_interval_timedelta()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\strategy_supervisor.py`

**Классы:**

- `IStrategySupervisor` (3 методов)
  - `notify(event)`
  - `get_events(self)`
  - `get_events_of_type(self)`
- `StrategySupervisor` (3 методов)
  - `notify(event)`
  - `get_events(self)`
  - `get_events_of_type(self)`

**Функции:**

- `notify(event)`
- `get_events()`
- `get_events_of_type()`
- `notify(event)`
- `get_events()`
- `get_events_of_type()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\trader_base.py`

**Классы:**

- `Trader` (4 методов)
  - `__init__(strategy, services, settings)`
  - `_convert_historic_candles_into_candle_events(historic_candles)`
  - `_load_candles(period)`
  - `_convert_candle(candle)`

**Функции:**

- `__init__(strategy, services, settings)`
- `_convert_historic_candles_into_candle_events(historic_candles)`
- `_load_candles(period)`
- `_convert_candle(candle)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\base\trader_interface.py`

**Классы:**

- `ITrader` (1 методов)
  - `trade(self)`

**Функции:**

- `trade()`

### ❌ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\plotter.py`

*Ошибка импорта: No module named 'mplfinance'*


**Классы:**

- `MovingAverageStrategyPlotter` (7 методов)
  - `__init__(settings)`
  - `_filter_data_events(strategy_events)`
  - `_filter_signal_events(strategy_events)`
  - `_get_interval_count_between_dates(start, end, interval_delta)`
  - `get_candle_plot_kwargs(strategy_events)`
  - `_get_plot_for_signal_type(signal_type, signal_event_types_to_event_index, data_events, was_executed_flag)`
  - `get_signal_plot_kwargs(strategy_events)`

**Функции:**

- `__init__(settings)`
- `_filter_data_events(strategy_events)`
- `_filter_signal_events(strategy_events)`
- `_get_interval_count_between_dates(start, end, interval_delta)`
- `get_candle_plot_kwargs(strategy_events)`
- `_get_plot_for_signal_type(signal_type, signal_event_types_to_event_index, data_events, was_executed_flag)`
- `get_signal_plot_kwargs(strategy_events)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\signal_executor.py`

**Классы:**

- `MovingAverageSignalExecutor` (6 методов)
  - `__init__(services, state, settings)`
  - `execute(signal)`
  - `_execute_open_long_market_order(signal)`
  - `_execute_close_long_market_order(signal)`
  - `_execute_open_short_market_order(signal)`
  - `_execute_close_short_market_order(signal)`

**Функции:**

- `__init__(services, state, settings)`
- `execute(signal)`
- `_execute_open_long_market_order(signal)`
- `_execute_close_long_market_order(signal)`
- `_execute_open_short_market_order(signal)`
- `_execute_close_short_market_order(signal)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\strategy.py`

**Классы:**

- `MovingAverageStrategy` (18 методов)
  - `__init__(settings, account_manager, state)`
  - `_ensure_enough_candles(self)`
  - `fit(candles)`
  - `_append_candle_event(candle_event)`
  - `observe(candle)`
  - `_get_newer_than_datetime_predicate(anchor)`
  - `_filter_from_the_end_with_early_stop(predicate)`
  - `_select_for_period(period)`
  - `_get_prices(events)`
  - `_calculate_moving_average(period)`
  - `_calculate_std(period)`
  - `_get_first_candle_before(date)`
  - `_init_MA_LONG_START(self)`
  - `_is_long_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
  - `_is_short_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
  - `_is_long_close_signal(MA_LONG, PRICE, STD, has_short_open_signal)`
  - `_is_short_close_signal(MA_LONG, PRICE, STD, has_long_open_signal)`
  - `predict(self)`

**Функции:**

- `__init__(settings, account_manager, state)`
- `_ensure_enough_candles()`
- `fit(candles)`
- `_append_candle_event(candle_event)`
- `observe(candle)`
- `_get_newer_than_datetime_predicate(anchor)`
- `_filter_from_the_end_with_early_stop(predicate)`
- `_select_for_period(period)`
- `_get_prices(events)`
- `_calculate_moving_average(period)`
- `_calculate_std(period)`
- `_get_first_candle_before(date)`
- `_init_MA_LONG_START()`
- `_is_long_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
- `_is_short_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
- `_is_long_close_signal(MA_LONG, PRICE, STD, has_short_open_signal)`
- `_is_short_close_signal(MA_LONG, PRICE, STD, has_long_open_signal)`
- `predict()`
- `_(event)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\strategy_settings.py`

**Классы:**

- `MovingAverageStrategySettings` (0 методов)

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\strategy_state.py`

**Классы:**

- `MovingAverageStrategyState` (7 методов)
  - `__init__(self)`
  - `long_open(self)`
  - `long_open(value)`
  - `short_open(self)`
  - `short_open(value)`
  - `position(self)`
  - `position(value)`

**Функции:**

- `__init__()`
- `long_open()`
- `long_open(value)`
- `short_open()`
- `short_open(value)`
- `position()`
- `position(value)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\supervisor.py`

**Классы:**

- `MovingAverageStrategySupervisor` (4 методов)
  - `__init__(self)`
  - `notify(event)`
  - `get_events(self)`
  - `get_events_of_type(self)`

**Функции:**

- `__init__()`
- `notify(event)`
- `get_events()`
- `get_events_of_type()`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\trader.py`

**Классы:**

- `MovingAverageStrategyTrader` (12 методов)
  - `__init__(strategy, settings, services, state, signal_executor, account_manager, supervisor)`
  - `_ensure_marginal_trade_active(self)`
  - `_subscribe(self)`
  - `_is_candle_fresh(candle)`
  - `_convert_to_data_event(candle_event)`
  - `_make_observations(self)`
  - `_refresh_data(self)`
  - `_filter_closing_signals(signals)`
  - `_filter_opening_signals(signals)`
  - `_execute(signal)`
  - `_get_signals(self)`
  - `trade(self)`
    *Делает попытку следовать стратегии.*

**Функции:**

- `__init__(strategy, settings, services, state, signal_executor, account_manager, supervisor)`
- `_ensure_marginal_trade_active()`
- `_subscribe()`
- `_is_candle_fresh(candle)`
- `_convert_to_data_event(candle_event)`
- `_make_observations()`
- `_refresh_data()`
- `_filter_closing_signals(signals)`
- `_filter_opening_signals(signals)`
- `_execute(signal)`
- `_get_signals()`
- `trade()`
- `request_iterator()`

### ❌ `trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\plotting\plotter.py`

*Ошибка импорта: No module named 'matplotlib'*


**Классы:**

- `IPlotter` (1 методов)
  - `plot(strategy_events)`
- `StrategyPlotter` (4 методов)
  - `get_candle_plot_kwargs(strategy_events)`
  - `get_signal_plot_kwargs(strategy_events)`
  - `get_plot_kwargs(strategy_events, ax)`
  - `plot(strategy_events)`

**Функции:**

- `plot(strategy_events)`
- `get_candle_plot_kwargs(strategy_events)`
- `get_signal_plot_kwargs(strategy_events)`
- `get_plot_kwargs(strategy_events, ax)`
- `plot(strategy_events)`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\typedefs.py`

### ✅ `trading_bot\libs\invest-python-sdk\t_tech\invest\utils.py`

**Классы:**

- `MoneyProtocol` (0 методов)

**Функции:**

- `get_intervals(interval, from_, to)`
- `quotation_to_decimal(quotation)`
- `decimal_to_quotation(decimal)`
- `decimal_to_quotation(decimal)`
- `decimal_to_money(decimal, currency)`
- `decimal_to_money(decimal, currency)`
- `quotation_to_money(quotation, currency)`
- `quotation_to_money(quotation, currency)`
- `money_to_decimal(money)`
- `candle_interval_to_subscription_interval(candle_interval)`
- `now()`
- `candle_interval_to_timedelta(candle_interval)`
- `ceil_datetime(datetime_, delta)`
- `floor_datetime(datetime_, delta)`
- `dataclass_from_dict(klass, d)`
- `round_datetime_range(date_range, interval)`
- `filter_distinct_candles(candles)`
- `with_filtering_distinct_candles(f)`
- `empty_or_uuid(s)`
- `_()`

### ❌ `trading_bot\libs\invest-python-sdk\tests\caches\test_instruments_cache.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `InstrumentResponse` (0 методов)
- `TestInstrumentsCache` (1 методов)
  - `test_cache(method_to_cache, mocker, instrument_response)`

**Функции:**

- `instrument_response()`
- `test_cache(method_to_cache, mocker, instrument_response)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\caches\test_ttl_cache.py`

*Ошибка импорта: No module named 'pytest_freezegun'*


**Классы:**

- `TestTTLCache` (3 методов)
  - `_assert_ttl_cache(ttl_cache_class, expires)`
  - `test_overriden_cache(self)`
  - `test_standard_cache(self)`

**Функции:**

- `_assert_ttl_cache(ttl_cache_class, expires)`
- `test_overriden_cache()`
- `test_standard_cache()`

### ❌ `trading_bot\libs\invest-python-sdk\tests\conftest.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `patch_base_service_init(mocker)`
- `fake_base_init(channel, metadata)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\data_loaders\test_cached_load.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestCachedLoad` (16 методов)
  - `test_loads_from_net(market_data_cache, figi)`
  - `test_loads_from_net_then_from_cache(market_data_service, market_data_cache, log, figi)`
  - `test_loads_from_cache_and_left_from_net(market_data_service, market_data_cache, figi)`
  - `assert_distinct_candles(candles, interval_delta)`
  - `assert_in_range(result_candles, start, end, interval)`
  - `test_loads_from_cache_and_right_from_net(market_data_service, market_data_cache, figi)`
  - `assert_has_cached_ranges(cache_storage, ranges)`
  - `assert_file_count(cache_storage, count)`
  - `test_loads_cache_miss(market_data_service, market_data_cache, settings, figi)`
  - `_get_date_point_by_index(self)`
  - `test_loads_cache_merge_out(market_data_service, market_data_cache, settings, log, figi)`
  - `get_by_range_and_assert_has_cache(range, has_from_net, figi, interval, market_data_cache, market_data_service)`
  - `get_by_range_and_assert_ranges(request_range, from_cache_ranges, from_net_ranges, figi, interval, market_data_cache, market_data_service)`
  - `test_loads_cache_merge_out_right(market_data_service, market_data_cache, settings, log, figi)`
  - `test_loads_cache_merge_in_right(market_data_service, market_data_cache, settings, log, figi)`
  - `test_creates_files_with_correct_extensions(market_data_service, market_data_cache, settings, log, figi)`

**Функции:**

- `get_historical_candle(time, is_complete, candle_source)`
- `get_candles_response(start, end, interval, candle_source_type)`
- `market_data_service(mocker)`
- `client(mocker, market_data_service)`
- `settings()`
- `market_data_cache(settings, client)`
- `log(caplog)`
- `figi()`
- `_get_candles(figi, from_, to, interval, instrument_id, candle_source_type)`
- `test_loads_from_net(market_data_cache, figi)`
- `test_loads_from_net_then_from_cache(market_data_service, market_data_cache, log, figi)`
- `test_loads_from_cache_and_left_from_net(market_data_service, market_data_cache, figi)`
- `assert_distinct_candles(candles, interval_delta)`
- `assert_in_range(result_candles, start, end, interval)`
- `test_loads_from_cache_and_right_from_net(market_data_service, market_data_cache, figi)`
- `assert_has_cached_ranges(cache_storage, ranges)`
- `assert_file_count(cache_storage, count)`
- `test_loads_cache_miss(market_data_service, market_data_cache, settings, figi)`
- `_get_date_point_by_index()`
- `test_loads_cache_merge_out(market_data_service, market_data_cache, settings, log, figi)`
- `get_by_range_and_assert_has_cache(range, has_from_net, figi, interval, market_data_cache, market_data_service)`
- `get_by_range_and_assert_ranges(request_range, from_cache_ranges, from_net_ranges, figi, interval, market_data_cache, market_data_service)`
- `test_loads_cache_merge_out_right(market_data_service, market_data_cache, settings, log, figi)`
- `test_loads_cache_merge_in_right(market_data_service, market_data_cache, settings, log, figi)`
- `test_creates_files_with_correct_extensions(market_data_service, market_data_cache, settings, log, figi)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\data_loaders\test_get_all_candles.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestGetAllCandles` (2 методов)
  - `test_get_all_candles(figi, mocker, market_data_service, from_, to, candles_response, interval, call_count, use_to)`
  - `test_deduplicates(figi, mocker, market_data_service, from_, to, candles_response, interval, historical_candle)`

**Функции:**

- `figi()`
- `from_()`
- `to()`
- `historical_candle()`
- `candles_response(historical_candle)`
- `market_data_service(mocker)`
- `test_get_all_candles(figi, mocker, market_data_service, from_, to, candles_response, interval, call_count, use_to)`
- `test_deduplicates(figi, mocker, market_data_service, from_, to, candles_response, interval, historical_candle)`
- `_get_duplicated_candle_response()`

### ❌ `trading_bot\libs\invest-python-sdk\tests\data_loaders\test_round_datetime_range.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `test_round_datetime_range(interval, date_range, expected_range)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\data_loaders\test_sandbox_cached_load.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestSandboxCachedLoad` (1 методов)
  - `test_same_from_net_and_cache(sandbox_service, calls_kwargs)`

**Функции:**

- `sandbox_service()`
- `test_same_from_net_and_cache(sandbox_service, calls_kwargs)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\marketdata\test_async_marketdata.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestAsyncMarketData` (1 методов)
  - `async test_get_candles(async_services, marketdata_service, candle_interval, from_, to, expected)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_datetime_utils.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `interval(request)`
- `test_floor_ceil(interval)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_instruments.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `instruments_service()`
- `instruments_client_service()`
- `test_trading_schedules(instruments_service)`
- `test_bond_by(instruments_service)`
- `test_bonds(instruments_service)`
- `test_currency_by(instruments_service)`
- `test_currencies(instruments_service)`
- `test_etf_by(instruments_service)`
- `test_etfs(instruments_service)`
- `test_future_by(instruments_service)`
- `test_futures(instruments_service)`
- `test_share_by(instruments_service)`
- `test_shares(instruments_service)`
- `test_get_accrued_interests(instruments_service)`
- `test_get_futures_margin(instruments_service)`
- `test_get_instrument_by(instruments_service)`
- `test_get_dividends(instruments_service)`
- `test_get_favorites(instruments_service)`
- `test_get_favorites_with_group(instruments_service)`
- `test_edit_favorites(instruments_service)`
- `test_create_favorite_group(instruments_service)`
- `test_delete_favorite_group(instruments_service)`
- `test_get_favorite_groups(instruments_service)`
- `test_get_risk_rates(instruments_service)`
- `test_get_insider_deals(instruments_service)`
- `test_structured_notes(instruments_client_service)`
- `test_structured_notes_by(instruments_client_service)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_marketdata.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `market_data_service()`
- `test_get_candles(market_data_service)`
- `test_get_last_prices(market_data_service)`
- `test_get_order_book(market_data_service)`
- `test_get_trading_status(market_data_service)`
- `test_subscribe_trades_request()`
- `test_market_data_request_get_my_subscriptions()`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_operations.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `operations_service()`
- `test_get_operations(operations_service)`
- `test_get_portfolio(operations_service)`
- `test_get_positions(operations_service)`
- `test_get_withdraw_limits(operations_service)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_orders.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `orders_service()`
- `test_post_order(orders_service)`
- `test_cancel_order(orders_service)`
- `test_get_order_state(orders_service)`
- `test_get_orders(orders_service)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_orders_canceling\test_async_orders_canceler.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestAsyncOrdersCanceling` (1 методов)
  - `async test_cancels_all_orders(async_services, orders_service, stop_orders_service, account_id, orders, stop_orders)`

**Функции:**

- `account_id()`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_orders_canceling\test_orders_canceler.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestOrdersCanceler` (1 методов)
  - `test_cancels_all_orders(services, orders_service, stop_orders_service, account_id, orders, stop_orders)`

**Функции:**

- `orders_service(mocker)`
- `stop_orders_service(mocker)`
- `services(mocker, orders_service, stop_orders_service)`
- `account_id()`
- `test_cancels_all_orders(services, orders_service, stop_orders_service, account_id, orders, stop_orders)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_protobuf_to_dataclass.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestProtobufToDataclass` (3 методов)
  - `test_protobuf_to_dataclass_does_not_raise_by_default(unsupported_model, caplog)`
  - `test_protobuf_to_dataclass_does_not_raise_when_set_true(unsupported_model, use_default_enum_if_error)`
  - `test_protobuf_to_dataclass_does_raise_when_set_false(unsupported_model, use_default_enum_if_error)`

**Функции:**

- `unsupported_model()`
- `test_protobuf_to_dataclass_does_not_raise_by_default(unsupported_model, caplog)`
- `test_protobuf_to_dataclass_does_not_raise_when_set_true(unsupported_model, use_default_enum_if_error)`
- `test_protobuf_to_dataclass_does_raise_when_set_false(unsupported_model, use_default_enum_if_error)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_quotation_convert.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestQuotationArithmetic` (6 методов)
  - `test_quotation_to_decimal(quotation, decimal)`
  - `test_decimal_to_quotation(decimal, quotation)`
  - `test_operations(quotation_left, quotation_right, operation)`
  - `test_comparison(quotation_left, quotation_right, comparator)`
  - `test_abs(quotation)`
  - `test_nano_overfill_transfers(units, nano)`

**Функции:**

- `quotation(request)`
- `test_quotation_to_decimal(quotation, decimal)`
- `test_decimal_to_quotation(decimal, quotation)`
- `test_operations(quotation_left, quotation_right, operation)`
- `test_comparison(quotation_left, quotation_right, comparator)`
- `test_abs(quotation)`
- `test_nano_overfill_transfers(units, nano)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_sandbox.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestSandboxOperations` (16 методов)
  - `test_open_sandbox_account(sandbox_service)`
  - `test_get_sandbox_accounts(sandbox_service, account_id)`
  - `test_close_sandbox_account(sandbox_service)`
  - `test_post_sandbox_order(sandbox_service, order, instrument_id, direction, quantity)`
  - `test_post_sandbox_order_async(sandbox_service, async_order, instrument_id, direction, quantity, async_order_id)`
  - `test_get_sandbox_orders(sandbox_service, order, account_id)`
  - `test_cancel_sandbox_order(sandbox_service, order, account_id)`
  - `test_get_sandbox_order_state(sandbox_service, order, account_id, instrument_id, direction, quantity)`
  - `test_get_sandbox_positions(sandbox_service, account_id, order, order_type)`
  - `test_get_sandbox_operations(sandbox_service, account_id, order, figi)`
  - `test_get_sandbox_portfolio(sandbox_service, account_id, initial_balance_pay_in)`
  - `test_sandbox_pay_in(sandbox_service, account_id, initial_balance_pay_in)`
  - `test_sandbox_post_stop_order(sandbox_service, account_id, instrument_id, stop_order_direction, quantity, price)`
  - `test_sandbox_get_stop_orders(sandbox_service, account_id, stop_order_status)`
  - `test_sandbox_cancel_stop_order(sandbox_service, account_id)`
  - `test_sandbox_get_order_prices(sandbox_service, account_id, instrument_id)`

**Функции:**

- `wait_for_ratelimit()`
- `sandbox_service()`
- `initial_balance_pay_in()`
- `account_id(sandbox_service, initial_balance_pay_in)`
- `figi()`
- `instrument_id()`
- `quantity()`
- `price()`
- `direction()`
- `stop_order_direction()`
- `stop_order_status()`
- `order_type()`
- `order_id()`
- `async_order_id()`
- `order(instrument_id, quantity, price, direction, account_id, order_type, order_id)`
- `async_order(instrument_id, quantity, price, direction, account_id, order_type, async_order_id)`
- `test_open_sandbox_account(sandbox_service)`
- `test_get_sandbox_accounts(sandbox_service, account_id)`
- `test_close_sandbox_account(sandbox_service)`
- `test_post_sandbox_order(sandbox_service, order, instrument_id, direction, quantity)`
- `test_post_sandbox_order_async(sandbox_service, async_order, instrument_id, direction, quantity, async_order_id)`
- `test_get_sandbox_orders(sandbox_service, order, account_id)`
- `test_cancel_sandbox_order(sandbox_service, order, account_id)`
- `test_get_sandbox_order_state(sandbox_service, order, account_id, instrument_id, direction, quantity)`
- `test_get_sandbox_positions(sandbox_service, account_id, order, order_type)`
- `test_get_sandbox_operations(sandbox_service, account_id, order, figi)`
- `test_get_sandbox_portfolio(sandbox_service, account_id, initial_balance_pay_in)`
- `test_sandbox_pay_in(sandbox_service, account_id, initial_balance_pay_in)`
- `test_sandbox_post_stop_order(sandbox_service, account_id, instrument_id, stop_order_direction, quantity, price)`
- `test_sandbox_get_stop_orders(sandbox_service, account_id, stop_order_status)`
- `test_sandbox_cancel_stop_order(sandbox_service, account_id)`
- `test_sandbox_get_order_prices(sandbox_service, account_id, instrument_id)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_signals.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `signals_service()`
- `test_get_signals(signals_service)`
- `test_get_strategies(signals_service)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_stoporders.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `stop_orders_service()`
- `test_post_stop_order(stop_orders_service)`
- `test_get_stop_orders(stop_orders_service)`
- `test_cancel_stop_order(stop_orders_service)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_strategies\test_moving_average\conftest.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `create_noise(s0, mu, sigma)`
- `stock_prices_generator()`
- `stock_volume_generator()`
- `initial_candles(settings, stock_prices_generator, stock_volume_generator)`
- `real_services(token)`
- `mock_market_data_service(real_services, mocker, initial_candles)`
- `current_market_data()`
- `mock_market_data_stream_service(real_services, mocker, figi, stock_prices_generator, stock_volume_generator, settings, current_market_data, freezer)`
- `mock_operations_service(real_services, mocker, portfolio_response)`
- `mock_users_service(real_services, mocker, marginal_trade_active)`
- `marginal_trade_active()`
- `mock_orders_service(real_services, mocker, portfolio_positions, balance, current_market_data, settings, marginal_trade_active)`
- `mocked_services(real_services, mock_market_data_service, mock_market_data_stream_service, mock_operations_service, mock_users_service, mock_orders_service)`
- `account_manager(mocked_services, settings)`
- `state()`
- `strategy(settings, account_manager, state)`
- `signal_executor(mocked_services, state, settings)`
- `supervisor()`
- `moving_average_strategy_trader(strategy, settings, mocked_services, state, signal_executor, account_manager, supervisor)`
- `plotter(settings)`
- `generate_range(limit)`
- `_market_data_stream()`
- `_post_order()`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_strategies\test_moving_average\test_trader.py`

*Ошибка импорта: No module named 'matplotlib'*


**Классы:**

- `TestMovingAverageStrategyTrader` (1 методов)
  - `test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`

**Функции:**

- `token()`
- `portfolio_positions()`
- `balance()`
- `portfolio_response(portfolio_positions, balance)`
- `figi()`
- `account_id()`
- `settings(figi, account_id)`
- `test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_strategies\test_moving_average\test_trader_in_sandbox.py`

*Ошибка импорта: No module named 'matplotlib'*


**Классы:**

- `TestMovingAverageStrategyTraderInSandbox` (1 методов)
  - `test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog)`

**Функции:**

- `token()`
- `account(token, real_services, balance)`
- `account_id(account)`
- `mock_market_data_service(real_services)`
- `mock_market_data_stream_service(real_services)`
- `mock_operations_service(real_services)`
- `mock_users_service(real_services, mocker)`
- `mock_orders_service(real_services)`
- `mocked_services(real_services, mock_market_data_service, mock_market_data_stream_service, mock_operations_service, mock_users_service, mock_orders_service)`
- `figi()`
- `balance()`
- `settings(figi, account_id)`
- `_ensure_is_market_active(settings)`
- `test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_strategies\test_moving_average\test_trader_on_real_market_data.py`

*Ошибка импорта: No module named 'pytest'*


**Классы:**

- `TestMovingAverageStrategyTraderRealMarketData` (1 методов)
  - `test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`

**Функции:**

- `token()`
- `real_market_data_test_from(request)`
- `real_market_data_test_start(request)`
- `real_market_data_test_end(request)`
- `real_market_data(real_services, real_market_data_test_from, real_market_data_test_end, figi, settings)`
- `initial_candles(real_market_data_test_start, real_market_data)`
- `after_start_candles(real_market_data_test_start, real_market_data)`
- `current_market_data()`
- `mock_market_data_stream_service(real_services, mocker, figi, settings, current_market_data, freezer, after_start_candles, real_market_data_test_from, real_market_data_test_start, real_market_data_test_end)`
- `portfolio_positions()`
- `balance()`
- `portfolio_response(portfolio_positions, balance)`
- `figi()`
- `account_id()`
- `settings(figi, account_id)`
- `start_datetime()`
- `_market_data_stream()`
- `test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_users.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `users_service()`
- `test_get_accounts(users_service)`
- `test_get_margin_attributes(users_service)`
- `test_get_user_tariff(users_service)`
- `test_get_info(users_service)`
- `test_get_bank_accounts(users_service)`
- `test_currency_transfer(users_service)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\test_utils.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `test_get_intervals(candle_interval, interval, intervals)`
- `test_is_empty_or_uuid(s, expected)`

### ❌ `trading_bot\libs\invest-python-sdk\tests\utils.py`

*Ошибка импорта: No module named 'pytest'*


**Функции:**

- `skip_when(exception_type, is_error_message_expected, reason)`
- `decorator_func(f)`
- `wrapper()`

### ✅ `trading_bot\logger.py`

**Классы:**

- `Colors` (0 методов)
- `BombLogger` (16 методов)
  - `__new__(self)`
  - `__init__(self)`
  - `_setup_logger(self)`
    *Настройка логгера*
  - `info(message)`
  - `success(message)`
  - `warning(message)`
  - `error(message, exc_info)`
  - `debug(message)`
  - `exception(message)`
  - `critical(message)`
  - `trade(ticker, direction, quantity, price)`
  - `trade_profit(ticker, profit_pct, profit_amount)`
  - `balance(amount)`
  - `margin_status(margin_rate, used_margin, available_margin)`
  - `separator(title)`
  - `get_stats(self)`
- `_ConsoleFormatter` (1 методов)
  - `format(record)`
- `_FileFormatter` (1 методов)
  - `format(record)`

**Функции:**

- `info(msg)`
- `success(msg)`
- `warning(msg)`
- `error(msg, exc_info)`
- `debug(msg)`
- `exception(msg)`
- `critical(msg)`
- `trade(ticker, direction, qty, price)`
- `trade_profit(ticker, profit_pct, profit_amount)`
- `balance(amount)`
- `margin_status(margin_rate, used_margin, available_margin)`
- `sep(title)`
- `get_logger(name)`
- `__new__()`
- `__init__()`
- `_setup_logger()`
- `info(message)`
- `success(message)`
- `warning(message)`
- `error(message, exc_info)`
- `debug(message)`
- `exception(message)`
- `critical(message)`
- `trade(ticker, direction, quantity, price)`
- `trade_profit(ticker, profit_pct, profit_amount)`
- `balance(amount)`
- `margin_status(margin_rate, used_margin, available_margin)`
- `separator(title)`
- `get_stats()`
- `format(record)`
- `format(record)`

### ✅ `trading_bot\models.py`

**Классы:**

- `OrderSide` (3 методов)
  - `opposite(self)`
    *Противоположная сторона*
  - `emoji(self)`
  - `name_ru(self)`
- `SignalType` (1 методов)
  - `emoji(self)`
- `MarginLevel` (0 методов)
- `SignalResult` (3 методов)
  - `signal_type(self)`
  - `confidence(self)`
    *Уверенность сигнала в процентах (0-100)*
  - `to_dict(self)`
- `TradeResult` (3 методов)
  - `holding_minutes(self)`
    *Время удержания в минутах*
  - `is_profitable(self)`
  - `to_dict(self)`
- `StockAnalysis` (3 методов)
  - `side(self)`
    *Определение стороны на основе скора*
  - `signal_strength(self)`
    *Сила сигнала: слабый, средний, сильный*
  - `to_dict(self)`
- `StockCandidate` (3 методов)
  - `quantity(self)`
    *Количество акций в лоте*
  - `ticker_display(self)`
    *Отображаемый тикер (fallback на FIGI)*
  - `to_dict(self)`
- `Position` (11 методов)
  - `__post_init__(self)`
  - `current_profit_pct(current_price)`
    *Текущая прибыль в процентах*
  - `current_profit_amount(current_price)`
    *Текущая прибыль в деньгах*
  - `update_high_low(current_price)`
    *Обновление максимума/минимума для трейлинг-стопа*
  - `hold_minutes(self)`
    *Время удержания позиции в минутах*
  - `hold_hours(self)`
    *Время удержания в часах*
  - `position_value(self)`
    *Текущая стоимость позиции*
  - `get_trailing_stop_price(current_price)`
    *Расчёт цены трейлинг-стопа*
  - `should_trailing_stop(current_price)`
    *Проверка, нужно ли активировать трейлинг-стоп*
  - `should_timeout(max_minutes)`
    *Проверка таймаута*
  - `to_dict(self)`
- `MarketConditions` (6 методов)
  - `is_high_volatility(self)`
  - `is_low_volatility(self)`
  - `is_bull_trend(self)`
  - `is_bear_trend(self)`
  - `volume_confirmation(self)`
  - `to_dict(self)`
- `PortfolioStats` (5 методов)
  - `margin_level(self)`
    *Уровень маржинального риска*
  - `is_margin_safe(self)`
  - `is_critical(self)`
  - `utilization_pct(self)`
  - `to_dict(self)`
- `OrderInfo` (4 методов)
  - `is_filled(self)`
  - `is_cancelled(self)`
  - `is_active(self)`
  - `to_dict(self)`
- `ShortValidationResult` (3 методов)
  - `can_open(self)`
    *Алиас для is_valid*
  - `should_use_limit(self)`
    *Нужно ли использовать лимитную заявку*
  - `to_dict(self)`

**Функции:**

- `now_msk()`
- `ensure_tz(dt)`
- `calculate_pnl(entry, exit_price, quantity, side)`
- `calculate_pnl_with_commission(entry, exit_price, quantity, side, commission_pct)`
- `validate_price(price, min_price, max_price)`
- `validate_quantity(quantity, lot, min_quantity)`
- `calculate_sltp(entry_price, side, take_profit_pct, stop_loss_pct)`
- `opposite()`
- `emoji()`
- `name_ru()`
- `emoji()`
- `signal_type()`
- `confidence()`
- `to_dict()`
- `holding_minutes()`
- `is_profitable()`
- `to_dict()`
- `side()`
- `signal_strength()`
- `to_dict()`
- `quantity()`
- `ticker_display()`
- `to_dict()`
- `__post_init__()`
- `current_profit_pct(current_price)`
- `current_profit_amount(current_price)`
- `update_high_low(current_price)`
- `hold_minutes()`
- `hold_hours()`
- `position_value()`
- `get_trailing_stop_price(current_price)`
- `should_trailing_stop(current_price)`
- `should_timeout(max_minutes)`
- `to_dict()`
- `is_high_volatility()`
- `is_low_volatility()`
- `is_bull_trend()`
- `is_bear_trend()`
- `volume_confirmation()`
- `to_dict()`
- `margin_level()`
- `is_margin_safe()`
- `is_critical()`
- `utilization_pct()`
- `to_dict()`
- `is_filled()`
- `is_cancelled()`
- `is_active()`
- `to_dict()`
- `can_open()`
- `should_use_limit()`
- `to_dict()`

### ✅ `trading_bot\monitoring\health_monitor.py`

**Классы:**

- `HealthMonitor` (8 методов)
  - `__init__(components, check_interval)`
  - `async start(self)`
    *Запуск мониторинга*
  - `async stop(self)`
    *Остановка мониторинга*
  - `async _monitor_loop(self)`
    *Основной цикл мониторинга*
  - `async check_all(self)`
    *Проверка всех компонентов*
  - `async _check_component(name, component)`
    *Проверка одного компонента*
  - `get_status(self)`
    *Текущий статус (кэшированный)*
  - `is_healthy(self)`
    *Общее здоровье системы*

**Функции:**

- `__init__(components, check_interval)`
- `get_status()`
- `is_healthy()`

### ✅ `trading_bot\monitoring\memory_monitor.py`

**Классы:**

- `MemoryMonitor` (3 методов)
  - `__init__(warning_threshold_mb)`
  - `get_usage_mb(self)`
    *Получение использования памяти в MB*
  - `log_usage(self)`
    *Логирование использования памяти*

**Функции:**

- `__init__(warning_threshold_mb)`
- `get_usage_mb()`
- `log_usage()`

### ✅ `trading_bot\monitoring\metrics_collector.py`

**Классы:**

- `PrometheusMetrics` (11 методов)
  - `__init__(port, enabled)`
  - `start_server(self)`
    *Запуск HTTP сервера для метрик*
  - `update_bot_status(running)`
  - `update_bot_config(key, value)`
  - `update_uptime(start_time)`
  - `update_portfolio(total, available, positions)`
  - `update_margin_rate(margin_rate)`
  - `update_cycle_count(cycle)`
  - `update_daily_pnl(pnl)`
  - `increment_errors(count)`
  - `update_system_metrics(self)`

**Функции:**

- `__init__(port, enabled)`
- `start_server()`
- `update_bot_status(running)`
- `update_bot_config(key, value)`
- `update_uptime(start_time)`
- `update_portfolio(total, available, positions)`
- `update_margin_rate(margin_rate)`
- `update_cycle_count(cycle)`
- `update_daily_pnl(pnl)`
- `increment_errors(count)`
- `update_system_metrics()`

### ✅ `trading_bot\monitoring\prometheus_metrics.py`

**Классы:**

- `PrometheusMetrics` (15 методов)
  - `__new__(self)`
  - `__init__(port, enabled)`
  - `_init_metrics(self)`
    *Инициализация всех метрик*
  - `start_server(self)`
    *Запуск HTTP сервера для Prometheus*
  - `update_bot_status(running)`
  - `update_uptime(start_time)`
  - `increment_errors(count)`
  - `update_portfolio(value, cash, positions_count)`
  - `update_margin_rate(rate)`
  - `update_daily_pnl(pnl)`
  - `update_cycle_count(count)`
  - `record_trade(direction, volume)`
  - `record_api_request(latency, success)`
  - `update_system_metrics(self)`
  - `get_metrics_summary(self)`

**Функции:**

- `_get_logger()`
- `info(msg)`
- `error(msg)`
- `debug(msg)`
- `__new__()`
- `__init__(port, enabled)`
- `_init_metrics()`
- `start_server()`
- `update_bot_status(running)`
- `update_uptime(start_time)`
- `increment_errors(count)`
- `update_portfolio(value, cash, positions_count)`
- `update_margin_rate(rate)`
- `update_daily_pnl(pnl)`
- `update_cycle_count(count)`
- `record_trade(direction, volume)`
- `record_api_request(latency, success)`
- `update_system_metrics()`
- `get_metrics_summary()`
- `noop()`

### ✅ `trading_bot\monitoring\watchdog.py`

**Классы:**

- `Watchdog` (7 методов)
  - `__init__(bot, check_interval, max_idle_cycles, max_memory_mb, max_cpu_percent)`
  - `start(self)`
    *Запуск надзирателя*
  - `stop(self)`
    *Остановка надзирателя*
  - `_watchdog_loop(self)`
    *Основной цикл надзирателя*
  - `_check_bot_health(self)`
    *Проверка здоровья бота*
  - `_restart_bot(reason)`
    *Принудительный перезапуск бота*
  - `get_stats(self)`
    *Получение статистики надзирателя*

**Функции:**

- `__init__(bot, check_interval, max_idle_cycles, max_memory_mb, max_cpu_percent)`
- `start()`
- `stop()`
- `_watchdog_loop()`
- `_check_bot_health()`
- `_restart_bot(reason)`
- `get_stats()`
- `do_restart()`

### ✅ `trading_bot\risk\capital_manager.py`

**Классы:**

- `PositionInfo` (0 методов)
- `CapitalManager` (9 методов)
  - `__init__(initial_capital)`
  - `update_capital(new_capital)`
    *Обновление текущего капитала*
  - `update_margin_rate(margin_rate)`
    *Обновление ставки маржи*
  - `calculate_position_size(score, volatility, is_short)`
    *Расчёт размера позиции (% от капитала)*
  - `get_max_positions(self)`
    *Динамический лимит позиций*
  - `can_open_position(required_capital, current_positions)`
    *Проверка возможности открытия новой позиции*
  - `record_trade(profit_pct, profit_amount)`
    *Запись результата сделки*
  - `get_stats(self)`
    *Получение статистики*
  - `should_reduce_positions(self)`
    *Проверка, нужно ли уменьшить позиции*

**Функции:**

- `__init__(initial_capital)`
- `update_capital(new_capital)`
- `update_margin_rate(margin_rate)`
- `calculate_position_size(score, volatility, is_short)`
- `get_max_positions()`
- `can_open_position(required_capital, current_positions)`
- `record_trade(profit_pct, profit_amount)`
- `get_stats()`
- `should_reduce_positions()`

### ✅ `trading_bot\risk\circuit_breaker.py`

**Классы:**

- `CircuitBreakerState` (0 методов)
- `CircuitBreaker` (10 методов)
  - `__init__(name, failure_threshold, recovery_timeout, half_open_max_calls)`
  - `state(self)`
    *Получение состояния Circuit Breaker*
  - `failure_count(self)`
  - `can_execute(self)`
    *Проверка, можно ли выполнить операцию*
  - `record_success(self)`
    *Запись успешного выполнения*
  - `record_failure(self)`
    *Запись неудачного выполнения*
  - `reset(self)`
    *Сброс состояния*
  - `get_status(self)`
    *Получение статуса*
  - `__enter__(self)`
  - `__exit__(exc_type, exc_val, exc_tb)`
- `CircuitBreakerRegistry` (5 методов)
  - `__new__(self)`
  - `get(name)`
    *Получение или создание Circuit Breaker*
  - `get_all_status(self)`
    *Статус всех Circuit Breaker*
  - `reset_all(self)`
    *Сброс всех Circuit Breaker*
  - `reset(name)`
    *Сброс конкретного Circuit Breaker*

**Функции:**

- `__init__(name, failure_threshold, recovery_timeout, half_open_max_calls)`
- `state()`
- `failure_count()`
- `can_execute()`
- `record_success()`
- `record_failure()`
- `reset()`
- `get_status()`
- `__enter__()`
- `__exit__(exc_type, exc_val, exc_tb)`
- `__new__()`
- `get(name)`
- `get_all_status()`
- `reset_all()`
- `reset(name)`

### ✅ `trading_bot\risk\daily_loss_limit.py`

**Классы:**

- `DailyLossLimitChecker` (4 методов)
  - `__init__(bot)`
  - `check(self)`
    *Проверка дневного лимита убытка.*
  - `should_close_positions(self)`
    *Проверка, нужно ли закрывать позиции по дневному лимиту.*
  - `is_trading_allowed(self)`
    *Проверка, разрешена ли торговля.*

**Функции:**

- `_get_tbank()`
- `_get_telegram()`
- `__init__(bot)`
- `check()`
- `should_close_positions()`
- `is_trading_allowed()`

### ✅ `trading_bot\risk\margin_guard.py`

**Классы:**

- `MarginGuard` (3 методов)
  - `__init__(bot)`
  - `check_safety(self)`
    *Проверка безопасности маржи - автоматическая защита*
  - `get_margin_status(self)`
    *Получение статуса маржинальной торговли*

**Функции:**

- `_get_tbank()`
- `_get_telegram()`
- `__init__(bot)`
- `check_safety()`
- `get_margin_status()`

### ✅ `trading_bot\risk\portfolio_rebalancer.py`

**Классы:**

- `RebalanceAction` (0 методов)
- `PortfolioRebalancer` (11 методов)
  - `__init__(capital_manager, bot)`
  - `start(self)`
    *Запуск фоновой ребалансировки*
  - `stop(self)`
    *Остановка ребалансировки*
  - `_rebalance_loop(self)`
    *Фоновый цикл ребалансировки*
  - `check_and_rebalance(self)`
    *Проверка и ребалансировка портфеля*
  - `_get_current_positions(self)`
    *Получение текущих позиций с расчётом P&L*
  - `_check_position_limits(pos)`
    *Проверка лимитов позиции*
  - `_execute_action(action)`
    *Выполнение действия ребалансировки*
  - `_reduce_all_positions(self)`
    *Уменьшение всех позиций при высокой марже*
  - `_get_ticker_by_figi(figi)`
    *Получение тикера по FIGI*
  - `get_stats(self)`
    *Получение статистики ребалансировки*

**Функции:**

- `get_portfolio_rebalancer(capital_manager, bot)`
- `__init__(capital_manager, bot)`
- `start()`
- `stop()`
- `_rebalance_loop()`
- `check_and_rebalance()`
- `_get_current_positions()`
- `_check_position_limits(pos)`
- `_execute_action(action)`
- `_reduce_all_positions()`
- `_get_ticker_by_figi(figi)`
- `get_stats()`

### ✅ `trading_bot\risk\position_manager.py`

**Классы:**

- `IcebergOrderManager` (6 методов)
  - `__init__(bot)`
  - `async place_iceberg_order(ticker, figi, direction, total_quantity, visible_quantity, price, order_type)`
    *Размещение айсберг-заявки*
  - `async _refill_iceberg(iceberg_id)`
    *Фоновое дозаполнение айсберг-заявки*
  - `async _get_min_lot(figi)`
    *Получение минимального лота*
  - `get_iceberg_status(self)`
    *Статус всех айсберг-заявок*
  - `cancel_iceberg(iceberg_id)`
    *Отмена айсберг-заявки*
- `TrailingStopManager` (6 методов)
  - `__init__(bot)`
  - `async set_trailing_stop(ticker, figi, quantity, trailing_percent, current_price)`
    *Установка трейлинг-стопа*
  - `async _monitor_trailing_stop(trailing_id)`
    *Мониторинг трейлинг-стопа*
  - `get_trailing_status(self)`
    *Статус всех трейлинг-стопов*
  - `cancel_trailing_stop(trailing_id)`
    *Отмена трейлинг-стопа*
  - `async set_chebotarev_trailing_stop(ticker, figi, quantity, current_price, prev_bar_low, prev_bar_high, side)`
    *Скользящий стоп-лосс по книге Чеботарева (правило 5).*
- `DrawdownTracker` (8 методов)
  - `__init__(bot)`
  - `update_equity(current_equity)`
    *Обновление текущей эквити и проверка просадки.*
  - `check(self)`
    *Проверка текущей просадки (совместимость с bot.py)*
  - `add_point(value)`
    *Добавление точки эквити (совместимость с bot.py)*
  - `get_max_drawdown(self)`
    *Получение максимальной просадки*
  - `check_timeframe_drawdown(timeframe, pnl)`
    *Проверка просадки по тайм-фрейму (из книги).*
  - `get_timeframe_status(self)`
    *Статус всех тайм-фреймов*
  - `reset(self)`
    *Сброс трекера*
- `PositionManager` (39 методов)
  - `__init__(self)`
    *Инициализация менеджера позиций*
  - `init_advanced_managers(bot)`
    *Обновление ссылок на TradingBot в менеджерах*
  - `_round_price_for_order(price, figi)`
    *Округление цены до 2 знаков после запятой*
  - `set_trading_bot(trading_bot)`
    *Устанавливает ссылку на TradingBot*
  - `is_temp_skipped(figi)`
    *Проверяет, не заблокирована ли акция временно*
  - `is_temp_blacklisted(figi)`
    *Проверка в чёрном списке*
  - `add_temp_skip(figi, minutes)`
    *Добавление во временную блокировку*
  - `add_to_blacklist(figi, minutes)`
    *Добавление в чёрный список*
  - `add_position(figi, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop, ticker)`
    *Добавление позиции с автоматической установкой стоп-приказов*
  - `remove_position(figi)`
    *Удаление позиции*
  - `get_position(figi)`
    *Получение позиции*
  - `get_all_positions(self)`
    *Получение всех позиций*
  - `sync_with_broker(self)`
    *Синхронизация с брокером — НЕ УДАЛЯЕМ позиции при синхрониза*
  - `_get_positions_with_pnl(self)`
    *Получение списка позиций с расчётом P&L*
  - `can_open_new_position(available_funds, total_capital)`
    *Проверка возможности открытия новой позиции.*
  - `print_protection_status(self)`
    *Вывод статуса всех защитных механизмов*
  - `manage_long_position(position, current_price)`
    *Управление LONG позицией С ТРЕКЕРОМ ПРОСАДКИ*
  - `_get_timeout_for_position(position, profit_pct)`
    *Рассчитывает таймаут для позиции в зависимости от прибыли и *
  - `_cancel_stop_orders(position)`
    *Отмена стоп-приказов перед закрытием позиции*
  - `_is_otc_instrument(figi)`
    *Проверка OTC инструмента (внебиржевой)*
  - `manage_short_position(position, current_price)`
    *Управление SHORT позицией с частичным закрытием при таймауте*
  - `_close_position(position, current_price, reason, profit_pct)`
    *Закрытие позиции с проверкой достаточности средств и обработ*
  - `check_all_positions(self)`
    *Проверка всех открытых позиций*
  - `emergency_close_worst_positions(max_to_close)`
    *Аварийное закрытие самых убыточных позиций*
  - `emergency_close_all_positions(self)`
    *Аварийное закрытие всех позиций*
  - `check_critical_margin(self)`
    *Проверка критической маржи*
  - `cleanup_expired_skips(self)`
    *Очистка просроченных временных блокировок*
  - `get_skip_remaining_seconds(figi)`
    *Сколько секунд осталось до разблокировки*
  - `get_all_blocked(self)`
    *Получить все заблокированные инструменты*
  - `clear_all_skips(self)`
    *Очистить ВСЕ блокировки*
  - `_get_ticker_by_figi(figi)`
    *Получение тикера по FIGI*
  - `close_position(figi, quantity)`
    *Публичный метод для закрытия конкретной позиции*
  - `set_stop_loss(figi, side, stop_price, max_attempts)`
    *Установка стоп-лосса через API брокера с повторными попыткам*
  - `set_take_profit(figi, side, take_profit_price, max_attempts)`
    *Установка тейк-профита через API брокера с повторными попытк*
  - `is_trading_allowed(figi)`
    *Проверка, можно ли торговать инструментом прямо сейчас*
  - `is_margin_trading_allowed(self)`
    *Проверка, включена ли маржинальная торговля*
  - `add_temp_skip_adaptive(figi, error_code, minutes)`
    *Добавление временной блокировки с анализом ошибки*
  - `apply_three_rules(available_funds, total_capital)`
    *Проверка трёх правил успешного трейдера.*
  - `get_position_status_summary(self)`
    *Получение сводки по всем позициям с учётом просадки*
- `DummyBot` (0 методов)

**Функции:**

- `_get_tbank()`
- `_get_telegram()`
- `__init__(bot)`
- `get_iceberg_status()`
- `cancel_iceberg(iceberg_id)`
- `__init__(bot)`
- `get_trailing_status()`
- `cancel_trailing_stop(trailing_id)`
- `__init__(bot)`
- `update_equity(current_equity)`
- `check()`
- `add_point(value)`
- `get_max_drawdown()`
- `check_timeframe_drawdown(timeframe, pnl)`
- `get_timeframe_status()`
- `reset()`
- `__init__()`
- `init_advanced_managers(bot)`
- `_round_price_for_order(price, figi)`
- `set_trading_bot(trading_bot)`
- `is_temp_skipped(figi)`
- `is_temp_blacklisted(figi)`
- `add_temp_skip(figi, minutes)`
- `add_to_blacklist(figi, minutes)`
- `add_position(figi, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop, ticker)`
- `remove_position(figi)`
- `get_position(figi)`
- `get_all_positions()`
- `sync_with_broker()`
- `_get_positions_with_pnl()`
- `can_open_new_position(available_funds, total_capital)`
- `print_protection_status()`
- `manage_long_position(position, current_price)`
- `_get_timeout_for_position(position, profit_pct)`
- `_cancel_stop_orders(position)`
- `_is_otc_instrument(figi)`
- `manage_short_position(position, current_price)`
- `_close_position(position, current_price, reason, profit_pct)`
- `check_all_positions()`
- `emergency_close_worst_positions(max_to_close)`
- `emergency_close_all_positions()`
- `check_critical_margin()`
- `cleanup_expired_skips()`
- `get_skip_remaining_seconds(figi)`
- `get_all_blocked()`
- `clear_all_skips()`
- `_get_ticker_by_figi(figi)`
- `close_position(figi, quantity)`
- `set_stop_loss(figi, side, stop_price, max_attempts)`
- `set_take_profit(figi, side, take_profit_price, max_attempts)`
- `is_trading_allowed(figi)`
- `is_margin_trading_allowed()`
- `add_temp_skip_adaptive(figi, error_code, minutes)`
- `apply_three_rules(available_funds, total_capital)`
- `get_position_status_summary()`

### ✅ `trading_bot\risk\position_manager_refactored.py`

**Классы:**

- `PositionRegistry` (11 методов)
  - `__init__(self)`
  - `add(position)`
    *Добавление позиции*
  - `remove(figi)`
    *Удаление позиции*
  - `get(figi)`
    *Получение позиции*
  - `get_all(self)`
    *Получение всех позиций*
  - `count(self)`
    *Количество позиций*
  - `clear(self)`
    *Очистка всех позиций*
  - `is_temp_skipped(figi)`
    *Проверка временной блокировки*
  - `add_temp_skip(figi, minutes)`
    *Добавление временной блокировки*
  - `is_blacklisted(figi)`
    *Проверка черного списка*
  - `add_to_blacklist(figi, minutes)`
    *Добавление в черный список*
- `StopOrderManager` (5 методов)
  - `__init__(bot)`
  - `set_stop_loss(figi, side, stop_price, quantity)`
    *Установка стоп-лосса*
  - `set_take_profit(figi, side, tp_price, quantity)`
    *Установка тейк-профита*
  - `cancel_stop_loss(figi)`
    *Отмена стоп-лосса*
  - `cancel_take_profit(figi)`
    *Отмена тейк-профита*
- `PositionRiskController` (3 методов)
  - `__init__(bot)`
  - `check_position(position, current_price)`
    *Проверка позиции на риски*
  - `should_close_all(positions)`
    *Проверка, нужно ли закрыть все позиции*
- `DrawdownTracker` (4 методов)
  - `__init__(bot)`
  - `update_equity(current_equity)`
    *Обновление эквити*
  - `get_max_drawdown(self)`
    *Получение максимальной просадки*
  - `check_timeframe_drawdown(timeframe, pnl)`
    *Проверка просадки по тайм-фрейму*
- `PositionManagerRefactored` (8 методов)
  - `__init__(bot)`
  - `add_position(figi, ticker, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop)`
    *Добавление позиции*
  - `remove_position(figi)`
    *Удаление позиции*
  - `get_position(figi)`
    *Получение позиции*
  - `get_all_positions(self)`
    *Получение всех позиций*
  - `check_all_positions(self)`
    *Проверка всех позиций*
  - `_set_stop_orders(position)`
    *Установка стоп-приказов для позиции*
  - `_close_position(position, current_price, reason)`
    *Закрытие позиции*

**Функции:**

- `__init__()`
- `add(position)`
- `remove(figi)`
- `get(figi)`
- `get_all()`
- `count()`
- `clear()`
- `is_temp_skipped(figi)`
- `add_temp_skip(figi, minutes)`
- `is_blacklisted(figi)`
- `add_to_blacklist(figi, minutes)`
- `__init__(bot)`
- `set_stop_loss(figi, side, stop_price, quantity)`
- `set_take_profit(figi, side, tp_price, quantity)`
- `cancel_stop_loss(figi)`
- `cancel_take_profit(figi)`
- `__init__(bot)`
- `check_position(position, current_price)`
- `should_close_all(positions)`
- `__init__(bot)`
- `update_equity(current_equity)`
- `get_max_drawdown()`
- `check_timeframe_drawdown(timeframe, pnl)`
- `__init__(bot)`
- `add_position(figi, ticker, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop)`
- `remove_position(figi)`
- `get_position(figi)`
- `get_all_positions()`
- `check_all_positions()`
- `_set_stop_orders(position)`
- `_close_position(position, current_price, reason)`

### ✅ `trading_bot\risk\short_controller.py`

**Классы:**

- `ShortController` (5 методов)
  - `__init__(bot)`
  - `check_short_availability(total_capital)`
    *Проверка доступности SHORT торговли.*
  - `can_open_short(total_capital)`
    *Проверка, можно ли открывать SHORT позицию.*
  - `get_status_message(self)`
    *Получение человекочитаемого статуса SHORT*
  - `auto_disable(total_capital)`
    *Автоматическое отключение SHORT.*

**Функции:**

- `_get_tbank()`
- `_get_telegram()`
- `__init__(bot)`
- `check_short_availability(total_capital)`
- `can_open_short(total_capital)`
- `get_status_message()`
- `auto_disable(total_capital)`

### ✅ `trading_bot\scripts\update_fundamental.py`

### ✅ `trading_bot\telegram\telegram_bot.py`

**Классы:**

- `OrderState` (0 методов)
- `TelegramBot` (30 методов)
  - `__init__(trading_bot)`
  - `_send_message(message, parse_mode)`
  - `_get_user_state(chat_id)`
  - `_clear_user_state(chat_id)`
  - `get_reply_menu_buttons(self)`
  - `send_reply_menu(chat_id)`
  - `_show_settings_menu(chat_id)`
  - `process_settings_input(chat_id, text)`
  - `_process_setting_value(chat_id, text)`
  - `get_status_text(chat_id)`
  - `get_balance_text(self)`
  - `get_positions_text(self)`
  - `get_portfolio_text(self)`
  - `get_pnl_text(self)`
  - `get_margin_text(self)`
  - `get_config_text(self)`
  - `get_help_text(self)`
  - `start_buy_flow(chat_id)`
  - `start_sell_flow(chat_id)`
  - `process_ticker_input(chat_id, ticker)`
  - `process_quantity_input(chat_id, quantity_str)`
  - `process_price_input(chat_id, price_str)`
  - `execute_order(chat_id)`
  - `cancel_order(chat_id)`
  - `close_all_positions(chat_id)`
  - `clear_validation_cache(self)`
  - `process_command(command, chat_id)`
  - `start(self)`
  - `_background_worker(self)`
    *Фоновый поток для поддержания активности*
  - `stop(self)`

**Функции:**

- `_get_telegram()`
- `_get_tbank()`
- `now_msk()`
- `init_telegram_bot(trading_bot)`
- `__init__(trading_bot)`
- `_send_message(message, parse_mode)`
- `_get_user_state(chat_id)`
- `_clear_user_state(chat_id)`
- `get_reply_menu_buttons()`
- `send_reply_menu(chat_id)`
- `_show_settings_menu(chat_id)`
- `process_settings_input(chat_id, text)`
- `_process_setting_value(chat_id, text)`
- `get_status_text(chat_id)`
- `get_balance_text()`
- `get_positions_text()`
- `get_portfolio_text()`
- `get_pnl_text()`
- `get_margin_text()`
- `get_config_text()`
- `get_help_text()`
- `start_buy_flow(chat_id)`
- `start_sell_flow(chat_id)`
- `process_ticker_input(chat_id, ticker)`
- `process_quantity_input(chat_id, quantity_str)`
- `process_price_input(chat_id, price_str)`
- `execute_order(chat_id)`
- `cancel_order(chat_id)`
- `close_all_positions(chat_id)`
- `clear_validation_cache()`
- `process_command(command, chat_id)`
- `start()`
- `_background_worker()`
- `stop()`

### ✅ `trading_bot\telegram\telegram_notifier.py`

**Классы:**

- `TelegramNotifier` (19 методов)
  - `__init__(self)`
  - `_init_connection(self)`
    *Инициализация соединения с Telegram API*
  - `_start_worker(self)`
    *Запуск фонового worker'а*
  - `_worker(self)`
    *Фоновый worker для отправки сообщений*
  - `_send_sync(message, parse_mode)`
    *Синхронная отправка сообщения*
  - `_send_reply_keyboard_sync(chat_id, text, buttons)`
    *Синхронная отправка Reply Keyboard*
  - `send_message(message, parse_mode)`
    *Асинхронная отправка сообщения*
  - `send_async(message, parse_mode)`
    *Алиас для send_message*
  - `send_reply_keyboard(chat_id, text, buttons)`
    *Асинхронная отправка Reply Keyboard*
  - `send_warning(message)`
  - `send_success(message)`
  - `send_error(message)`
  - `send_info(message)`
  - `send_trade_opened(side, name, quantity, price)`
  - `send_trade_closed(side, reason, profit_pct, profit_amount)`
  - `send_startup(total_capital, min_trade_amount, stop_loss_pct)`
  - `send_shutdown(self)`
  - `stop(self)`
    *Остановка сервиса*
  - `send(message, parse_mode)`
    *Алиас для send_message*

**Функции:**

- `get_telegram_notifier()`
- `__init__()`
- `_init_connection()`
- `_start_worker()`
- `_worker()`
- `_send_sync(message, parse_mode)`
- `_send_reply_keyboard_sync(chat_id, text, buttons)`
- `send_message(message, parse_mode)`
- `send_async(message, parse_mode)`
- `send_reply_keyboard(chat_id, text, buttons)`
- `send_warning(message)`
- `send_success(message)`
- `send_error(message)`
- `send_info(message)`
- `send_trade_opened(side, name, quantity, price)`
- `send_trade_closed(side, reason, profit_pct, profit_amount)`
- `send_startup(total_capital, min_trade_amount, stop_loss_pct)`
- `send_shutdown()`
- `stop()`
- `send(message, parse_mode)`
- `try_connect()`

### ✅ `trading_bot\telegram\telegram_polling.py`

**Функции:**

- `now_msk()`
- `get_bot_token()`
- `get_chat_id()`
- `send_message(chat_id, text, parse_mode)`
- `send_reply_keyboard(chat_id)`
- `send_status_message(chat_id)`
- `send_balance_message(chat_id)`
- `send_positions_message(chat_id)`
- `send_pnl_message(chat_id)`
- `send_margin_message(chat_id)`
- `send_portfolio_message(chat_id)`
- `send_help_message(chat_id)`
- `send_service_message(chat_id)`
- `send_settings_message(chat_id)`
- `show_settings_menu(chat_id)`
- `handle_auto_settings(chat_id)`
- `handle_reset_settings(chat_id)`
- `handle_setting_value(chat_id, text)`
- `handle_buy_command(chat_id)`
- `handle_sell_command(chat_id)`
- `handle_ticker_input(chat_id, ticker)`
- `handle_quantity_input(chat_id, quantity_str)`
- `handle_price_input(chat_id, price_str)`
- `handle_confirm_order(chat_id)`
- `handle_cancel(chat_id)`
- `close_all_positions(chat_id)`
- `clear_validation_cache(chat_id)`
- `health_check_message(chat_id)`
- `test_connection_message(chat_id)`
- `process_command(text, chat_id)`
- `polling_loop()`
- `start_polling_in_background()`
- `main()`

### ✅ `trading_bot\telegram\telegram_proxy.py`

**Классы:**

- `TelegramProxyDetector` (4 методов)
  - `__init__(bot_token)`
  - `_check_api(self)`
    *Быстрая проверка доступности API*
  - `should_use_telegram(self)`
    *Проверка, доступен ли Telegram API*
  - `get_session(self)`
    *Получение сессии*

**Функции:**

- `get_telegram_detector(bot_token)`
- `__init__(bot_token)`
- `_check_api()`
- `should_use_telegram()`
- `get_session()`

### ✅ `trading_bot\tests\test_weekend_trading.py`

**Классы:**

- `WeekendTradingTest` (12 методов)
  - `__init__(live_mode)`
  - `run(self)`
    *Запуск всех тестов.*
  - `_test_is_weekend(self)`
    *Проверка определения выходного дня.*
  - `_is_weekend_trading_allowed(self)`
    *Проверка, разрешена ли торговля в данный момент (включая вых*
  - `_test_weekend_schedule(self)`
    *Проверка расписания торгов в выходные.*
  - `_test_api_availability(self)`
    *Проверка доступности API в выходные.*
  - `_test_instrument_list(self)`
    *Проверка списка инструментов для выходной сессии.*
  - `_test_price_fetching(self)`
    *Проверка получения цен в выходные.*
  - `_test_trading_status(self)`
    *Проверка торгового статуса инструментов в выходные.*
  - `_test_place_order(self)`
    *Проверка отправки заявки (реальный режим).*
  - `_print_summary(self)`
    *Вывод сводки результатов.*
  - `_save_results(self)`
    *Сохранение результатов в файл.*

**Функции:**

- `main()`
- `__init__(live_mode)`
- `run()`
- `_test_is_weekend()`
- `_is_weekend_trading_allowed()`
- `_test_weekend_schedule()`
- `_test_api_availability()`
- `_test_instrument_list()`
- `_test_price_fetching()`
- `_test_trading_status()`
- `_test_place_order()`
- `_print_summary()`
- `_save_results()`

### ✅ `trading_bot\trading\order_placement.py`

**Классы:**

- `OrderPlacement` (4 методов)
  - `__init__(bot)`
  - `place_market_order(figi, quantity, side)`
    *Размещение рыночного ордера с confirm_margin_trade*
  - `place_limit_order(figi, quantity, side, price)`
    *Размещение лимитного ордера с confirm_margin_trade*
  - `cancel_all_orders(self)`
    *Отмена всех активных заявок*

**Функции:**

- `_get_tbank()`
- `__init__(bot)`
- `place_market_order(figi, quantity, side)`
- `place_limit_order(figi, quantity, side, price)`
- `cancel_all_orders()`

### ✅ `trading_bot\trading\position_closer.py`

**Классы:**

- `PositionCloser` (16 методов)
  - `__init__(bot)`
  - `sync_existing_positions(self)`
    *Синхронизация существующих позиций с менеджером*
  - `close_position(figi, quantity)`
    *Закрытие конкретной позиции*
  - `close_all_positions(self)`
    *Закрытие всех позиций*
  - `close_all_positions_forced(session, minutes_left)`
    *Принудительное закрытие всех позиций перед закрытием сессии*
  - `emergency_close_all(self)`
    *Аварийное закрытие всех позиций*
  - `emergency_close_shorts(self)`
    *Аварийное закрытие только SHORT позиций*
  - `close_profitable_positions(self)`
    *Закрытие прибыльных позиций*
  - `close_losing_positions(self)`
    *Закрытие убыточных позиций*
  - `close_by_pnl_threshold(max_loss)`
    *Закрытие позиций при превышении порога убытка*
  - `_get_lot(figi)`
    *Получение лота для инструмента*
  - `_remove_position(figi)`
    *Удаление позиции из менеджера*
  - `_update_position_quantity(figi, new_quantity)`
    *Обновление количества позиции*
  - `_round_price(price)`
    *Округление цены до шага*
  - `_emergency_close_short(figi, quantity, ticker, is_critical)`
    *Аварийное закрытие одной SHORT позиции*
  - `_emergency_close_long(figi, quantity, ticker)`
    *Аварийное закрытие одной LONG позиции*

**Функции:**

- `_get_tbank()`
- `_get_telegram()`
- `_get_position_manager()`
- `__init__(bot)`
- `sync_existing_positions()`
- `close_position(figi, quantity)`
- `close_all_positions()`
- `close_all_positions_forced(session, minutes_left)`
- `emergency_close_all()`
- `emergency_close_shorts()`
- `close_profitable_positions()`
- `close_losing_positions()`
- `close_by_pnl_threshold(max_loss)`
- `_get_lot(figi)`
- `_remove_position(figi)`
- `_update_position_quantity(figi, new_quantity)`
- `_round_price(price)`
- `_emergency_close_short(figi, quantity, ticker, is_critical)`
- `_emergency_close_long(figi, quantity, ticker)`

### ✅ `trading_bot\trading\position_opener.py`

**Классы:**

- `PositionOpener` (18 методов)
  - `__init__(bot)`
  - `_check_existing_position(figi, ticker)`
    *Проверка: нет ли уже позиции по этому тикеру*
  - `_check_pending(pending_dict, key, stock_name)`
    *Проверка на дублирование заявки*
  - `_adjust_to_lot(quantity, lot)`
    *Корректировка количества для кратности лоту*
  - `_calculate_long_quantity(stock, quantity, available, available_margin)`
    *Расчёт оптимального количества для LONG позиции*
  - `_calculate_short_quantity(stock, quantity, available, available_margin)`
    *Расчёт оптимального количества для SHORT позиции*
  - `_add_temp_skip(figi, error_code, minutes)`
    *Добавление временной блокировки*
  - `_add_temp_skip_adaptive(figi, error_code, minutes)`
    *Адаптивная временная блокировка*
  - `_register_position(stock, quantity, side, timeframe)`
    *Регистрация позиции с единым параметром риска*
  - `_check_trading_status(figi, ticker)`
    *ПРОВЕРКА ТОРГОВОГО СТАТУСА ПЕРЕД ЗАЯВКОЙ*
  - `_is_instrument_ready_for_trading(figi, ticker)`
    *Единая проверка готовности инструмента к торговле*
  - `open_long_market(stock, quantity)`
    *Открытие LONG позиции с проверкой защитных механизмов*
  - `open_short_market(stock, quantity)`
    *Открытие SHORT позиции с проверкой защитных механизмов*
  - `_validate_short(stock, quantity)`
    *Комплексная валидация SHORT.*
  - `_check_protection_before_open(stock)`
    *Проверка всех защитных механизмов перед открытием позиции.*
  - `get_protection_status(self)`
    *Получение статуса всех защитных механизмов.*
  - `print_protection_status(self)`
    *Вывод статуса защиты в консоль*
  - `_calculate_tf_allocation(multi_tf_result, total_capital)`
    *Распределение капитала между тайм-фреймами.*

**Функции:**

- `_get_tbank()`
- `_get_telegram()`
- `__init__(bot)`
- `_check_existing_position(figi, ticker)`
- `_check_pending(pending_dict, key, stock_name)`
- `_adjust_to_lot(quantity, lot)`
- `_calculate_long_quantity(stock, quantity, available, available_margin)`
- `_calculate_short_quantity(stock, quantity, available, available_margin)`
- `_add_temp_skip(figi, error_code, minutes)`
- `_add_temp_skip_adaptive(figi, error_code, minutes)`
- `_register_position(stock, quantity, side, timeframe)`
- `_check_trading_status(figi, ticker)`
- `_is_instrument_ready_for_trading(figi, ticker)`
- `open_long_market(stock, quantity)`
- `open_short_market(stock, quantity)`
- `_validate_short(stock, quantity)`
- `_check_protection_before_open(stock)`
- `get_protection_status()`
- `print_protection_status()`
- `_calculate_tf_allocation(multi_tf_result, total_capital)`

### ✅ `trading_bot\trading\position_sizer.py`

**Классы:**

- `PositionSizer` (7 методов)
  - `__init__(bot)`
  - `init_capital_manager(total_capital)`
    *Инициализация менеджера капитала*
  - `calculate(stock, available_funds, score)`
    *Расчёт размера позиции с учётом стороны и силы сигнала*
  - `_calculate_long(stock, available_funds, score)`
    *Расчёт размера LONG позиции - С УЧЁТОМ МАРЖИ*
  - `_calculate_short(stock, available_funds, score)`
    *Расчёт размера SHORT позиции - С ПРОВЕРКОЙ СРЕДСТВ ДЛЯ ЗАКРЫ*
  - `_get_volatility(ticker)`
    *Получение волатильности для инструмента*
  - `_get_minutes_to_end(self)`
    *Получение минут до конца сессии*

**Функции:**

- `_get_tbank()`
- `__init__(bot)`
- `init_capital_manager(total_capital)`
- `calculate(stock, available_funds, score)`
- `_calculate_long(stock, available_funds, score)`
- `_calculate_short(stock, available_funds, score)`
- `_get_volatility(ticker)`
- `_get_minutes_to_end()`

### ✅ `trading_bot\trading\pre_market_trader.py`

**Классы:**

- `TradingSession` (0 методов)
- `PreMarketOrder` (0 методов)
- `PreMarketTrader` (18 методов)
  - `__init__(bot)`
  - `get_current_session(self)`
    *Определение текущей торговой сессии*
  - `is_pre_market_time(self)`
  - `is_main_session(self)`
  - `is_evening_session(self)`
  - `can_trade_now(self)`
  - `load_pre_market_tickers(self)`
    *Загрузка тикеров для pre-market из CSV*
  - `_update_dynamic_params(total_capital)`
    *Обновление динамических параметров под капитал*
  - `async analyze_pre_market_candidates(limit)`
    *Полный анализ кандидатов для pre-market*
  - `_generate_reason(analysis, final_score, fundamental_data)`
    *Генерация понятного объяснения сигнала*
  - `async create_pre_market_plan(self)`
    *Создание pre-market плана на день*
  - `async place_pre_market_orders(self)`
    *Размещение pre-market ордеров*
  - `async monitor_orders(self)`
    *Мониторинг активных ордеров - с правильной обработкой остано*
  - `async start(self)`
    *Запуск PreMarketTrader*
  - `async stop(self)`
    *Остановка PreMarketTrader с корректной отменой задач*
  - `get_stats(self)`
    *Статистика*
  - `get_filled_orders_summary(self)`
    *Сводка по исполненным ордерам*
  - `_should_open_position(ticker, figi)`
    *Проверка, можно ли открывать позицию по этому тикеру*

**Функции:**

- `__init__(bot)`
- `get_current_session()`
- `is_pre_market_time()`
- `is_main_session()`
- `is_evening_session()`
- `can_trade_now()`
- `load_pre_market_tickers()`
- `_update_dynamic_params(total_capital)`
- `_generate_reason(analysis, final_score, fundamental_data)`
- `get_stats()`
- `get_filled_orders_summary()`
- `_should_open_position(ticker, figi)`

### ❌ `trading_bot\trading\trailing_stop.py`

*Ошибка импорта: NameError: name 'List' is not defined*


**Классы:**

- `TrailingStopManager` (6 методов)
  - `__init__(bot)`
  - `add_trailing_stop(figi, activation_price, trailing_pct)`
    *Добавляет трейлинг-стоп*
  - `check_all(self)`
    *Проверяет все трейлинг-стопы*
  - `_check_single(figi, stop)`
    *Проверяет один трейлинг-стоп*
  - `set_chebotarev_trailing_stop(position, current_price, highest_price, atr)`
    *Установка скользящего стопа по книге Чеботарева*
  - `check_chebotarev_stops(positions, prices, atrs)`
    *Проверка всех позиций на срабатывание скользящего стопа по Ч*

**Функции:**

- `__init__(bot)`
- `add_trailing_stop(figi, activation_price, trailing_pct)`
- `check_all()`
- `_check_single(figi, stop)`
- `set_chebotarev_trailing_stop(position, current_price, highest_price, atr)`
- `check_chebotarev_stops(positions, prices, atrs)`

### ✅ `trading_bot\utils\async_utils.py`

**Функции:**

- `run_async(coro)`

### ✅ `trading_bot\utils\figi_resolver.py`

**Классы:**

- `FigiResolver` (4 методов)
  - `__init__(self)`
  - `_get_all_shares(self)`
    *Получение всех акций с кэшированием*
  - `get_figi_by_ticker(ticker)`
    *Получение FIGI по тикеру*
  - `get_ticker_by_figi(figi)`
    *Получение тикера по FIGI*

**Функции:**

- `_get_tbank()`
- `__init__()`
- `_get_all_shares()`
- `get_figi_by_ticker(ticker)`
- `get_ticker_by_figi(figi)`

### ✅ `trading_bot\utils\helpers.py`

**Функции:**

- `safe_float(value, default)`
- `safe_divide(a, b, default)`
- `retry_on_fail(max_retries, delay)`
- `decorator(func)`
- `wrapper()`

### ✅ `trading_bot\utils\memory_utils.py`

**Функции:**

- `get_memory_usage_mb()`
- `trim_caches(bot)`

### ✅ `trading_bot\utils\overnight_manager.py`

**Классы:**

- `OvernightDecision` (0 методов)
- `OvernightManager` (19 методов)
  - `__init__(bot)`
  - `_load_history(self)`
    *Загрузка истории из файла.*
  - `_save_history(self)`
    *Сохранение истории в файл.*
  - `_save_decision_history(decision, ticker, profit_pct)`
    *Сохранение истории решений.*
  - `_get_position_attr(position, attr, default)`
    *Универсальный метод получения атрибута позиции.*
  - `_get_position_quantity(position)`
    *Получение количества в позиции.*
  - `_get_position_price(position)`
    *Получение цены входа позиции.*
  - `_get_position_side(position)`
    *Получение стороны позиции.*
  - `_get_position_figi(position)`
    *Получение FIGI позиции.*
  - `_get_position_ticker(position)`
    *Получение тикера позиции.*
  - `calculate_overnight_fee(position, days)`
    *Расчёт комиссии за перенос позиции через ночь.*
  - `calculate_weekend_fee(position)`
    *Расчёт комиссии за перенос через выходные.*
  - `predict_next_day_move(ticker, figi)`
    *Прогноз движения цены на следующий день.*
  - `_predict_from_short_data(ticker, figi)`
    *Прогноз при недостатке данных.*
  - `_get_market_trend(self)`
    *Получение тренда рынка (индекс Мосбиржи).*
  - `should_hold_overnight(position, current_price, is_weekend)`
    *Принятие решения о переносе позиции через ночь/выходные.*
  - `_create_decision(should_hold, reason, fee, expected_move, confidence, action, ticker, profit_pct)`
    *Создание решения и сохранение в историю.*
  - `manage_overnight_positions(self)`
    *Управление всеми позициями перед ночью.*
  - `get_statistics(self)`
    *Получить статистику переносов.*

**Функции:**

- `get_overnight_manager(bot)`
- `__init__(bot)`
- `_load_history()`
- `_save_history()`
- `_save_decision_history(decision, ticker, profit_pct)`
- `_get_position_attr(position, attr, default)`
- `_get_position_quantity(position)`
- `_get_position_price(position)`
- `_get_position_side(position)`
- `_get_position_figi(position)`
- `_get_position_ticker(position)`
- `calculate_overnight_fee(position, days)`
- `calculate_weekend_fee(position)`
- `predict_next_day_move(ticker, figi)`
- `_predict_from_short_data(ticker, figi)`
- `_get_market_trend()`
- `should_hold_overnight(position, current_price, is_weekend)`
- `_create_decision(should_hold, reason, fee, expected_move, confidence, action, ticker, profit_pct)`
- `manage_overnight_positions()`
- `get_statistics()`

### ✅ `trading_bot\utils\time_utils.py`

**Функции:**

- `get_moscow_time()`
- `ensure_moscow_tz(dt)`
- `get_moscow_time_iso()`
- `format_time_for_log(dt)`
- `format_time_short(dt)`
- `get_russian_holidays(year)`
- `_get_static_holidays(year)`
- `is_holiday_date(dt)`
- `is_holiday(dt)`
- `is_technical_break()`
- `is_auction_open()`
- `is_morning_session()`
- `is_main_session()`
- `is_auction_close()`
- `is_evening_session()`
- `is_collect_orders()`
- `is_weekend()`
- `is_dsvd_auction()`
- `is_dsvd_trading_time()`
- `is_dsvd_order_execution()`
- `is_trading_time()`
- `is_order_execution_time()`
- `is_exchange_time()`
- `get_current_session_name()`
- `get_priority_session()`
- `get_session_time_remaining()`
- `get_next_trading_start()`
- `seconds_until_trading()`
- `get_trading_status_message()`
- `get_trading_status()`
- `is_trading_time_for_ticker(ticker, figi)`

### ❌ `web_server.py`

**Функции:**

- `set_telegram_bot(bot)`
- `health_check()`
- `telegram_webhook()`
- `status()`

### ❌ `worker.py`

**Функции:**

- `ping_health_check()`
- `signal_handler(signum, frame)`
- `main()`

## ⚠️ Проблемные методы

- **trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\generators_of_sync_methods.py** → `ServiceMethodUnaryUnaryFunctionGenerator.__get_function_body`: метод не найден в классе
- **trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\generators_of_sync_methods.py** → `ServiceMethodUnaryStreamFunctionGenerator.__get_function_body`: метод не найден в классе
- **trading_bot\libs\invest-python-sdk\scripts\generate_models\code_generators\generators_of_sync_methods.py** → `ServiceMethodStreamStreamFunctionGenerator.__get_function_body`: метод не найден в классе
- **trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\strategy_state.py** → `MovingAverageStrategyState.long_open`: не является вызываемым
- **trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\strategy_state.py** → `MovingAverageStrategyState.short_open`: не является вызываемым
- **trading_bot\libs\invest-python-sdk\t_tech\invest\strategies\moving_average\strategy_state.py** → `MovingAverageStrategyState.position`: не является вызываемым

## 📋 Полный список методов

- `AIOServiceMethodGenerator.process_service_method(method)`
- `APIGateway.__init__(token)`
- `APIGateway.account_id(self)`
- `APIGateway.cancel_order(order_id)`
- `APIGateway.cancel_stop_order(stop_order_id)`
- `APIGateway.client(self)`
- `APIGateway.get_all_shares(limit)`
- `APIGateway.get_candles(figi, from_date, to_date, interval)`
- `APIGateway.get_current_price(figi)`
- `APIGateway.get_instrument_by_figi(figi)`
- `APIGateway.get_margin_attributes(self)`
- `APIGateway.get_max_lots(figi, price)`
- `APIGateway.get_order_price(figi, direction, quantity, price)`
- `APIGateway.get_orders(self)`
- `APIGateway.get_positions(self)`
- `APIGateway.get_stop_orders(self)`
- `APIGateway.get_trading_status(figi)`
- `APIGateway.get_user_info(self)`
- `APIGateway.post_order(figi, quantity, direction, price, order_type, confirm_margin)`
- `APIGateway.post_stop_order(figi, quantity, stop_price, direction, confirm_margin)`
- `Account.loads(obj)`
- `AccountManager.__init__(services, strategy_settings)`
- `AccountManager.ensure_marginal_trade(self)`
- `AccountManager.get_current_balance(self)`
- `AdaptiveTPSLCalculator._calculate_atr(highs, lows, closes, period)`
- `AdaptiveTPSLCalculator._calculate_levels(current_price, side, atr_pct, rsi, trend, trend_strength, support, resistance)`
- `AdaptiveTPSLCalculator._calculate_rsi(closes, period)`
- `AdaptiveTPSLCalculator._default_levels(side)`
- `AdaptiveTPSLCalculator._detect_trend(closes)`
- `AdaptiveTPSLCalculator._extract_ohlc(candles)`
- `AdaptiveTPSLCalculator._find_support_resistance(closes, current_price)`
- `AdaptiveTPSLCalculator._get_candles(figi, days)`
- `AdaptiveTPSLCalculator.calculate(figi, current_price, side, days)`
- `AdjustmentContext.has_doji(self)`
- `AdjustmentContext.is_bearish_pattern(self)`
- `AdjustmentContext.is_bullish_pattern(self)`
- `AdjustmentResult.reasons(self)`
- `AdjustmentResult.total_change(self)`
- `AdvancedBacktester.__init__(initial_capital)`
- `AdvancedBacktester._calculate_stats(self)`
- `AdvancedBacktester._calculate_volatility(prices)`
- `AdvancedBacktester._should_close(signal, position, current_price)`
- `AdvancedBacktester.get_report(self)`
- `AdvancedBacktester.run_backtest(signals, prices, volumes, timestamps)`
- `AioRequestError.__init__(code, details, metadata)`
- `AnnotationGenerator.process_annotation(annotation_type)`
- `AsyncClient.__aenter__(self)`
- `AsyncClient.__aexit__(exc_type, exc_val, exc_tb)`
- `AsyncClient.__init__(token)`
- `AsyncInstrumentsService.bond_by(request)`
- `AsyncInstrumentsService.bonds(request)`
- `AsyncInstrumentsService.create_favorite_group(request)`
- `AsyncInstrumentsService.currencies(request)`
- `AsyncInstrumentsService.currency_by(request)`
- `AsyncInstrumentsService.delete_favorite_group(request)`
- `AsyncInstrumentsService.dfa_by(request)`
- `AsyncInstrumentsService.dfas(request)`
- `AsyncInstrumentsService.edit_favorites(request)`
- `AsyncInstrumentsService.etf_by(request)`
- `AsyncInstrumentsService.etfs(request)`
- `AsyncInstrumentsService.find_instrument(request)`
- `AsyncInstrumentsService.future_by(request)`
- `AsyncInstrumentsService.futures(request)`
- `AsyncInstrumentsService.get_accrued_interests(request)`
- `AsyncInstrumentsService.get_asset_by(request)`
- `AsyncInstrumentsService.get_asset_fundamentals(request)`
- `AsyncInstrumentsService.get_asset_reports(request)`
- `AsyncInstrumentsService.get_assets(request)`
- `AsyncInstrumentsService.get_bond_coupons(request)`
- `AsyncInstrumentsService.get_bond_events(request)`
- `AsyncInstrumentsService.get_brand_by(request)`
- `AsyncInstrumentsService.get_brands(request)`
- `AsyncInstrumentsService.get_consensus_forecasts(request)`
- `AsyncInstrumentsService.get_countries(request)`
- `AsyncInstrumentsService.get_dividends(request)`
- `AsyncInstrumentsService.get_favorite_groups(request)`
- `AsyncInstrumentsService.get_favorites(request)`
- `AsyncInstrumentsService.get_forecast_by(request)`
- `AsyncInstrumentsService.get_futures_margin(request)`
- `AsyncInstrumentsService.get_insider_deals(request)`
- `AsyncInstrumentsService.get_instrument_by(request)`
- `AsyncInstrumentsService.get_risk_rates(request)`
- `AsyncInstrumentsService.indicatives(request)`
- `AsyncInstrumentsService.news(request)`
- `AsyncInstrumentsService.option_by(request)`
- `AsyncInstrumentsService.options(request)`
- `AsyncInstrumentsService.options_by(request)`
- `AsyncInstrumentsService.share_by(request)`
- `AsyncInstrumentsService.shares(request)`
- `AsyncInstrumentsService.structured_note_by(request)`
- `AsyncInstrumentsService.structured_notes(request)`
- `AsyncInstrumentsService.trading_schedules(request)`
- `AsyncMarketDataService.get_candles(request)`
- `AsyncMarketDataService.get_close_prices(request)`
- `AsyncMarketDataService.get_last_prices(request)`
- `AsyncMarketDataService.get_last_trades(request)`
- `AsyncMarketDataService.get_market_values(request)`
- `AsyncMarketDataService.get_order_book(request)`
- `AsyncMarketDataService.get_tech_analysis(request)`
- `AsyncMarketDataService.get_trading_status(request)`
- `AsyncMarketDataService.get_trading_statuses(request)`
- `AsyncMarketDataStreamManager.__aiter__(self)`
- `AsyncMarketDataStreamManager.__anext__(self)`
- `AsyncMarketDataStreamManager.__init__(market_data_stream)`
- `AsyncMarketDataStreamManager._enqueue_resubscribe_requests(self)`
- `AsyncMarketDataStreamManager._get_request_generator(self)`
- `AsyncMarketDataStreamManager._next_impl(self)`
- `AsyncMarketDataStreamManager._open_new_stream(self)`
- `AsyncMarketDataStreamManager.stop(self)`
- `AsyncMarketDataStreamManager.subscribe(market_data_request)`
- `AsyncMarketDataStreamManager.unsubscribe(market_data_request)`
- `AsyncMarketDataStreamService.market_data_server_side_stream(request)`
- `AsyncMarketDataStreamService.market_data_stream(request_iterator)`
- `AsyncOperationsService.get_broker_report(request)`
- `AsyncOperationsService.get_dividends_foreign_issuer(request)`
- `AsyncOperationsService.get_operations(request)`
- `AsyncOperationsService.get_operations_by_cursor(request)`
- `AsyncOperationsService.get_portfolio(request)`
- `AsyncOperationsService.get_positions(request)`
- `AsyncOperationsService.get_withdraw_limits(request)`
- `AsyncOperationsStreamService.operations_stream(request)`
- `AsyncOperationsStreamService.portfolio_stream(request)`
- `AsyncOperationsStreamService.positions_stream(request)`
- `AsyncOrdersService.cancel_order(request)`
- `AsyncOrdersService.get_max_lots(request)`
- `AsyncOrdersService.get_order_price(request)`
- `AsyncOrdersService.get_order_state(request)`
- `AsyncOrdersService.get_orders(request)`
- `AsyncOrdersService.post_order(request)`
- `AsyncOrdersService.post_order_async(request)`
- `AsyncOrdersService.replace_order(request)`
- `AsyncOrdersStreamService.order_state_stream(request)`
- `AsyncOrdersStreamService.trades_stream(request)`
- `AsyncRetryClientInterceptor.__init__(retry_manager)`
- `AsyncRetryClientInterceptor._intercept_with_retry(continuation, client_call_details, request)`
- `AsyncRetryClientInterceptor.intercept_unary_unary(continuation, client_call_details, request)`
- `AsyncRetryManager._sleep(seconds_to_sleep)`
- `AsyncRetryManager.call_with_retries(call)`
- `AsyncRetryingClient.__init__(token, settings)`
- `AsyncSandboxClient.__init__(token)`
- `AsyncSandboxService.cancel_sandbox_order(request)`
- `AsyncSandboxService.cancel_sandbox_stop_order(request)`
- `AsyncSandboxService.close_sandbox_account(request)`
- `AsyncSandboxService.get_sandbox_accounts(request)`
- `AsyncSandboxService.get_sandbox_max_lots(request)`
- `AsyncSandboxService.get_sandbox_operations(request)`
- `AsyncSandboxService.get_sandbox_operations_by_cursor(request)`
- `AsyncSandboxService.get_sandbox_order_price(request)`
- `AsyncSandboxService.get_sandbox_order_state(request)`
- `AsyncSandboxService.get_sandbox_orders(request)`
- `AsyncSandboxService.get_sandbox_portfolio(request)`
- `AsyncSandboxService.get_sandbox_positions(request)`
- `AsyncSandboxService.get_sandbox_stop_orders(request)`
- `AsyncSandboxService.get_sandbox_withdraw_limits(request)`
- `AsyncSandboxService.open_sandbox_account(request)`
- `AsyncSandboxService.post_sandbox_order(request)`
- `AsyncSandboxService.post_sandbox_order_async(request)`
- `AsyncSandboxService.post_sandbox_stop_order(request)`
- `AsyncSandboxService.replace_sandbox_order(request)`
- `AsyncSandboxService.sandbox_pay_in(request)`
- `AsyncServices.__init__(channel, token, sandbox_token, app_name, instrument_methods_to_cache, warmup_cache_methods)`
- `AsyncServices.cancel_all_orders(account_id)`
- `AsyncServices.create_market_data_stream(self)`
- `AsyncServices.get_all_candles(self)`
- `AsyncServices.warmup_instruments_cache(self)`
- `AsyncSignalService.get_signals(request)`
- `AsyncSignalService.get_strategies(request)`
- `AsyncStopOrdersService.cancel_stop_order(request)`
- `AsyncStopOrdersService.get_stop_orders(request)`
- `AsyncStopOrdersService.post_stop_order(request)`
- `AsyncUsersService.currency_transfer(request)`
- `AsyncUsersService.get_account_values(request)`
- `AsyncUsersService.get_accounts(request)`
- `AsyncUsersService.get_bank_accounts(request)`
- `AsyncUsersService.get_info(request)`
- `AsyncUsersService.get_margin_attributes(request)`
- `AsyncUsersService.get_user_tariff(request)`
- `AsyncUsersService.pay_in(request)`
- `BaseMarketDataStreamManager.__init__(self)`
- `BaseMarketDataStreamManager._update_list(request, subscribe, subscribe_field, active_field)`
- `BaseMarketDataStreamManager._update_state_from_request(request, subscribe)`
- `BaseMarketDataStreamManager.candles(self)`
- `BaseMarketDataStreamManager.info(self)`
- `BaseMarketDataStreamManager.last_price(self)`
- `BaseMarketDataStreamManager.order_book(self)`
- `BaseMarketDataStreamManager.stop(self)`
- `BaseMarketDataStreamManager.subscribe(market_data_request)`
- `BaseMarketDataStreamManager.trades(self)`
- `BaseMarketDataStreamManager.unsubscribe(market_data_request)`
- `BaseRetryManager.__init__(settings)`
- `BaseRetryManager.extract_seconds_to_sleep(metadata)`
- `BaseRetryManager.get_initial_retries(self)`
- `BaseService.__init__(channel, metadata)`
- `BaseServiceMethodGenerator.__init__(importer, protobuf_importer, pyfile)`
- `BaseServiceMethodGenerator._add_function_body_imports(self)`
- `BaseServiceMethodGenerator._get_annotation(class_type, is_stream)`
- `BaseServiceMethodGenerator._get_args(input_class)`
- `BaseServiceMethodGenerator._get_dataclass_from_protobuf_call(request_class_name)`
- `BaseServiceMethodGenerator.create(method)`
- `BaseServiceSourceGenerator.__init__(importer)`
- `BaseServiceSourceGenerator.create_source(self)`
- `BaseStreamManager.__init__(parent_manager)`
- `BaseStreamManager._get_request(subscription_action, instruments)`
- `BaseStreamManager.subscribe(instruments)`
- `BaseStreamManager.unsubscribe(instruments)`
- `BearishPatternRule.apply(context)`
- `BombLogger.__init__(self)`
- `BombLogger.__new__(self)`
- `BombLogger._setup_logger(self)`
- `BombLogger.balance(amount)`
- `BombLogger.critical(message)`
- `BombLogger.debug(message)`
- `BombLogger.error(message, exc_info)`
- `BombLogger.exception(message)`
- `BombLogger.get_stats(self)`
- `BombLogger.info(message)`
- `BombLogger.margin_status(margin_rate, used_margin, available_margin)`
- `BombLogger.separator(title)`
- `BombLogger.success(message)`
- `BombLogger.trade(ticker, direction, quantity, price)`
- `BombLogger.trade_profit(ticker, profit_pct, profit_amount)`
- `BombLogger.warning(message)`
- `Bond.__post_init__(self)`
- `BotDiagnostic.__init__(self)`
- `BotDiagnostic._analyze_file(file_path)`
- `BotDiagnostic._find_python_files(self)`
- `BotDiagnostic._load_known_issues(self)`
- `BotDiagnostic._parse_class(node, content)`
- `BotDiagnostic._parse_function(node)`
- `BotDiagnostic.analyze_logs(self)`
- `BotDiagnostic.check_book_compliance(self)`
- `BotDiagnostic.check_config(self)`
- `BotDiagnostic.find_broken_methods(self)`
- `BotDiagnostic.generate_markdown_report(output_file)`
- `BotDiagnostic.generate_report(output_file)`
- `BotDiagnostic.run_diagnostics(self)`
- `BotDiagnostic.scan_project(self)`
- `BullishPatternRule.apply(context)`
- `CacheManager.__init__(config)`
- `CacheManager._get_hit_rate(hits, misses)`
- `CacheManager.add_temp_skip(figi, minutes)`
- `CacheManager.add_to_blacklist(figi, minutes)`
- `CacheManager.cleanup_expired(self)`
- `CacheManager.clear_all(self)`
- `CacheManager.get_figi_by_ticker(ticker)`
- `CacheManager.get_positions(self)`
- `CacheManager.get_price(figi)`
- `CacheManager.get_stats(self)`
- `CacheManager.get_ticker_by_figi(figi)`
- `CacheManager.get_validation(ticker)`
- `CacheManager.invalidate_positions(self)`
- `CacheManager.invalidate_price(figi)`
- `CacheManager.invalidate_validation(ticker)`
- `CacheManager.is_blacklisted(figi)`
- `CacheManager.is_temp_skipped(figi)`
- `CacheManager.print_stats(self)`
- `CacheManager.set_figi_ticker_mapping(figi, ticker)`
- `CacheManager.set_positions(positions, ttl)`
- `CacheManager.set_price(figi, price, ttl)`
- `CacheManager.set_validation(ticker, passed, stats)`
- `Candle.to_dict(self)`
- `Candle.update(price, volume, timestamp)`
- `CandleBuilder.__init__(api_client, max_history, instrument_manager, enable_moex, enable_realtime_builder, test_mode)`
- `CandleBuilder.__new__(self)`
- `CandleBuilder._calculate_price_change(prices, days)`
- `CandleBuilder._cleanup_loop(self)`
- `CandleBuilder._cleanup_old_cache(self)`
- `CandleBuilder._ensure_moex_client(self)`
- `CandleBuilder._generate_mock_candles(ticker, days)`
- `CandleBuilder._get_cache_ratio(self)`
- `CandleBuilder._price_to_rub(price)`
- `CandleBuilder._process_trade(figi, trade_data)`
- `CandleBuilder._update_candle(figi, interval, price, volume, timestamp)`
- `CandleBuilder._wait_for_rate_limit(operation_type)`
- `CandleBuilder.add_trade(symbol, price, volume, timestamp)`
- `CandleBuilder.calculate_all_indicators(prices, volumes, candles)`
- `CandleBuilder.calculate_stochastic(candles, period)`
- `CandleBuilder.clear_cache(self)`
- `CandleBuilder.clear_instrument_data(figi)`
- `CandleBuilder.get_candles(identifier, source, interval, days, use_cache, cache_ttl)`
- `CandleBuilder.get_candles_for_figi(figi, interval, limit)`
- `CandleBuilder.get_candles_from_alfa(figi, days, interval)`
- `CandleBuilder.get_candles_from_moex(ticker, interval, days, start_date, end_date)`
- `CandleBuilder.get_current_candle(figi, interval)`
- `CandleBuilder.get_current_price_from_moex(ticker)`
- `CandleBuilder.get_indicators(figi, interval, force_refresh)`
- `CandleBuilder.get_price_history(figi, limit)`
- `CandleBuilder.get_stats(self)`
- `CandleBuilder.get_tick_history(figi, limit)`
- `CandleBuilder.get_ticker_by_figi(figi)`
- `CandleBuilder.get_volume_history(figi, limit)`
- `CandleBuilder.reset_stats(self)`
- `CandleBuilder.shutdown(self)`
- `CandleBuilder.start(self)`
- `CandleBuilder.stop(self)`
- `CandleExtractor.extract(candles, prices)`
- `CandleExtractor.extract_closes(candles)`
- `CandleExtractor.extract_prices(candles)`
- `CandleGetter.get_all_candles(self)`
- `CandleInstrument.__post_init__(self)`
- `CandleParser.parse(candle)`
- `CandleParser.supports(candle)`
- `CandleParserFactory.__init__(self)`
- `CandleParserFactory.get_parser(candle)`
- `CandleParserFactory.parse_candle(candle, prices, index)`
- `CandlesStreamManager.__init__(parent_manager, waiting_close)`
- `CandlesStreamManager._get_request(subscription_action, instruments)`
- `CandlesStreamManager.waiting_close(enabled)`
- `CapitalManager.__init__(initial_capital)`
- `CapitalManager.calculate_position_size(score, volatility, is_short)`
- `CapitalManager.can_open_position(required_capital, current_positions)`
- `CapitalManager.get_max_positions(self)`
- `CapitalManager.get_stats(self)`
- `CapitalManager.record_trade(profit_pct, profit_amount)`
- `CapitalManager.should_reduce_positions(self)`
- `CapitalManager.update_capital(new_capital)`
- `CapitalManager.update_margin_rate(margin_rate)`
- `CircuitBreaker.__enter__(self)`
- `CircuitBreaker.__exit__(exc_type, exc_val, exc_tb)`
- `CircuitBreaker.__init__(name, failure_threshold, recovery_timeout, half_open_max_calls)`
- `CircuitBreaker.can_execute(self)`
- `CircuitBreaker.failure_count(self)`
- `CircuitBreaker.get_status(self)`
- `CircuitBreaker.record_failure(self)`
- `CircuitBreaker.record_success(self)`
- `CircuitBreaker.reset(self)`
- `CircuitBreaker.state(self)`
- `CircuitBreakerRegistry.__new__(self)`
- `CircuitBreakerRegistry.get(name)`
- `CircuitBreakerRegistry.get_all_status(self)`
- `CircuitBreakerRegistry.reset(name)`
- `CircuitBreakerRegistry.reset_all(self)`
- `ClassFieldGenerator.__init__(importer, type_mapper)`
- `ClassFieldGenerator._construct_field(field, annotation, is_optional)`
- `ClassFieldGenerator._process_repeated_field(field)`
- `ClassFieldGenerator._process_single_field(field, is_optional)`
- `ClassFieldGenerator._safe_field_name(unsafe_field_name)`
- `ClassFieldGenerator.process_field(field)`
- `Client.__enter__(self)`
- `Client.__exit__(exc_type, exc_val, exc_tb)`
- `Client.__init__(token)`
- `ColorLogger.chart(msg)`
- `ColorLogger.data(msg)`
- `ColorLogger.debug(msg)`
- `ColorLogger.error(msg)`
- `ColorLogger.info(msg)`
- `ColorLogger.money(msg)`
- `ColorLogger.separator(char, length)`
- `ColorLogger.success(msg)`
- `ColorLogger.warning(msg)`
- `Currency.__post_init__(self)`
- `DailyLossLimitChecker.__init__(bot)`
- `DailyLossLimitChecker.check(self)`
- `DailyLossLimitChecker.is_trading_allowed(self)`
- `DailyLossLimitChecker.should_close_positions(self)`
- `DataFetcher.__init__(gateway, rate_limiter)`
- `DataFetcher.can_place_stop_orders(figi)`
- `DataFetcher.check_margin_trading_allowed(self)`
- `DataFetcher.clear_cache(self)`
- `DataFetcher.get_all_shares(limit)`
- `DataFetcher.get_available_funds(self)`
- `DataFetcher.get_candles(figi, days, interval_minutes)`
- `DataFetcher.get_candles_fast(figi, interval_seconds, days)`
- `DataFetcher.get_current_price(figi)`
- `DataFetcher.get_figi_by_ticker(ticker)`
- `DataFetcher.get_margin_info(self)`
- `DataFetcher.get_max_lots(figi, direction, price)`
- `DataFetcher.get_operations_by_cursor(from_date, to_date, cursor, limit)`
- `DataFetcher.get_positions(self)`
- `DataFetcher.get_ticker_by_figi(figi)`
- `DataFetcher.get_trading_status(figi)`
- `DataFetcher.is_instrument_tradable(figi)`
- `DiagnosticReport.add_issue(issue)`
- `DiagnosticReport.add_pass(self)`
- `DiagnosticReport.get_summary(self)`
- `DictCandleParser.parse(candle)`
- `DictCandleParser.supports(candle)`
- `DojiRule.apply(context)`
- `DrawdownTracker.__init__(bot)`
- `DrawdownTracker.add_point(value)`
- `DrawdownTracker.check(self)`
- `DrawdownTracker.check_timeframe_drawdown(timeframe, pnl)`
- `DrawdownTracker.get_max_drawdown(self)`
- `DrawdownTracker.get_timeframe_status(self)`
- `DrawdownTracker.reset(self)`
- `DrawdownTracker.update_equity(current_equity)`
- `DummyBot.is_market_open(ticker)`
- `DummyNumpy.diff(arr)`
- `DummyNumpy.mean(arr)`
- `DummyNumpy.std(arr)`
- `DummyNumpy.where(condition, x, y)`
- `EditFavoritesRequestInstrument.__post_init__(self)`
- `ElliottWaveAnalyzer.__init__(self)`
- `ElliottWaveAnalyzer.find_waves(prices)`
- `ElliottWaveAnalyzer.identify_impulse(waves)`
- `EnhancedLevelFinder.__init__(lookback_candles)`
- `EnhancedLevelFinder._cluster(prices, tolerance)`
- `EnhancedLevelFinder.find_levels(candles)`
- `EnhancedLevelFinder.find_round_levels(current_price)`
- `EnhancedLevelFinder.get_nearest_levels(price, supports, resistances)`
- `EntryDecision.summary(self)`
- `EntryPrecision.__init__(self)`
- `EntryPrecision._analyze_factors(closes, volumes, price, side)`
- `EntryPrecision._calculate_atr(closes, period)`
- `EntryPrecision._calculate_rsi(closes, period)`
- `EntryPrecision._calculate_sltp(closes, current_price, entry_price, side)`
- `EntryPrecision._calculate_vwap(closes, volumes)`
- `EntryPrecision._find_optimal_price(figi, current_price, side)`
- `EntryPrecision.analyze(figi, side, current_price)`
- `EntryPrecision.set_min_score(value)`
- `Enum.from_string(name)`
- `EnumGenerator.__init__(importer)`
- `EnumGenerator.process_enum(element)`
- `Etf.__post_init__(self)`
- `FieldMetadata.get(field)`
- `FigiResolver.__init__(self)`
- `FigiResolver._get_all_shares(self)`
- `FigiResolver.get_figi_by_ticker(ticker)`
- `FigiResolver.get_ticker_by_figi(figi)`
- `FundamentalAnalyzer.__init__(enable_cache, cache_ttl_hours)`
- `FundamentalAnalyzer._estimate_multipliers(ticker, metrics)`
- `FundamentalAnalyzer._fetch_aggregates(ticker, metrics)`
- `FundamentalAnalyzer._fetch_current_price(ticker, metrics)`
- `FundamentalAnalyzer._fetch_from_moex(ticker)`
- `FundamentalAnalyzer._fetch_index_stats(ticker, metrics)`
- `FundamentalAnalyzer._fetch_multipliers(ticker, metrics)`
- `FundamentalAnalyzer._generate_reasons(metrics, action)`
- `FundamentalAnalyzer._get_hit_rate(self)`
- `FundamentalAnalyzer.analyze(ticker, technical_score)`
- `FundamentalAnalyzer.clear_cache(self)`
- `FundamentalAnalyzer.enhance_technical_signal(ticker, technical_score, technical_signals)`
- `FundamentalAnalyzer.fetch_metrics(ticker)`
- `FundamentalAnalyzer.get_stats(self)`
- `FundamentalDatabase.__init__(db_path)`
- `FundamentalDatabase._init_tables(self)`
- `FundamentalDatabase.cleanup_old_records(days)`
- `FundamentalDatabase.get_all_current_multipliers(self)`
- `FundamentalDatabase.get_current_multipliers(ticker)`
- `FundamentalDatabase.get_history(ticker, days)`
- `FundamentalDatabase.get_sector_multipliers(sector)`
- `FundamentalDatabase.get_stale_tickers(self)`
- `FundamentalDatabase.get_summary(self)`
- `FundamentalDatabase.get_trend(ticker, metric, days)`
- `FundamentalDatabase.save_metrics(ticker, metrics, source)`
- `FundamentalDatabase.update_sector_multipliers(sector, multipliers)`
- `FundamentalMetrics.liquidity_score(self)`
- `FundamentalMetrics.overall_score(self)`
- `FundamentalMetrics.quality_score(self)`
- `FundamentalMetrics.recommendation(self)`
- `FundamentalMetrics.safety_score(self)`
- `FundamentalMetrics.to_dict(self)`
- `FundamentalMetrics.value_score(self)`
- `FundamentalUpdater.__init__(db, analyzer)`
- `FundamentalUpdater._get_dynamic_watchlist(self)`
- `FundamentalUpdater._update_sector_multipliers(results)`
- `FundamentalUpdater.get_status(self)`
- `FundamentalUpdater.get_update_report(self)`
- `FundamentalUpdater.is_running(self)`
- `FundamentalUpdater.print_report(self)`
- `FundamentalUpdater.run_daily_update(self)`
- `FundamentalUpdater.start_scheduler(interval_hours)`
- `FundamentalUpdater.stop(self)`
- `FundamentalUpdater.update_all(tickers)`
- `FundamentalUpdater.update_ticker(ticker)`
- `Future.__post_init__(self)`
- `GetAccruedInterestsRequest.__post_init__(self)`
- `GetBondCouponsRequest.__post_init__(self)`
- `GetCandlesRequest.__post_init__(self)`
- `GetDividendsRequest.__post_init__(self)`
- `GetFuturesMarginRequest.__post_init__(self)`
- `GetLastPricesRequest.__post_init__(self)`
- `GetLastTradesRequest.__post_init__(self)`
- `GetOrderBookRequest.__post_init__(self)`
- `GetTradingStatusRequest.__post_init__(self)`
- `HealthMonitor.__init__(components, check_interval)`
- `HealthMonitor._check_component(name, component)`
- `HealthMonitor._monitor_loop(self)`
- `HealthMonitor.check_all(self)`
- `HealthMonitor.get_status(self)`
- `HealthMonitor.is_healthy(self)`
- `HealthMonitor.start(self)`
- `HealthMonitor.stop(self)`
- `IInstrumentMarketDataStorage.get(request_range)`
- `IInstrumentMarketDataStorage.update(data_list)`
- `IPlotter.plot(strategy_events)`
- `IStrategySupervisor.get_events(self)`
- `IStrategySupervisor.get_events_of_type(self)`
- `IStrategySupervisor.notify(event)`
- `ITrader.trade(self)`
- `IcebergOrderManager.__init__(bot)`
- `IcebergOrderManager._get_min_lot(figi)`
- `IcebergOrderManager._refill_iceberg(iceberg_id)`
- `IcebergOrderManager.cancel_iceberg(iceberg_id)`
- `IcebergOrderManager.get_iceberg_status(self)`
- `IcebergOrderManager.place_iceberg_order(ticker, figi, direction, total_quantity, visible_quantity, price, order_type)`
- `Importer.__init__(self)`
- `Importer.define_dependency(name, package)`
- `Importer.import_dependency(name, package)`
- `Importer.remove_circular_dependencies(self)`
- `InfoInstrument.__post_init__(self)`
- `InfoStreamManager.__init__(parent_manager)`
- `InfoStreamManager._get_request(subscription_action, instruments)`
- `Instrument.__post_init__(self)`
- `InstrumentCallCache.__init__(settings)`
- `InstrumentCallCache._alias_key(self)`
- `InstrumentCallCache.get(instrument_name, id_type, class_code, id)`
- `InstrumentCallCache.put(instrument_name, response)`
- `InstrumentFilter.__init__(self)`
- `InstrumentFilter._get_candles_direct(ticker, days)`
- `InstrumentFilter._get_candles_for_candidate(cand)`
- `InstrumentFilter._get_figi_by_ticker(ticker)`
- `InstrumentFilter._get_from_cache(cache, cache_time, key)`
- `InstrumentFilter._set_cache(cache, cache_time, key, value)`
- `InstrumentFilter.check_liquidity(ticker, candles)`
- `InstrumentFilter.check_liquidity_with_thresholds(ticker, candles, min_volume, min_ratio)`
- `InstrumentFilter.check_spread(figi)`
- `InstrumentFilter.check_trading_quality(ticker)`
- `InstrumentFilter.clear_cache(self)`
- `InstrumentFilter.filter_candidates(candidates, is_otc_mode)`
- `InstrumentFilter.get_blocked_reason(ticker)`
- `InstrumentFilter.get_stats(self)`
- `InstrumentFilter.is_instrument_tradable(figi, ticker)`
- `InstrumentFilter.is_otc_instrument(figi)`
- `InstrumentFilter.update_for_otc_mode(is_otc)`
- `InstrumentMarketDataStorage.__init__(figi, interval, settings)`
- `InstrumentMarketDataStorage._candle_from_row(row)`
- `InstrumentMarketDataStorage._datetime_to_safe_filename(dt)`
- `InstrumentMarketDataStorage._get_base_file_path(figi, interval)`
- `InstrumentMarketDataStorage._get_cache_dir_for_instrument(figi)`
- `InstrumentMarketDataStorage._get_cache_file_for_instrument(instrument_dir, interval)`
- `InstrumentMarketDataStorage._get_cached_items_sorted_by_start(cached_range_in_file)`
- `InstrumentMarketDataStorage._get_candles_from_cache(file, request_range)`
- `InstrumentMarketDataStorage._get_distinct_product(cached_range_in_file)`
- `InstrumentMarketDataStorage._get_file_path(date_range)`
- `InstrumentMarketDataStorage._get_intersection(request_range, cached_range)`
- `InstrumentMarketDataStorage._get_metafile(file)`
- `InstrumentMarketDataStorage._get_range_from_file(reader, request_range)`
- `InstrumentMarketDataStorage._merge_intersecting_files(file1, range1, file2, range2)`
- `InstrumentMarketDataStorage._order_candles(tmp_dict_reader, historic_candles)`
- `InstrumentMarketDataStorage._order_rows(dict_reader1, dict_reader2)`
- `InstrumentMarketDataStorage._try_merge_files(cached_range_in_file)`
- `InstrumentMarketDataStorage._write_candles_file(data)`
- `InstrumentMarketDataStorage.get(request_range)`
- `InstrumentMarketDataStorage.merge(self)`
- `InstrumentMarketDataStorage.update(data_list)`
- `InstrumentsService.BondBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Bonds(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.CreateFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Currencies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.CurrencyBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.DeleteFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.DfaBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Dfas(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.EditFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.EtfBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Etfs(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.FindInstrument(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.FutureBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Futures(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetAccruedInterests(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetAssetBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetAssetFundamentals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetAssetReports(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetAssets(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetBondCoupons(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetBondEvents(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetBrandBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetBrands(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetConsensusForecasts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetCountries(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetDividends(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetFavoriteGroups(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetForecastBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetFuturesMargin(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetInsiderDeals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetInstrumentBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.GetRiskRates(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Indicatives(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.News(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.OptionBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Options(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.OptionsBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.ShareBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.Shares(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.StructuredNoteBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.StructuredNotes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.TradingSchedules(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `InstrumentsService.bond_by(self)`
- `InstrumentsService.bonds(self)`
- `InstrumentsService.create_favorite_group(request)`
- `InstrumentsService.currencies(self)`
- `InstrumentsService.currency_by(self)`
- `InstrumentsService.delete_favorite_group(request)`
- `InstrumentsService.dfa_by(request)`
- `InstrumentsService.dfas(self)`
- `InstrumentsService.edit_favorites(self)`
- `InstrumentsService.etf_by(self)`
- `InstrumentsService.etfs(self)`
- `InstrumentsService.find_instrument(self)`
- `InstrumentsService.future_by(self)`
- `InstrumentsService.futures(self)`
- `InstrumentsService.get_accrued_interests(self)`
- `InstrumentsService.get_asset_by(self)`
- `InstrumentsService.get_asset_fundamentals(request)`
- `InstrumentsService.get_asset_reports(request)`
- `InstrumentsService.get_assets(request)`
- `InstrumentsService.get_bond_coupons(self)`
- `InstrumentsService.get_bond_events(request)`
- `InstrumentsService.get_brand_by(request)`
- `InstrumentsService.get_brands(paging)`
- `InstrumentsService.get_brands_by(id)`
- `InstrumentsService.get_consensus_forecasts(request)`
- `InstrumentsService.get_countries(self)`
- `InstrumentsService.get_dfa_by(request)`
- `InstrumentsService.get_dfas(self)`
- `InstrumentsService.get_dividends(self)`
- `InstrumentsService.get_favorite_groups(request)`
- `InstrumentsService.get_favorites(self)`
- `InstrumentsService.get_forecast_by(request)`
- `InstrumentsService.get_futures_margin(self)`
- `InstrumentsService.get_insider_deals(request)`
- `InstrumentsService.get_instrument_by(self)`
- `InstrumentsService.get_risk_rates(request)`
- `InstrumentsService.get_structured_note_by(request)`
- `InstrumentsService.get_structured_notes(request)`
- `InstrumentsService.indicatives(request)`
- `InstrumentsService.news(request)`
- `InstrumentsService.option_by(self)`
- `InstrumentsService.options(self)`
- `InstrumentsService.options_by(self)`
- `InstrumentsService.share_by(self)`
- `InstrumentsService.shares(self)`
- `InstrumentsService.structured_note_by(request)`
- `InstrumentsService.structured_notes(request)`
- `InstrumentsService.trading_schedules(self)`
- `InstrumentsServiceServicer.BondBy(request, context)`
- `InstrumentsServiceServicer.Bonds(request, context)`
- `InstrumentsServiceServicer.CreateFavoriteGroup(request, context)`
- `InstrumentsServiceServicer.Currencies(request, context)`
- `InstrumentsServiceServicer.CurrencyBy(request, context)`
- `InstrumentsServiceServicer.DeleteFavoriteGroup(request, context)`
- `InstrumentsServiceServicer.DfaBy(request, context)`
- `InstrumentsServiceServicer.Dfas(request, context)`
- `InstrumentsServiceServicer.EditFavorites(request, context)`
- `InstrumentsServiceServicer.EtfBy(request, context)`
- `InstrumentsServiceServicer.Etfs(request, context)`
- `InstrumentsServiceServicer.FindInstrument(request, context)`
- `InstrumentsServiceServicer.FutureBy(request, context)`
- `InstrumentsServiceServicer.Futures(request, context)`
- `InstrumentsServiceServicer.GetAccruedInterests(request, context)`
- `InstrumentsServiceServicer.GetAssetBy(request, context)`
- `InstrumentsServiceServicer.GetAssetFundamentals(request, context)`
- `InstrumentsServiceServicer.GetAssetReports(request, context)`
- `InstrumentsServiceServicer.GetAssets(request, context)`
- `InstrumentsServiceServicer.GetBondCoupons(request, context)`
- `InstrumentsServiceServicer.GetBondEvents(request, context)`
- `InstrumentsServiceServicer.GetBrandBy(request, context)`
- `InstrumentsServiceServicer.GetBrands(request, context)`
- `InstrumentsServiceServicer.GetConsensusForecasts(request, context)`
- `InstrumentsServiceServicer.GetCountries(request, context)`
- `InstrumentsServiceServicer.GetDividends(request, context)`
- `InstrumentsServiceServicer.GetFavoriteGroups(request, context)`
- `InstrumentsServiceServicer.GetFavorites(request, context)`
- `InstrumentsServiceServicer.GetForecastBy(request, context)`
- `InstrumentsServiceServicer.GetFuturesMargin(request, context)`
- `InstrumentsServiceServicer.GetInsiderDeals(request, context)`
- `InstrumentsServiceServicer.GetInstrumentBy(request, context)`
- `InstrumentsServiceServicer.GetRiskRates(request, context)`
- `InstrumentsServiceServicer.Indicatives(request, context)`
- `InstrumentsServiceServicer.News(request, context)`
- `InstrumentsServiceServicer.OptionBy(request, context)`
- `InstrumentsServiceServicer.Options(request, context)`
- `InstrumentsServiceServicer.OptionsBy(request, context)`
- `InstrumentsServiceServicer.ShareBy(request, context)`
- `InstrumentsServiceServicer.Shares(request, context)`
- `InstrumentsServiceServicer.StructuredNoteBy(request, context)`
- `InstrumentsServiceServicer.StructuredNotes(request, context)`
- `InstrumentsServiceServicer.TradingSchedules(request, context)`
- `InstrumentsServiceStub.__init__(channel)`
- `InvestStrategy.fit(candles)`
- `InvestStrategy.observe(candle)`
- `InvestStrategy.predict(self)`
- `LastPriceInstrument.__post_init__(self)`
- `LastPriceStreamManager.__init__(parent_manager)`
- `LastPriceStreamManager._get_request(subscription_action, instruments)`
- `ListCandleParser.parse(candle)`
- `ListCandleParser.supports(candle)`
- `LogOnlyCandlesStrategy.__init__(figi, timeframe, days_back, check_interval, client)`
- `LogOnlyCandlesStrategy.ensure_market_open(self)`
- `LogOnlyCandlesStrategy.get_historical_data(self)`
- `LogOnlyCandlesStrategy.main_cycle(self)`
- `LogOnlyCandlesStrategy.start(self)`
- `MarginGuard.__init__(bot)`
- `MarginGuard.check_safety(self)`
- `MarginGuard.get_margin_status(self)`
- `MarketAnalyzer.__init__(self)`
- `MarketAnalyzer._calculate_price_filters(self)`
- `MarketAnalyzer.analyze_market_conditions(self)`
- `MarketAnalyzer.calculate_adaptive_parameters(total_capital, market)`
- `MarketAnalyzer.select_trading_style(total_capital, market)`
- `MarketChecker.__init__(self)`
- `MarketChecker._is_otc_by_time(self)`
- `MarketChecker.get_session_name(self)`
- `MarketChecker.is_evening_session(self)`
- `MarketChecker.is_main_session(self)`
- `MarketChecker.is_morning_session(self)`
- `MarketChecker.is_otc_mode(figi)`
- `MarketConditions.is_bear_trend(self)`
- `MarketConditions.is_bull_trend(self)`
- `MarketConditions.is_high_volatility(self)`
- `MarketConditions.is_low_volatility(self)`
- `MarketConditions.to_dict(self)`
- `MarketConditions.volume_confirmation(self)`
- `MarketDataCache.__init__(settings, services)`
- `MarketDataCache._filter_complete_candles(candles)`
- `MarketDataCache._get_candles_from_net(figi, interval, from_, to, instrument_id, candle_source_type)`
- `MarketDataCache._get_figi_cache_storage(figi, interval)`
- `MarketDataCache._round_net_range(net_range, interval_delta)`
- `MarketDataCache._with_saving_into_cache(storage, from_net)`
- `MarketDataCache.get_all_candles(self)`
- `MarketDataService.GetCandles(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetClosePrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetLastPrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetLastTrades(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetMarketValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetOrderBook(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetTechAnalysis(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetTradingStatus(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.GetTradingStatuses(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataService.get_candles(self)`
- `MarketDataService.get_close_prices(self)`
- `MarketDataService.get_last_prices(self)`
- `MarketDataService.get_last_trades(self)`
- `MarketDataService.get_market_values(self)`
- `MarketDataService.get_order_book(self)`
- `MarketDataService.get_tech_analysis(self)`
- `MarketDataService.get_trading_status(self)`
- `MarketDataService.get_trading_statuses(self)`
- `MarketDataServiceServicer.GetCandles(request, context)`
- `MarketDataServiceServicer.GetClosePrices(request, context)`
- `MarketDataServiceServicer.GetLastPrices(request, context)`
- `MarketDataServiceServicer.GetLastTrades(request, context)`
- `MarketDataServiceServicer.GetMarketValues(request, context)`
- `MarketDataServiceServicer.GetOrderBook(request, context)`
- `MarketDataServiceServicer.GetTechAnalysis(request, context)`
- `MarketDataServiceServicer.GetTradingStatus(request, context)`
- `MarketDataServiceServicer.GetTradingStatuses(request, context)`
- `MarketDataServiceStub.__init__(channel)`
- `MarketDataStreamManager.__init__(market_data_stream_service)`
- `MarketDataStreamManager.__iter__(self)`
- `MarketDataStreamManager.__next__(self)`
- `MarketDataStreamManager._enqueue_resubscribe_requests(self)`
- `MarketDataStreamManager._get_request_generator(self)`
- `MarketDataStreamManager._open_new_stream(self)`
- `MarketDataStreamManager.stop(self)`
- `MarketDataStreamManager.subscribe(market_data_request)`
- `MarketDataStreamManager.unsubscribe(market_data_request)`
- `MarketDataStreamService.MarketDataServerSideStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataStreamService.MarketDataStream(request_iterator, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `MarketDataStreamService._convert_market_data_server_side_stream_request(request_iterator)`
- `MarketDataStreamService._convert_market_data_stream_request(request_iterator)`
- `MarketDataStreamService.market_data_server_side_stream(request_iterator)`
- `MarketDataStreamService.market_data_stream(request_iterator)`
- `MarketDataStreamServiceServicer.MarketDataServerSideStream(request, context)`
- `MarketDataStreamServiceServicer.MarketDataStream(request_iterator, context)`
- `MarketDataStreamServiceStub.__init__(channel)`
- `MemoryMonitor.__init__(warning_threshold_mb)`
- `MemoryMonitor.get_usage_mb(self)`
- `MemoryMonitor.log_usage(self)`
- `MessageClassGenerator.__init__(importer, type_mapper)`
- `MessageClassGenerator._get_post_import_deprecation_warning(deprecated_fields)`
- `MessageClassGenerator._process_element(element, class_body, inner_classes, class_name, deprecated_fields, outer_class_name)`
- `MessageClassGenerator.process_proto_message(current_element)`
- `MockCandidate.__init__(ticker, figi, price)`
- `MockedSandboxServices.__del__(self)`
- `MockedSandboxServices.__init__(channel, token, balance)`
- `MockedSandboxServices._close_account(self)`
- `MockedSandboxServices._mocked_operations_get_portfolio(self)`
- `MockedSandboxServices._mocked_orders_post_order(self)`
- `MockedSandboxServices._mocked_users_get_margin_attributes(self)`
- `MockedSandboxServices._open_account(self)`
- `MockedSandboxServices._pay_in(amount)`
- `MockedServices.__init__(channel, token, settings, frozen_datetime, real_market_data_test_from, real_market_data_test_start, real_market_data_test_end, balance)`
- `MockedServices._after_start_candles(self)`
- `MockedServices._initial_candles(self)`
- `MockedServices._mocked_market_data_get_candles(self)`
- `MockedServices._mocked_market_data_stream(self)`
- `MockedServices._mocked_operations_get_portfolio(self)`
- `MockedServices._mocked_orders_post_order(self)`
- `MockedServices._mocked_users_get_margin_attributes(self)`
- `MockedServices._portfolio_response(self)`
- `MockedServices._real_market_data(self)`
- `MoexAPIClient.__init__(cache_ttl, max_retries, timeout, rate_limit)`
- `MoexAPIClient._close_session(self)`
- `MoexAPIClient._get_session(self)`
- `MoexAPIClient._rate_limit(self)`
- `MoexAPIClient.clear_cache(self)`
- `MoexAPIClient.close(self)`
- `MoexAPIClient.find_securities(query, limit)`
- `MoexAPIClient.get_board_info(ticker, board)`
- `MoexAPIClient.get_candles(ticker, interval, days, start_date, end_date, market, board)`
- `MoexAPIClient.get_last_price(ticker)`
- `MoexAPIClient.get_security_info(ticker)`
- `MoexAPIClient.get_stats(self)`
- `MoexAPIClient.request(url, params, timeout, retry_on_error)`
- `MoexClient.__aenter__(self)`
- `MoexClient.__aexit__(exc_type, exc_val, exc_tb)`
- `MoexClient.__init__(timeout, min_interval)`
- `MoexClient._close_session(self)`
- `MoexClient._get_cache_key(ticker, interval_minutes, days)`
- `MoexClient._get_from_cache(key)`
- `MoexClient._get_session(self)`
- `MoexClient._rate_limit(self)`
- `MoexClient._record_error(ticker)`
- `MoexClient._record_success(ticker)`
- `MoexClient._request_context(ticker)`
- `MoexClient._set_cache(key, data)`
- `MoexClient._should_skip_ticker(ticker)`
- `MoexClient.clear_cache(self)`
- `MoexClient.close(self)`
- `MoexClient.get_candles(ticker, interval_minutes, days, market, board, use_cache)`
- `MoexClient.get_candles_sync(ticker, interval_minutes, days)`
- `MoexClient.get_current_price(ticker, market)`
- `MoexClient.get_current_price_sync(ticker, market)`
- `MoexClient.get_stats(self)`
- `MoexClient.get_ticker_by_figi(figi)`
- `MoexClient.health_check(self)`
- `MoexClient.reset_error_stats(ticker)`
- `MoexSyncFetcher.__init__(self)`
- `MoexSyncFetcher._rate_limit(self)`
- `MoexSyncFetcher.close(self)`
- `MoexSyncFetcher.get_candles(ticker, interval_minutes, days)`
- `MovingAverageSignalExecutor.__init__(services, state, settings)`
- `MovingAverageSignalExecutor._execute_close_long_market_order(signal)`
- `MovingAverageSignalExecutor._execute_close_short_market_order(signal)`
- `MovingAverageSignalExecutor._execute_open_long_market_order(signal)`
- `MovingAverageSignalExecutor._execute_open_short_market_order(signal)`
- `MovingAverageSignalExecutor.execute(signal)`
- `MovingAverageStrategy.__init__(settings, account_manager, state)`
- `MovingAverageStrategy._append_candle_event(candle_event)`
- `MovingAverageStrategy._calculate_moving_average(period)`
- `MovingAverageStrategy._calculate_std(period)`
- `MovingAverageStrategy._ensure_enough_candles(self)`
- `MovingAverageStrategy._filter_from_the_end_with_early_stop(predicate)`
- `MovingAverageStrategy._get_first_candle_before(date)`
- `MovingAverageStrategy._get_newer_than_datetime_predicate(anchor)`
- `MovingAverageStrategy._get_prices(events)`
- `MovingAverageStrategy._init_MA_LONG_START(self)`
- `MovingAverageStrategy._is_long_close_signal(MA_LONG, PRICE, STD, has_short_open_signal)`
- `MovingAverageStrategy._is_long_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
- `MovingAverageStrategy._is_short_close_signal(MA_LONG, PRICE, STD, has_long_open_signal)`
- `MovingAverageStrategy._is_short_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
- `MovingAverageStrategy._select_for_period(period)`
- `MovingAverageStrategy.fit(candles)`
- `MovingAverageStrategy.observe(candle)`
- `MovingAverageStrategy.predict(self)`
- `MovingAverageStrategyPlotter.__init__(settings)`
- `MovingAverageStrategyPlotter._filter_data_events(strategy_events)`
- `MovingAverageStrategyPlotter._filter_signal_events(strategy_events)`
- `MovingAverageStrategyPlotter._get_interval_count_between_dates(start, end, interval_delta)`
- `MovingAverageStrategyPlotter._get_plot_for_signal_type(signal_type, signal_event_types_to_event_index, data_events, was_executed_flag)`
- `MovingAverageStrategyPlotter.get_candle_plot_kwargs(strategy_events)`
- `MovingAverageStrategyPlotter.get_signal_plot_kwargs(strategy_events)`
- `MovingAverageStrategyState.__init__(self)`
- `MovingAverageStrategyState.long_open(value)`
- `MovingAverageStrategyState.position(value)`
- `MovingAverageStrategyState.short_open(value)`
- `MovingAverageStrategySupervisor.__init__(self)`
- `MovingAverageStrategySupervisor.get_events(self)`
- `MovingAverageStrategySupervisor.get_events_of_type(self)`
- `MovingAverageStrategySupervisor.notify(event)`
- `MovingAverageStrategyTrader.__init__(strategy, settings, services, state, signal_executor, account_manager, supervisor)`
- `MovingAverageStrategyTrader._convert_to_data_event(candle_event)`
- `MovingAverageStrategyTrader._ensure_marginal_trade_active(self)`
- `MovingAverageStrategyTrader._execute(signal)`
- `MovingAverageStrategyTrader._filter_closing_signals(signals)`
- `MovingAverageStrategyTrader._filter_opening_signals(signals)`
- `MovingAverageStrategyTrader._get_signals(self)`
- `MovingAverageStrategyTrader._is_candle_fresh(candle)`
- `MovingAverageStrategyTrader._make_observations(self)`
- `MovingAverageStrategyTrader._refresh_data(self)`
- `MovingAverageStrategyTrader._subscribe(self)`
- `MovingAverageStrategyTrader.trade(self)`
- `MultiTimeframeAnalyzer.__init__(self)`
- `MultiTimeframeAnalyzer.analyze_trend(prices)`
- `MultiTimeframeAnalyzer.get_signal(candles_by_tf)`
- `ObjectCandleParser.parse(candle)`
- `ObjectCandleParser.supports(candle)`
- `OneOfGenerator.__init__(class_field_generator)`
- `OneOfGenerator.process(one_of)`
- `OperationsService.GetBrokerReport(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsService.GetDividendsForeignIssuer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsService.GetOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsService.GetOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsService.GetPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsService.GetPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsService.GetWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsService.get_broker_report(self)`
- `OperationsService.get_dividends_foreign_issuer(self)`
- `OperationsService.get_operations(self)`
- `OperationsService.get_operations_by_cursor(request)`
- `OperationsService.get_portfolio(self)`
- `OperationsService.get_positions(self)`
- `OperationsService.get_withdraw_limits(self)`
- `OperationsServiceServicer.GetBrokerReport(request, context)`
- `OperationsServiceServicer.GetDividendsForeignIssuer(request, context)`
- `OperationsServiceServicer.GetOperations(request, context)`
- `OperationsServiceServicer.GetOperationsByCursor(request, context)`
- `OperationsServiceServicer.GetPortfolio(request, context)`
- `OperationsServiceServicer.GetPositions(request, context)`
- `OperationsServiceServicer.GetWithdrawLimits(request, context)`
- `OperationsServiceStub.__init__(channel)`
- `OperationsStreamService.OperationsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsStreamService.PortfolioStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsStreamService.PositionsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OperationsStreamService.operations_stream(request)`
- `OperationsStreamService.portfolio_stream(self)`
- `OperationsStreamService.positions_stream(self)`
- `OperationsStreamServiceServicer.OperationsStream(request, context)`
- `OperationsStreamServiceServicer.PortfolioStream(request, context)`
- `OperationsStreamServiceServicer.PositionsStream(request, context)`
- `OperationsStreamServiceStub.__init__(channel)`
- `Option.__post_init__(self)`
- `OrderBookInstrument.__post_init__(self)`
- `OrderBookStreamManager.__init__(parent_manager)`
- `OrderBookStreamManager._get_request(subscription_action, instruments)`
- `OrderEmulator.__init__(self)`
- `OrderEmulator._register_position(figi, ticker, quantity, price, direction)`
- `OrderEmulator._send_notification(figi, ticker, quantity, price, direction)`
- `OrderEmulator.clear_emulated_orders(self)`
- `OrderEmulator.emulate(figi, quantity, direction, price, ticker)`
- `OrderEmulator.get_emulated_orders(self)`
- `OrderExecutor.__init__(gateway, rate_limiter, price_rounder, validation_service, order_emulator, data_fetcher)`
- `OrderExecutor._adjust_stop_price(figi, stop_price, side)`
- `OrderExecutor._adjust_take_profit_price(figi, tp_price, side)`
- `OrderExecutor._get_ticker(figi)`
- `OrderExecutor._handle_order_error(e, figi, ticker, direction, quantity, price)`
- `OrderExecutor._is_market_order_available(figi)`
- `OrderExecutor._is_otc_mode(figi)`
- `OrderExecutor._is_shutting_down(self)`
- `OrderExecutor._needs_margin(figi, direction)`
- `OrderExecutor._place_market_order(figi, quantity, direction, is_short)`
- `OrderExecutor._place_order_direct(figi, quantity, direction, price, use_market)`
- `OrderExecutor._should_use_market(figi)`
- `OrderExecutor.buy(figi, quantity, use_market)`
- `OrderExecutor.get_recommended_order_type(figi, score)`
- `OrderExecutor.is_confirmation_required(figi)`
- `OrderExecutor.place_limit_order(figi, quantity, direction, target_price)`
- `OrderExecutor.place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
- `OrderExecutor.place_stop_loss_order(figi, quantity, stop_price, side)`
- `OrderExecutor.place_take_profit_order(figi, quantity, take_profit_price, side)`
- `OrderExecutor.sell(figi, quantity, use_market)`
- `OrderExecutor.sell_short(figi, quantity)`
- `OrderInfo.is_active(self)`
- `OrderInfo.is_cancelled(self)`
- `OrderInfo.is_filled(self)`
- `OrderInfo.to_dict(self)`
- `OrderPlacement.__init__(bot)`
- `OrderPlacement.cancel_all_orders(self)`
- `OrderPlacement.place_limit_order(figi, quantity, side, price)`
- `OrderPlacement.place_market_order(figi, quantity, side)`
- `OrderSide.emoji(self)`
- `OrderSide.name_ru(self)`
- `OrderSide.opposite(self)`
- `OrdersService.CancelOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.GetMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.GetOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.GetOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.GetOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.PostOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.PostOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.ReplaceOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersService.cancel_order(self)`
- `OrdersService.get_max_lots(request)`
- `OrdersService.get_order_price(request)`
- `OrdersService.get_order_state(self)`
- `OrdersService.get_orders(self)`
- `OrdersService.post_order(self)`
- `OrdersService.post_order_async(request)`
- `OrdersService.replace_order(request)`
- `OrdersServiceServicer.CancelOrder(request, context)`
- `OrdersServiceServicer.GetMaxLots(request, context)`
- `OrdersServiceServicer.GetOrderPrice(request, context)`
- `OrdersServiceServicer.GetOrderState(request, context)`
- `OrdersServiceServicer.GetOrders(request, context)`
- `OrdersServiceServicer.PostOrder(request, context)`
- `OrdersServiceServicer.PostOrderAsync(request, context)`
- `OrdersServiceServicer.ReplaceOrder(request, context)`
- `OrdersServiceStub.__init__(channel)`
- `OrdersStreamService.OrderStateStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersStreamService.TradesStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `OrdersStreamService.order_state_stream(self)`
- `OrdersStreamService.trades_stream(self)`
- `OrdersStreamServiceServicer.OrderStateStream(request, context)`
- `OrdersStreamServiceServicer.TradesStream(request, context)`
- `OrdersStreamServiceStub.__init__(channel)`
- `OvernightManager.__init__(bot)`
- `OvernightManager._create_decision(should_hold, reason, fee, expected_move, confidence, action, ticker, profit_pct)`
- `OvernightManager._get_market_trend(self)`
- `OvernightManager._get_position_attr(position, attr, default)`
- `OvernightManager._get_position_figi(position)`
- `OvernightManager._get_position_price(position)`
- `OvernightManager._get_position_quantity(position)`
- `OvernightManager._get_position_side(position)`
- `OvernightManager._get_position_ticker(position)`
- `OvernightManager._load_history(self)`
- `OvernightManager._predict_from_short_data(ticker, figi)`
- `OvernightManager._save_decision_history(decision, ticker, profit_pct)`
- `OvernightManager._save_history(self)`
- `OvernightManager.calculate_overnight_fee(position, days)`
- `OvernightManager.calculate_weekend_fee(position)`
- `OvernightManager.get_statistics(self)`
- `OvernightManager.manage_overnight_positions(self)`
- `OvernightManager.predict_next_day_move(ticker, figi)`
- `OvernightManager.should_hold_overnight(position, current_price, is_weekend)`
- `PackageGenerator.__init__(self)`
- `PackageGenerator._create_base_service(importer, out_dir)`
- `PackageGenerator._extende_types(self)`
- `PackageGenerator.generate_sources(proto_dir, out_dir, base_lib_dir)`
- `ParameterOptimizer.__init__(ticker, days)`
- `ParameterOptimizer._get_best_parameters(best_result)`
- `ParameterOptimizer._save_best_params_to_file(best_result)`
- `ParameterOptimizer.export_results(self)`
- `ParameterOptimizer.optimize(self)`
- `PerformanceAnalyzer.__init__(bot)`
- `PerformanceAnalyzer.analyze(self)`
- `PivotAnalyzer.__init__(left_bars, right_bars)`
- `PivotAnalyzer.calculate_pivot_levels(high, low, close, open_price, method)`
- `PivotAnalyzer.find_nearest_levels(current_price, levels)`
- `PivotAnalyzer.find_pivot_highs(high, left_bars, right_bars)`
- `PivotAnalyzer.find_pivot_lows(low, left_bars, right_bars)`
- `PortfolioPosition.__post_init__(self)`
- `PortfolioRebalancer.__init__(capital_manager, bot)`
- `PortfolioRebalancer._check_position_limits(pos)`
- `PortfolioRebalancer._execute_action(action)`
- `PortfolioRebalancer._get_current_positions(self)`
- `PortfolioRebalancer._get_ticker_by_figi(figi)`
- `PortfolioRebalancer._rebalance_loop(self)`
- `PortfolioRebalancer._reduce_all_positions(self)`
- `PortfolioRebalancer.check_and_rebalance(self)`
- `PortfolioRebalancer.get_stats(self)`
- `PortfolioRebalancer.start(self)`
- `PortfolioRebalancer.stop(self)`
- `PortfolioStats.is_critical(self)`
- `PortfolioStats.is_margin_safe(self)`
- `PortfolioStats.margin_level(self)`
- `PortfolioStats.to_dict(self)`
- `PortfolioStats.utilization_pct(self)`
- `Position.__post_init__(self)`
- `Position.current_profit_amount(current_price)`
- `Position.current_profit_pct(current_price)`
- `Position.get_trailing_stop_price(current_price)`
- `Position.hold_hours(self)`
- `Position.hold_minutes(self)`
- `Position.position_value(self)`
- `Position.should_timeout(max_minutes)`
- `Position.should_trailing_stop(current_price)`
- `Position.to_dict(self)`
- `Position.update_high_low(current_price)`
- `PositionCache.__init__(default_ttl)`
- `PositionCache.clear(self)`
- `PositionCache.get(key)`
- `PositionCache.set(key, data, ttl)`
- `PositionCloser.__init__(bot)`
- `PositionCloser._emergency_close_long(figi, quantity, ticker)`
- `PositionCloser._emergency_close_short(figi, quantity, ticker, is_critical)`
- `PositionCloser._get_lot(figi)`
- `PositionCloser._remove_position(figi)`
- `PositionCloser._round_price(price)`
- `PositionCloser._update_position_quantity(figi, new_quantity)`
- `PositionCloser.close_all_positions(self)`
- `PositionCloser.close_all_positions_forced(session, minutes_left)`
- `PositionCloser.close_by_pnl_threshold(max_loss)`
- `PositionCloser.close_losing_positions(self)`
- `PositionCloser.close_position(figi, quantity)`
- `PositionCloser.close_profitable_positions(self)`
- `PositionCloser.emergency_close_all(self)`
- `PositionCloser.emergency_close_shorts(self)`
- `PositionCloser.sync_existing_positions(self)`
- `PositionDiagnostic.__init__(self)`
- `PositionDiagnostic._check_api(self)`
- `PositionDiagnostic._check_capital(self)`
- `PositionDiagnostic._check_instruments(self)`
- `PositionDiagnostic._get_figi_by_ticker(ticker)`
- `PositionDiagnostic._print_summary(self)`
- `PositionDiagnostic._test_direct_purchase(self)`
- `PositionDiagnostic._test_filtering_detailed(self)`
- `PositionDiagnostic._test_signal_detection(self)`
- `PositionDiagnostic.run_diagnostic(self)`
- `PositionManager.__init__(self)`
- `PositionManager._cancel_stop_orders(position)`
- `PositionManager._close_position(position, current_price, reason, profit_pct)`
- `PositionManager._get_positions_with_pnl(self)`
- `PositionManager._get_ticker_by_figi(figi)`
- `PositionManager._get_timeout_for_position(position, profit_pct)`
- `PositionManager._is_otc_instrument(figi)`
- `PositionManager._round_price_for_order(price, figi)`
- `PositionManager.add_position(figi, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop, ticker)`
- `PositionManager.add_temp_skip(figi, minutes)`
- `PositionManager.add_temp_skip_adaptive(figi, error_code, minutes)`
- `PositionManager.add_to_blacklist(figi, minutes)`
- `PositionManager.apply_three_rules(available_funds, total_capital)`
- `PositionManager.can_open_new_position(available_funds, total_capital)`
- `PositionManager.check_all_positions(self)`
- `PositionManager.check_critical_margin(self)`
- `PositionManager.cleanup_expired_skips(self)`
- `PositionManager.clear_all_skips(self)`
- `PositionManager.close_position(figi, quantity)`
- `PositionManager.emergency_close_all_positions(self)`
- `PositionManager.emergency_close_worst_positions(max_to_close)`
- `PositionManager.get_all_blocked(self)`
- `PositionManager.get_all_positions(self)`
- `PositionManager.get_position(figi)`
- `PositionManager.get_position_status_summary(self)`
- `PositionManager.get_skip_remaining_seconds(figi)`
- `PositionManager.init_advanced_managers(bot)`
- `PositionManager.is_margin_trading_allowed(self)`
- `PositionManager.is_temp_blacklisted(figi)`
- `PositionManager.is_temp_skipped(figi)`
- `PositionManager.is_trading_allowed(figi)`
- `PositionManager.manage_long_position(position, current_price)`
- `PositionManager.manage_short_position(position, current_price)`
- `PositionManager.print_protection_status(self)`
- `PositionManager.remove_position(figi)`
- `PositionManager.set_stop_loss(figi, side, stop_price, max_attempts)`
- `PositionManager.set_take_profit(figi, side, take_profit_price, max_attempts)`
- `PositionManager.set_trading_bot(trading_bot)`
- `PositionManager.sync_with_broker(self)`
- `PositionManagerRefactored.__init__(bot)`
- `PositionManagerRefactored._close_position(position, current_price, reason)`
- `PositionManagerRefactored._set_stop_orders(position)`
- `PositionManagerRefactored.add_position(figi, ticker, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop)`
- `PositionManagerRefactored.check_all_positions(self)`
- `PositionManagerRefactored.get_all_positions(self)`
- `PositionManagerRefactored.get_position(figi)`
- `PositionManagerRefactored.remove_position(figi)`
- `PositionOpener.__init__(bot)`
- `PositionOpener._add_temp_skip(figi, error_code, minutes)`
- `PositionOpener._add_temp_skip_adaptive(figi, error_code, minutes)`
- `PositionOpener._adjust_to_lot(quantity, lot)`
- `PositionOpener._calculate_long_quantity(stock, quantity, available, available_margin)`
- `PositionOpener._calculate_short_quantity(stock, quantity, available, available_margin)`
- `PositionOpener._calculate_tf_allocation(multi_tf_result, total_capital)`
- `PositionOpener._check_existing_position(figi, ticker)`
- `PositionOpener._check_pending(pending_dict, key, stock_name)`
- `PositionOpener._check_protection_before_open(stock)`
- `PositionOpener._check_trading_status(figi, ticker)`
- `PositionOpener._is_instrument_ready_for_trading(figi, ticker)`
- `PositionOpener._register_position(stock, quantity, side, timeframe)`
- `PositionOpener._validate_short(stock, quantity)`
- `PositionOpener.get_protection_status(self)`
- `PositionOpener.open_long_market(stock, quantity)`
- `PositionOpener.open_short_market(stock, quantity)`
- `PositionOpener.print_protection_status(self)`
- `PositionRegistry.__init__(self)`
- `PositionRegistry.add(position)`
- `PositionRegistry.add_temp_skip(figi, minutes)`
- `PositionRegistry.add_to_blacklist(figi, minutes)`
- `PositionRegistry.clear(self)`
- `PositionRegistry.count(self)`
- `PositionRegistry.get(figi)`
- `PositionRegistry.get_all(self)`
- `PositionRegistry.is_blacklisted(figi)`
- `PositionRegistry.is_temp_skipped(figi)`
- `PositionRegistry.remove(figi)`
- `PositionRiskController.__init__(bot)`
- `PositionRiskController.check_position(position, current_price)`
- `PositionRiskController.should_close_all(positions)`
- `PositionSizer.__init__(bot)`
- `PositionSizer._calculate_long(stock, available_funds, score)`
- `PositionSizer._calculate_short(stock, available_funds, score)`
- `PositionSizer._get_minutes_to_end(self)`
- `PositionSizer._get_volatility(ticker)`
- `PositionSizer.calculate(stock, available_funds, score)`
- `PositionSizer.init_capital_manager(total_capital)`
- `PostOrderRequest.__post_init__(self)`
- `PostStopOrderRequest.__post_init__(self)`
- `PreMarketTrader.__init__(bot)`
- `PreMarketTrader._generate_reason(analysis, final_score, fundamental_data)`
- `PreMarketTrader._should_open_position(ticker, figi)`
- `PreMarketTrader._update_dynamic_params(total_capital)`
- `PreMarketTrader.analyze_pre_market_candidates(limit)`
- `PreMarketTrader.can_trade_now(self)`
- `PreMarketTrader.create_pre_market_plan(self)`
- `PreMarketTrader.get_current_session(self)`
- `PreMarketTrader.get_filled_orders_summary(self)`
- `PreMarketTrader.get_stats(self)`
- `PreMarketTrader.is_evening_session(self)`
- `PreMarketTrader.is_main_session(self)`
- `PreMarketTrader.is_pre_market_time(self)`
- `PreMarketTrader.load_pre_market_tickers(self)`
- `PreMarketTrader.monitor_orders(self)`
- `PreMarketTrader.place_pre_market_orders(self)`
- `PreMarketTrader.start(self)`
- `PreMarketTrader.stop(self)`
- `PriceCache.__init__(default_ttl)`
- `PriceCache.clear(self)`
- `PriceCache.get(figi)`
- `PriceCache.invalidate(figi)`
- `PriceCache.set(figi, price, ttl)`
- `PriceRounder.__init__(gateway)`
- `PriceRounder.clear_cache(self)`
- `PriceRounder.get_min_price_increment(figi)`
- `PriceRounder.round_price(figi, price)`
- `PriceRounder.round_price_safe(figi, price)`
- `ProfessionalBacktester.__init__(initial_balance, risk_per_trade, min_confidence, take_profit_pct, stop_loss_pct, max_positions, commission_pct, slippage_pct, warmup_candles, days, engine)`
- `ProfessionalBacktester._apply_slippage(price, side)`
- `ProfessionalBacktester._calculate_position_size(price)`
- `ProfessionalBacktester._close_position(pos, price, time, reason)`
- `ProfessionalBacktester._fetch_candles_moex(ticker, interval_minutes, days)`
- `ProfessionalBacktester._get_stats(ticker)`
- `ProfessionalBacktester._open_position(ticker, price, time, side, analysis)`
- `ProfessionalBacktester.export_results(ticker, stats)`
- `ProfessionalBacktester.load_historical_data(ticker)`
- `ProfessionalBacktester.plot_equity_curve(ticker)`
- `ProfessionalBacktester.run_single(ticker)`
- `ProjectAnalyzer.__init__(root_dir)`
- `ProjectAnalyzer._analyze_file(file_path)`
- `ProjectAnalyzer._find_python_files(self)`
- `ProjectAnalyzer._parse_class(node, content)`
- `ProjectAnalyzer._parse_function(node)`
- `ProjectAnalyzer.find_broken_methods(self)`
- `ProjectAnalyzer.scan(self)`
- `PrometheusMetrics.__init__(port, enabled)`
- `PrometheusMetrics.__new__(self)`
- `PrometheusMetrics._init_metrics(self)`
- `PrometheusMetrics.get_metrics_summary(self)`
- `PrometheusMetrics.increment_errors(count)`
- `PrometheusMetrics.record_api_request(latency, success)`
- `PrometheusMetrics.record_trade(direction, volume)`
- `PrometheusMetrics.start_server(self)`
- `PrometheusMetrics.update_bot_config(key, value)`
- `PrometheusMetrics.update_bot_status(running)`
- `PrometheusMetrics.update_cycle_count(count)`
- `PrometheusMetrics.update_daily_pnl(pnl)`
- `PrometheusMetrics.update_margin_rate(rate)`
- `PrometheusMetrics.update_portfolio(value, cash, positions_count)`
- `PrometheusMetrics.update_system_metrics(self)`
- `PrometheusMetrics.update_uptime(start_time)`
- `ProtobufImporter.__init__(parser, suffix, pyfiles)`
- `ProtobufImporter._init_imports(self)`
- `ProtobufImporter._read_proto(proto_file)`
- `ProtobufImporter.get_attribute(element_name, protobuf_package_name, importer)`
- `Quotation.__abs__(self)`
- `Quotation.__add__(other)`
- `Quotation.__eq__(other)`
- `Quotation.__ge__(other)`
- `Quotation.__gt__(other)`
- `Quotation.__hash__(self)`
- `Quotation.__init__(units, nano)`
- `Quotation.__le__(other)`
- `Quotation.__lt__(other)`
- `Quotation.__sub__(other)`
- `RateLimiter.__init__(self)`
- `RateLimiter.get_stats(self)`
- `RateLimiter.record_error(operation_type)`
- `RateLimiter.reset_errors(operation_type)`
- `RateLimiter.wait(operation_type)`
- `RequestError.__init__(code, details, metadata)`
- `ResistanceRule.apply(context)`
- `RetryClientInterceptor.__init__(retry_manager)`
- `RetryClientInterceptor._intercept_with_retry(continuation, client_call_details, request)`
- `RetryClientInterceptor.intercept_unary_unary(continuation, client_call_details, request)`
- `RetryManager._sleep(seconds_to_sleep)`
- `RetryManager.call_with_retries(call)`
- `RetryingClient.__init__(token, settings)`
- `SandboxClient.__init__(token)`
- `SandboxService.CancelSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.CancelSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.CloseSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.GetSandboxWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.OpenSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.PostSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.PostSandboxOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.PostSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.ReplaceSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.SandboxPayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SandboxService.cancel_sandbox_order(self)`
- `SandboxService.cancel_sandbox_stop_order(self)`
- `SandboxService.close_sandbox_account(self)`
- `SandboxService.get_operations_by_cursor(request)`
- `SandboxService.get_sandbox_accounts(self)`
- `SandboxService.get_sandbox_max_lots(self)`
- `SandboxService.get_sandbox_operations(self)`
- `SandboxService.get_sandbox_operations_by_cursor(request)`
- `SandboxService.get_sandbox_order_price(request)`
- `SandboxService.get_sandbox_order_state(self)`
- `SandboxService.get_sandbox_orders(self)`
- `SandboxService.get_sandbox_portfolio(self)`
- `SandboxService.get_sandbox_positions(self)`
- `SandboxService.get_sandbox_stop_orders(self)`
- `SandboxService.get_sandbox_withdraw_limits(self)`
- `SandboxService.open_sandbox_account(name)`
- `SandboxService.post_sandbox_order(self)`
- `SandboxService.post_sandbox_order_async(self)`
- `SandboxService.post_sandbox_stop_order(self)`
- `SandboxService.replace_sandbox_order(request)`
- `SandboxService.sandbox_pay_in(self)`
- `SandboxServiceServicer.CancelSandboxOrder(request, context)`
- `SandboxServiceServicer.CancelSandboxStopOrder(request, context)`
- `SandboxServiceServicer.CloseSandboxAccount(request, context)`
- `SandboxServiceServicer.GetSandboxAccounts(request, context)`
- `SandboxServiceServicer.GetSandboxMaxLots(request, context)`
- `SandboxServiceServicer.GetSandboxOperations(request, context)`
- `SandboxServiceServicer.GetSandboxOperationsByCursor(request, context)`
- `SandboxServiceServicer.GetSandboxOrderPrice(request, context)`
- `SandboxServiceServicer.GetSandboxOrderState(request, context)`
- `SandboxServiceServicer.GetSandboxOrders(request, context)`
- `SandboxServiceServicer.GetSandboxPortfolio(request, context)`
- `SandboxServiceServicer.GetSandboxPositions(request, context)`
- `SandboxServiceServicer.GetSandboxStopOrders(request, context)`
- `SandboxServiceServicer.GetSandboxWithdrawLimits(request, context)`
- `SandboxServiceServicer.OpenSandboxAccount(request, context)`
- `SandboxServiceServicer.PostSandboxOrder(request, context)`
- `SandboxServiceServicer.PostSandboxOrderAsync(request, context)`
- `SandboxServiceServicer.PostSandboxStopOrder(request, context)`
- `SandboxServiceServicer.ReplaceSandboxOrder(request, context)`
- `SandboxServiceServicer.SandboxPayIn(request, context)`
- `SandboxServiceStub.__init__(channel)`
- `ScoreAdjustmentCalculator.__init__(self)`
- `ScoreAdjustmentCalculator.adjust(score, patterns, supports, resistances, current_price, round_support, round_resistance)`
- `ScoreAdjustmentRule.__init__(weight)`
- `ScoreAdjustmentRule.apply(context)`
- `Series.__init__(data)`
- `Series.ewm(span, adjust)`
- `Series.mean(self)`
- `Service.__init__(channel, metadata)`
- `ServiceGenerator.__init__(importer, pyfile, protobuf_importer)`
- `ServiceGenerator._process_service(service, generator_cls)`
- `ServiceGenerator.process_aio_service(service)`
- `ServiceGenerator.process_sync_service(service)`
- `ServiceMethodGenerator.__init__(importer, protobuf_importer, pyfile)`
- `ServiceMethodGenerator.process_service_method(method)`
- `ServiceMethodStreamStreamFunctionGenerator.__get_function_body(method)`
- `ServiceMethodStreamStreamFunctionGenerator._get_function_body(method)`
- `ServiceMethodStreamUnaryFunctionGenerator._get_function_body(method)`
- `ServiceMethodUnaryStreamFunctionGenerator.__get_function_body(method)`
- `ServiceMethodUnaryStreamFunctionGenerator._get_function_body(method)`
- `ServiceMethodUnaryUnaryFunctionGenerator.__get_function_body(method)`
- `ServiceMethodUnaryUnaryFunctionGenerator._get_function_body(method)`
- `Services.__init__(channel, token, sandbox_token, app_name)`
- `Services.cancel_all_orders(account_id)`
- `Services.create_market_data_stream(self)`
- `Services.get_all_candles(self)`
- `Services.warmup_instruments_cache(self)`
- `SessionManager.__init__(bot)`
- `SessionManager._get_evening_session_tickers(self)`
- `SessionManager._is_trading_time_by_schedule(self)`
- `SessionManager._on_session_change(old_session, new_session)`
- `SessionManager._run(self)`
- `SessionManager.get_current_session(self)`
- `SessionManager.get_minutes_to_end(self)`
- `SessionManager.is_trading_allowed(ticker, figi)`
- `SessionManager.start(trading_bot)`
- `SessionManager.stop(self)`
- `SettingsManager.__init__(config_file)`
- `SettingsManager._apply_to_config(self)`
- `SettingsManager._load(self)`
- `SettingsManager._save(self)`
- `SettingsManager.get(key, default)`
- `SettingsManager.get_all(self)`
- `SettingsManager.get_settings_text(self)`
- `SettingsManager.reset_to_defaults(self)`
- `SettingsManager.set(key, value)`
- `Share.__post_init__(self)`
- `ShortController.__init__(bot)`
- `ShortController.auto_disable(total_capital)`
- `ShortController.can_open_short(total_capital)`
- `ShortController.check_short_availability(total_capital)`
- `ShortController.get_status_message(self)`
- `ShortValidationResult.can_open(self)`
- `ShortValidationResult.should_use_limit(self)`
- `ShortValidationResult.to_dict(self)`
- `ShutdownHandler.__init__(bot)`
- `ShutdownHandler._close_all_positions(self)`
- `ShutdownHandler._save_state(self)`
- `ShutdownHandler._should_close_positions(self)`
- `ShutdownHandler.shutdown(self)`
- `SignalAggregator.__init__(self)`
- `SignalAggregator.aggregate(mtf_signal, volume_profile_signal, volatility_signal, levels_signal, technical_signal)`
- `SignalAnalyzer.__init__(bot)`
- `SignalAnalyzer._calculate_confidence(technical, fundamental)`
- `SignalAnalyzer._get_capital(self)`
- `SignalAnalyzer._get_fundamental_analysis(ticker)`
- `SignalAnalyzer._get_technical_analysis(figi, ticker, name, is_backtest)`
- `SignalAnalyzer.analyze_stock(figi, ticker, name, is_backtest)`
- `SignalAnalyzer.clear_cache(self)`
- `SignalAnalyzer.get_cache_stats(self)`
- `SignalAnalyzer.get_cached_analysis(ticker)`
- `SignalExecutor.__init__(services, settings)`
- `SignalExecutor.execute_close_long_market_order(signal)`
- `SignalExecutor.execute_close_short_market_order(signal)`
- `SignalExecutor.execute_open_long_market_order(signal)`
- `SignalExecutor.execute_open_short_market_order(signal)`
- `SignalResult.confidence(self)`
- `SignalResult.signal_type(self)`
- `SignalResult.to_dict(self)`
- `SignalService.GetSignals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SignalService.GetStrategies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `SignalService.get_signals(self)`
- `SignalService.get_strategies(self)`
- `SignalServiceServicer.GetSignals(request, context)`
- `SignalServiceServicer.GetStrategies(request, context)`
- `SignalServiceStub.__init__(channel)`
- `SignalType.emoji(self)`
- `SignalsService.get_signals(self)`
- `SignalsService.get_strategies(self)`
- `SourceGenerator.__init__(proto_file, out_dir, pyfile, parser, type_mapper, global_importer, protobuf_importer)`
- `SourceGenerator._read_proto(self)`
- `SourceGenerator.generate_source(self)`
- `StockAnalysis.side(self)`
- `StockAnalysis.signal_strength(self)`
- `StockAnalysis.to_dict(self)`
- `StockCandidate.quantity(self)`
- `StockCandidate.ticker_display(self)`
- `StockCandidate.to_dict(self)`
- `StockScanner.__init__(bot)`
- `StockScanner._analyze_multi_timeframe(ticker, figi, timeframes)`
- `StockScanner._analyze_parallel(stocks, prices, is_short_disabled, min_price, max_price, max_lot_allowed)`
- `StockScanner._check_delta_condition(ticker, figi)`
- `StockScanner._fast_filter(all_shares, max_lot_allowed, min_price, max_price)`
- `StockScanner._get_prices_parallel(stocks)`
- `StockScanner._is_tradable_cached(figi, ticker)`
- `StockScanner.clear_cache(self)`
- `StockScanner.get_cache_stats(self)`
- `StockScanner.print_cache_stats(self)`
- `StockScanner.scan(available_funds, force_refresh)`
- `StopOrderManager.__init__(bot)`
- `StopOrderManager.cancel_stop_loss(figi)`
- `StopOrderManager.cancel_take_profit(figi)`
- `StopOrderManager.set_stop_loss(figi, side, stop_price, quantity)`
- `StopOrderManager.set_take_profit(figi, side, tp_price, quantity)`
- `StopOrdersService.CancelStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `StopOrdersService.GetStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `StopOrdersService.PostStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `StopOrdersService.cancel_stop_order(self)`
- `StopOrdersService.get_stop_orders(self)`
- `StopOrdersService.post_stop_order(self)`
- `StopOrdersServiceServicer.CancelStopOrder(request, context)`
- `StopOrdersServiceServicer.GetStopOrders(request, context)`
- `StopOrdersServiceServicer.PostStopOrder(request, context)`
- `StopOrdersServiceStub.__init__(channel)`
- `StrategyEngine.__init__(config)`
- `StrategyEngine._calculate_atr(candles, period)`
- `StrategyEngine._calculate_bollinger(prices, period, std_devs)`
- `StrategyEngine._calculate_macd(prices)`
- `StrategyEngine._calculate_rsi(prices, period)`
- `StrategyEngine.analyze_signal(prices, volumes, name, candles)`
- `StrategyPlotter.get_candle_plot_kwargs(strategy_events)`
- `StrategyPlotter.get_plot_kwargs(strategy_events, ax)`
- `StrategyPlotter.get_signal_plot_kwargs(strategy_events)`
- `StrategyPlotter.plot(strategy_events)`
- `StrategySettings.candle_interval_timedelta(self)`
- `StrategySupervisor.get_events(self)`
- `StrategySupervisor.get_events_of_type(self)`
- `StrategySupervisor.notify(event)`
- `SupportRule.apply(context)`
- `SyncServiceMethodGenerator.process_service_method(method)`
- `TBankClient.__init__(self)`
- `TBankClient._get_figi_by_ticker(ticker)`
- `TBankClient._get_ticker_by_figi(figi)`
- `TBankClient.account_id(self)`
- `TBankClient.buy(figi, quantity, use_market)`
- `TBankClient.can_place_stop_orders(figi)`
- `TBankClient.cancel_order(order_id)`
- `TBankClient.cancel_stop_order(stop_order_id)`
- `TBankClient.check_margin_trading_allowed(self)`
- `TBankClient.check_qual_status(self)`
- `TBankClient.emulate_order(figi, quantity, direction, price)`
- `TBankClient.get_active_orders(self)`
- `TBankClient.get_all_shares(limit)`
- `TBankClient.get_available_funds(self)`
- `TBankClient.get_candles(figi, days, interval_minutes)`
- `TBankClient.get_candles_fast(figi, interval_seconds, days)`
- `TBankClient.get_current_price(figi)`
- `TBankClient.get_margin_info(self)`
- `TBankClient.get_max_lots(figi, direction, price)`
- `TBankClient.get_operations_by_cursor(from_date, to_date, cursor, limit)`
- `TBankClient.get_order_price(figi, direction, quantity, price)`
- `TBankClient.get_order_price_info(figi, direction, quantity, price)`
- `TBankClient.get_positions(self)`
- `TBankClient.get_recommended_order_type(figi, score)`
- `TBankClient.get_stop_orders(self)`
- `TBankClient.get_timeout_stats(self)`
- `TBankClient.get_trading_status(figi)`
- `TBankClient.get_user_info(self)`
- `TBankClient.get_user_tariff(self)`
- `TBankClient.is_confirmation_required(figi)`
- `TBankClient.is_instrument_tradable(figi)`
- `TBankClient.place_limit_order(figi, quantity, direction, target_price)`
- `TBankClient.place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
- `TBankClient.place_stop_loss_order(figi, quantity, stop_price, side)`
- `TBankClient.place_take_profit_order(figi, quantity, take_profit_price, side)`
- `TBankClient.sell(figi, quantity, use_market)`
- `TBankClient.sell_short(figi, quantity)`
- `TBankClient.validate_order_before_send(figi, quantity, direction, price)`
- `TInvestCandlesClient.__init__(token)`
- `TInvestCandlesClient._get_client(self)`
- `TInvestCandlesClient.get_candles(figi, interval_minutes, days, limit)`
- `TInvestCandlesClient.get_current_price(figi)`
- `TInvestCandlesClient.get_figi_by_ticker(ticker)`
- `TTLCache.__contains__(key)`
- `TTLCache.__init__(maxsize, ttl, timer, getsizeof)`
- `TTLCache.__len__(self)`
- `TTLCache.__repr__(self)`
- `TTLCache._cleanup_expired(key)`
- `TTLCache._enforce_max_size(self)`
- `TTLCache.clear(self)`
- `TTLCache.clear_all(self)`
- `TTLCache.delete(key)`
- `TTLCache.exists(key)`
- `TTLCache.get(key, default)`
- `TTLCache.get_stats(self)`
- `TTLCache.get_ttl(key)`
- `TTLCache.items(self)`
- `TTLCache.keys(self)`
- `TTLCache.set(key, value, ttl)`
- `TechnicalAnalyzer.__init__(engine, capital)`
- `TechnicalAnalyzer._calculate_atr(prices, period)`
- `TechnicalAnalyzer._calculate_rsi(prices, period)`
- `TechnicalAnalyzer._cluster_levels(levels, tolerance)`
- `TechnicalAnalyzer._cluster_levels_advanced(levels, tolerance)`
- `TechnicalAnalyzer._fetch_candles_candlebuilder(ticker, interval_minutes, days)`
- `TechnicalAnalyzer._fetch_candles_moex(ticker, interval_minutes, days)`
- `TechnicalAnalyzer._find_support_resistance(prices)`
- `TechnicalAnalyzer._get_figi_by_ticker(ticker, tbank)`
- `TechnicalAnalyzer._get_optimal_interval(ticker, days)`
- `TechnicalAnalyzer.analyze_candle_patterns(candles)`
- `TechnicalAnalyzer.analyze_multi_timeframe(ticker, timeframes)`
- `TechnicalAnalyzer.analyze_stock(figi, name, ticker, is_backtest)`
- `TechnicalAnalyzer.analyze_stock_sync(figi, name, ticker, is_backtest)`
- `TechnicalAnalyzer.analyze_timeframe(candles, timeframe_minutes)`
- `TechnicalAnalyzer.calculate_delta(high, low, open_price, close)`
- `TechnicalAnalyzer.calculate_dynamic_sltp(prices, volumes, side)`
- `TechnicalAnalyzer.fetch_candles(ticker, interval_minutes, days)`
- `TechnicalAnalyzer.find_support_resistance_advanced(candles)`
- `TechnicalAnalyzer.get_volatility_adjusted_params(prices, base_params)`
- `TechnicalAnalyzer.log_candle_patterns(patterns, ticker)`
- `TechnicalAnalyzer.should_enter_long_by_delta(candle)`
- `TechnicalAnalyzer.should_enter_short_by_delta(candle)`
- `TechnicalIndicators.calculate_atr(candles, period)`
- `TechnicalIndicators.calculate_bollinger(prices, period, std_dev)`
- `TechnicalIndicators.calculate_macd(prices, fast, slow, signal)`
- `TechnicalIndicators.calculate_moving_averages(prices, periods)`
- `TechnicalIndicators.calculate_obv(prices, volumes)`
- `TechnicalIndicators.calculate_rsi(prices, period)`
- `TechnicalIndicators.calculate_vwap(candles)`
- `TelegramBot.__init__(trading_bot)`
- `TelegramBot._background_worker(self)`
- `TelegramBot._clear_user_state(chat_id)`
- `TelegramBot._get_user_state(chat_id)`
- `TelegramBot._process_setting_value(chat_id, text)`
- `TelegramBot._send_message(message, parse_mode)`
- `TelegramBot._show_settings_menu(chat_id)`
- `TelegramBot.cancel_order(chat_id)`
- `TelegramBot.clear_validation_cache(self)`
- `TelegramBot.close_all_positions(chat_id)`
- `TelegramBot.execute_order(chat_id)`
- `TelegramBot.get_balance_text(self)`
- `TelegramBot.get_config_text(self)`
- `TelegramBot.get_help_text(self)`
- `TelegramBot.get_margin_text(self)`
- `TelegramBot.get_pnl_text(self)`
- `TelegramBot.get_portfolio_text(self)`
- `TelegramBot.get_positions_text(self)`
- `TelegramBot.get_reply_menu_buttons(self)`
- `TelegramBot.get_status_text(chat_id)`
- `TelegramBot.process_command(command, chat_id)`
- `TelegramBot.process_price_input(chat_id, price_str)`
- `TelegramBot.process_quantity_input(chat_id, quantity_str)`
- `TelegramBot.process_settings_input(chat_id, text)`
- `TelegramBot.process_ticker_input(chat_id, ticker)`
- `TelegramBot.send_reply_menu(chat_id)`
- `TelegramBot.start(self)`
- `TelegramBot.start_buy_flow(chat_id)`
- `TelegramBot.start_sell_flow(chat_id)`
- `TelegramBot.stop(self)`
- `TelegramNotifier.__init__(self)`
- `TelegramNotifier._init_connection(self)`
- `TelegramNotifier._send_reply_keyboard_sync(chat_id, text, buttons)`
- `TelegramNotifier._send_sync(message, parse_mode)`
- `TelegramNotifier._start_worker(self)`
- `TelegramNotifier._worker(self)`
- `TelegramNotifier.send(message, parse_mode)`
- `TelegramNotifier.send_async(message, parse_mode)`
- `TelegramNotifier.send_error(message)`
- `TelegramNotifier.send_info(message)`
- `TelegramNotifier.send_message(message, parse_mode)`
- `TelegramNotifier.send_reply_keyboard(chat_id, text, buttons)`
- `TelegramNotifier.send_shutdown(self)`
- `TelegramNotifier.send_startup(total_capital, min_trade_amount, stop_loss_pct)`
- `TelegramNotifier.send_success(message)`
- `TelegramNotifier.send_trade_closed(side, reason, profit_pct, profit_amount)`
- `TelegramNotifier.send_trade_opened(side, name, quantity, price)`
- `TelegramNotifier.send_warning(message)`
- `TelegramNotifier.stop(self)`
- `TelegramProxyDetector.__init__(bot_token)`
- `TelegramProxyDetector._check_api(self)`
- `TelegramProxyDetector.get_session(self)`
- `TelegramProxyDetector.should_use_telegram(self)`
- `TestAsyncMarketData.test_get_candles(async_services, marketdata_service, candle_interval, from_, to, expected)`
- `TestAsyncOrdersCanceling.test_cancels_all_orders(async_services, orders_service, stop_orders_service, account_id, orders, stop_orders)`
- `TestCachedLoad._get_date_point_by_index(self)`
- `TestCachedLoad.assert_distinct_candles(candles, interval_delta)`
- `TestCachedLoad.assert_file_count(cache_storage, count)`
- `TestCachedLoad.assert_has_cached_ranges(cache_storage, ranges)`
- `TestCachedLoad.assert_in_range(result_candles, start, end, interval)`
- `TestCachedLoad.get_by_range_and_assert_has_cache(range, has_from_net, figi, interval, market_data_cache, market_data_service)`
- `TestCachedLoad.get_by_range_and_assert_ranges(request_range, from_cache_ranges, from_net_ranges, figi, interval, market_data_cache, market_data_service)`
- `TestCachedLoad.test_creates_files_with_correct_extensions(market_data_service, market_data_cache, settings, log, figi)`
- `TestCachedLoad.test_loads_cache_merge_in_right(market_data_service, market_data_cache, settings, log, figi)`
- `TestCachedLoad.test_loads_cache_merge_out(market_data_service, market_data_cache, settings, log, figi)`
- `TestCachedLoad.test_loads_cache_merge_out_right(market_data_service, market_data_cache, settings, log, figi)`
- `TestCachedLoad.test_loads_cache_miss(market_data_service, market_data_cache, settings, figi)`
- `TestCachedLoad.test_loads_from_cache_and_left_from_net(market_data_service, market_data_cache, figi)`
- `TestCachedLoad.test_loads_from_cache_and_right_from_net(market_data_service, market_data_cache, figi)`
- `TestCachedLoad.test_loads_from_net(market_data_cache, figi)`
- `TestCachedLoad.test_loads_from_net_then_from_cache(market_data_service, market_data_cache, log, figi)`
- `TestGetAllCandles.test_deduplicates(figi, mocker, market_data_service, from_, to, candles_response, interval, historical_candle)`
- `TestGetAllCandles.test_get_all_candles(figi, mocker, market_data_service, from_, to, candles_response, interval, call_count, use_to)`
- `TestInstrumentsCache.test_cache(method_to_cache, mocker, instrument_response)`
- `TestMovingAverageStrategyTrader.test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`
- `TestMovingAverageStrategyTraderInSandbox.test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog)`
- `TestMovingAverageStrategyTraderRealMarketData.test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`
- `TestOrdersCanceler.test_cancels_all_orders(services, orders_service, stop_orders_service, account_id, orders, stop_orders)`
- `TestProtobufToDataclass.test_protobuf_to_dataclass_does_not_raise_by_default(unsupported_model, caplog)`
- `TestProtobufToDataclass.test_protobuf_to_dataclass_does_not_raise_when_set_true(unsupported_model, use_default_enum_if_error)`
- `TestProtobufToDataclass.test_protobuf_to_dataclass_does_raise_when_set_false(unsupported_model, use_default_enum_if_error)`
- `TestQuotationArithmetic.test_abs(quotation)`
- `TestQuotationArithmetic.test_comparison(quotation_left, quotation_right, comparator)`
- `TestQuotationArithmetic.test_decimal_to_quotation(decimal, quotation)`
- `TestQuotationArithmetic.test_nano_overfill_transfers(units, nano)`
- `TestQuotationArithmetic.test_operations(quotation_left, quotation_right, operation)`
- `TestQuotationArithmetic.test_quotation_to_decimal(quotation, decimal)`
- `TestSandboxCachedLoad.test_same_from_net_and_cache(sandbox_service, calls_kwargs)`
- `TestSandboxOperations.test_cancel_sandbox_order(sandbox_service, order, account_id)`
- `TestSandboxOperations.test_close_sandbox_account(sandbox_service)`
- `TestSandboxOperations.test_get_sandbox_accounts(sandbox_service, account_id)`
- `TestSandboxOperations.test_get_sandbox_operations(sandbox_service, account_id, order, figi)`
- `TestSandboxOperations.test_get_sandbox_order_state(sandbox_service, order, account_id, instrument_id, direction, quantity)`
- `TestSandboxOperations.test_get_sandbox_orders(sandbox_service, order, account_id)`
- `TestSandboxOperations.test_get_sandbox_portfolio(sandbox_service, account_id, initial_balance_pay_in)`
- `TestSandboxOperations.test_get_sandbox_positions(sandbox_service, account_id, order, order_type)`
- `TestSandboxOperations.test_open_sandbox_account(sandbox_service)`
- `TestSandboxOperations.test_post_sandbox_order(sandbox_service, order, instrument_id, direction, quantity)`
- `TestSandboxOperations.test_post_sandbox_order_async(sandbox_service, async_order, instrument_id, direction, quantity, async_order_id)`
- `TestSandboxOperations.test_sandbox_cancel_stop_order(sandbox_service, account_id)`
- `TestSandboxOperations.test_sandbox_get_order_prices(sandbox_service, account_id, instrument_id)`
- `TestSandboxOperations.test_sandbox_get_stop_orders(sandbox_service, account_id, stop_order_status)`
- `TestSandboxOperations.test_sandbox_pay_in(sandbox_service, account_id, initial_balance_pay_in)`
- `TestSandboxOperations.test_sandbox_post_stop_order(sandbox_service, account_id, instrument_id, stop_order_direction, quantity, price)`
- `TestTTLCache._assert_ttl_cache(ttl_cache_class, expires)`
- `TestTTLCache.test_overriden_cache(self)`
- `TestTTLCache.test_standard_cache(self)`
- `TickerValidator.__init__(bot)`
- `TickerValidator._perform_validation(ticker)`
- `TickerValidator.clear_cache(self)`
- `TickerValidator.get_cached_validation(ticker)`
- `TickerValidator.get_stats(self)`
- `TickerValidator.validate(ticker, force)`
- `TradeInstrument.__post_init__(self)`
- `TradeResult.holding_minutes(self)`
- `TradeResult.is_profitable(self)`
- `TradeResult.to_dict(self)`
- `Trader.__init__(strategy, services, settings)`
- `Trader._convert_candle(candle)`
- `Trader._convert_historic_candles_into_candle_events(historic_candles)`
- `Trader._load_candles(period)`
- `TradesStreamManager.__init__(parent_manager)`
- `TradesStreamManager._get_request(subscription_action, instruments)`
- `TradingBot.__init__(self)`
- `TradingBot._get_available_balance(self)`
- `TradingBot._get_detailed_pnl(self)`
- `TradingBot._get_portfolio(self)`
- `TradingBot._get_tbank(self)`
- `TradingBot._get_ticker_by_figi(figi)`
- `TradingBot._save_daily_stats(self)`
- `TradingBot._save_state_to_db(self)`
- `TradingBot._update_flask_status(total)`
- `TradingBot.check_and_close_if_margin_high(self)`
- `TradingBot.clear_cache(self)`
- `TradingBot.clear_scanner_cache(self)`
- `TradingBot.clear_validation_cache(self)`
- `TradingBot.emergency_close_all_positions(self)`
- `TradingBot.emergency_close_all_shorts(self)`
- `TradingBot.get_all_cache_stats(self)`
- `TradingBot.get_available_balance(self)`
- `TradingBot.get_cache_stats(self)`
- `TradingBot.get_detailed_metrics(self)`
- `TradingBot.get_detailed_pnl(self)`
- `TradingBot.get_margin_status(self)`
- `TradingBot.get_portfolio(self)`
- `TradingBot.get_scanner_cache_stats(self)`
- `TradingBot.get_validation_cache_stats(self)`
- `TradingBot.get_validation_stats(self)`
- `TradingBot.health_check(self)`
- `TradingBot.is_market_open(ticker)`
- `TradingBot.print_all_cache_stats(self)`
- `TradingBot.print_cache_stats(self)`
- `TradingBot.print_scanner_cache_stats(self)`
- `TradingBot.start(self)`
- `TradingBot.stop(self)`
- `TradingConfig.__post_init__(self)`
- `TradingConfig.can_use_margin(total_capital)`
- `TradingConfig.check_reserve_after_trade(available_funds, trade_cost)`
- `TradingConfig.emergency_disable_short(margin_rate, consecutive_losses)`
- `TradingConfig.get_adaptive_cycle(capital)`
- `TradingConfig.get_adaptive_long_threshold(capital)`
- `TradingConfig.get_adaptive_max_positions(capital)`
- `TradingConfig.get_adaptive_min_trade_amount(capital)`
- `TradingConfig.get_adaptive_params_by_volatility(capital, volatility)`
- `TradingConfig.get_adaptive_position_size(capital)`
- `TradingConfig.get_adaptive_short_threshold(capital)`
- `TradingConfig.get_adaptive_stop_loss(capital)`
- `TradingConfig.get_adaptive_take_profit(capital)`
- `TradingConfig.get_adaptive_timeout(capital)`
- `TradingConfig.get_adaptive_trailing(capital)`
- `TradingConfig.get_adaptive_volume_spike(capital)`
- `TradingConfig.get_adaptive_vwap_threshold(capital)`
- `TradingConfig.get_cache_settings(capital)`
- `TradingConfig.get_cache_ttl_for_mode(capital, cache_type)`
- `TradingConfig.get_capital_mode(capital)`
- `TradingConfig.get_dynamic_timeframes(session_minutes, step)`
- `TradingConfig.get_max_drawdown_for_mode(capital)`
- `TradingConfig.get_max_positions_for_timeframe(timeframe)`
- `TradingConfig.get_protection_config_summary(self)`
- `TradingConfig.get_sltp_from_risk(capital, volatility)`
- `TradingConfig.get_timeframe_drawdown_limit(timeframe)`
- `TradingConfig.get_timeout_for_mode(capital)`
- `TradingConfig.get_trading_style_name(capital)`
- `TradingConfig.get_volatility_adjustment(volatility)`
- `TradingConfig.is_timeframe_blocked(timeframe, drawdown)`
- `TradingConfig.is_trading_allowed_by_capital(capital)`
- `TradingConfig.print_protection_config(self)`
- `TradingConfig.should_recover_timeframe(timeframe, drawdown)`
- `TradingConfig.update_market_conditions(volatility, trend)`
- `TradingConfig.update_short_settings(total_capital)`
- `TradingLoop.__init__(bot)`
- `TradingLoop._adaptive_configuration(total_capital)`
- `TradingLoop._apply_trading_parameters(self)`
- `TradingLoop._calculate_sleep_time(cycle_time)`
- `TradingLoop._check_margin(self)`
- `TradingLoop._check_overnight_positions(self)`
- `TradingLoop._check_positions(self)`
- `TradingLoop._check_trading_time(self)`
- `TradingLoop._close_by_time(current_time, positions)`
- `TradingLoop._close_positions_if_needed(positions, total_capital)`
- `TradingLoop._configure_short(total_capital)`
- `TradingLoop._get_capital(self)`
- `TradingLoop._get_consecutive_losses(self)`
- `TradingLoop._get_positions(self)`
- `TradingLoop._handle_margin_status(margin_rate)`
- `TradingLoop._is_exchange_time(self)`
- `TradingLoop._is_holiday(self)`
- `TradingLoop._log_configuration(self)`
- `TradingLoop._log_final_stats(self)`
- `TradingLoop._log_positions(positions)`
- `TradingLoop._log_status(total_capital, positions_count, margin_rate)`
- `TradingLoop._open_positions(total_capital, available_funds, current_positions)`
- `TradingLoop._run(self)`
- `TradingLoop._sync_positions(self)`
- `TradingLoop._update_flask_status(total_capital)`
- `TradingLoop._update_market_conditions(self)`
- `TradingLoop._update_trading_mode(self)`
- `TradingLoop.cleanup_memory(self)`
- `TradingLoop.start(self)`
- `TradingLoop.stop(self)`
- `TradingOrchestrator.__init__(bot)`
- `TradingOrchestrator._calculate_sleep_time(cycle_duration)`
- `TradingOrchestrator._can_open_position(stock)`
- `TradingOrchestrator._check_margin(self)`
- `TradingOrchestrator._check_positions(self)`
- `TradingOrchestrator._get_available_funds(self)`
- `TradingOrchestrator._get_available_stocks(available)`
- `TradingOrchestrator._get_capital(self)`
- `TradingOrchestrator._get_positions(self)`
- `TradingOrchestrator._is_trading_time(self)`
- `TradingOrchestrator._open_position(stock, available)`
- `TradingOrchestrator._open_positions(total_capital, available, current_positions)`
- `TradingOrchestrator._run(self)`
- `TradingOrchestrator._save_state(self)`
- `TradingOrchestrator._sleep(seconds)`
- `TradingOrchestrator._update_market_conditions(self)`
- `TradingOrchestrator._update_status(total, positions)`
- `TradingOrchestrator.get_stats(self)`
- `TradingOrchestrator.start(self)`
- `TradingOrchestrator.stop(self)`
- `TradingStyle.emoji(self)`
- `TrailingStopManager.__init__(bot)`
- `TrailingStopManager._check_single(figi, stop)`
- `TrailingStopManager._monitor_trailing_stop(trailing_id)`
- `TrailingStopManager.add_trailing_stop(figi, activation_price, trailing_pct)`
- `TrailingStopManager.cancel_trailing_stop(trailing_id)`
- `TrailingStopManager.check_all(self)`
- `TrailingStopManager.check_chebotarev_stops(positions, prices, atrs)`
- `TrailingStopManager.get_trailing_status(self)`
- `TrailingStopManager.set_chebotarev_trailing_stop(position, current_price, highest_price, atr)`
- `TrailingStopManager.set_trailing_stop(ticker, figi, quantity, trailing_percent, current_price)`
- `UnifiedParameterOptimizer.__init__(ticker, capital, days)`
- `UnifiedParameterOptimizer._calculate_score(result, params)`
- `UnifiedParameterOptimizer._get_adaptive_param_grid(self)`
- `UnifiedParameterOptimizer._get_best_parameters(self)`
- `UnifiedParameterOptimizer._get_risk_level(self)`
- `UnifiedParameterOptimizer._load_cached_data(self)`
- `UnifiedParameterOptimizer._save_results(self)`
- `UnifiedParameterOptimizer.optimize(verbose)`
- `UsersService.CurrencyTransfer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.GetAccountValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.GetAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.GetBankAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.GetInfo(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.GetMarginAttributes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.GetUserTariff(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.PayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `UsersService.currency_transfer(request)`
- `UsersService.get_account_values(request)`
- `UsersService.get_accounts(self)`
- `UsersService.get_bank_accounts(self)`
- `UsersService.get_info(self)`
- `UsersService.get_margin_attributes(self)`
- `UsersService.get_user_tariff(self)`
- `UsersService.pay_in(request)`
- `UsersServiceServicer.CurrencyTransfer(request, context)`
- `UsersServiceServicer.GetAccountValues(request, context)`
- `UsersServiceServicer.GetAccounts(request, context)`
- `UsersServiceServicer.GetBankAccounts(request, context)`
- `UsersServiceServicer.GetInfo(request, context)`
- `UsersServiceServicer.GetMarginAttributes(request, context)`
- `UsersServiceServicer.GetUserTariff(request, context)`
- `UsersServiceServicer.PayIn(request, context)`
- `UsersServiceStub.__init__(channel)`
- `ValidationCache.__init__(default_ttl_hours)`
- `ValidationCache.clear(self)`
- `ValidationCache.get(ticker)`
- `ValidationCache.set(ticker, passed, stats)`
- `ValidationService.__init__(gateway, price_rounder)`
- `ValidationService._check_margin_trading(self)`
- `ValidationService._has_position(figi)`
- `ValidationService.validate_order(figi, quantity, direction, price)`
- `VolatilityHarvester.__init__(self)`
- `VolatilityHarvester.calculate_volatility(prices)`
- `VolatilityHarvester.get_entry_signal(prices, current_volatility)`
- `VolumeProfileAnalyzer.__init__(price_buckets)`
- `VolumeProfileAnalyzer.calculate_profile(candles)`
- `VolumeProfileAnalyzer.get_key_levels(current_price, profile_points)`
- `Watchdog.__init__(bot, check_interval, max_idle_cycles, max_memory_mb, max_cpu_percent)`
- `Watchdog._check_bot_health(self)`
- `Watchdog._restart_bot(reason)`
- `Watchdog._watchdog_loop(self)`
- `Watchdog.get_stats(self)`
- `Watchdog.start(self)`
- `Watchdog.stop(self)`
- `WeekendTradingTest.__init__(live_mode)`
- `WeekendTradingTest._is_weekend_trading_allowed(self)`
- `WeekendTradingTest._print_summary(self)`
- `WeekendTradingTest._save_results(self)`
- `WeekendTradingTest._test_api_availability(self)`
- `WeekendTradingTest._test_instrument_list(self)`
- `WeekendTradingTest._test_is_weekend(self)`
- `WeekendTradingTest._test_place_order(self)`
- `WeekendTradingTest._test_price_fetching(self)`
- `WeekendTradingTest._test_trading_status(self)`
- `WeekendTradingTest._test_weekend_schedule(self)`
- `WeekendTradingTest.run(self)`
- `_ConsoleFormatter.format(record)`
- `_FileFormatter.format(record)`
- `__main__.run(cmd)`
- `__main__.run_executable(original_run)`
- `_error_hub._sanitize_value(value)`
- `_error_hub.decorator(func)`
- `_error_hub.handle_aio_error_hub_gen(self)`
- `_error_hub.handle_error_hub_gen(self)`
- `_error_hub.init_error_hub(client)`
- `_error_hub.sanitize_bearer_tokens(event, hint)`
- `_error_hub.wrapper(self)`
- `_errors.decorator(func)`
- `_errors.handle_aio_request_error(name)`
- `_errors.handle_aio_request_error_gen(name)`
- `_errors.handle_request_error(name)`
- `_errors.handle_request_error_gen(name)`
- `_errors.wrapper(self)`
- `_grpc_helpers.__init__(channel, metadata)`
- `_grpc_helpers._init_enum(enum_class, value)`
- `_grpc_helpers._update_field(field_type, protobuf_obj, field_name, field_value)`
- `_grpc_helpers.bool_field(number, group, optional)`
- `_grpc_helpers.bytes_field(number, group, optional)`
- `_grpc_helpers.dataclass_field(number, proto_type)`
- `_grpc_helpers.dataclass_to_protobuf(dataclass_obj, protobuf_obj)`
- `_grpc_helpers.datetime_to_ts(value)`
- `_grpc_helpers.double_field(number, group, optional)`
- `_grpc_helpers.enum_field(number, group, optional)`
- `_grpc_helpers.fixed32_field(number, group, optional)`
- `_grpc_helpers.fixed64_field(number, group, optional)`
- `_grpc_helpers.float_field(number, group, optional)`
- `_grpc_helpers.from_string(name)`
- `_grpc_helpers.get(field)`
- `_grpc_helpers.int32_field(number, group, optional)`
- `_grpc_helpers.int64_field(number, group, optional)`
- `_grpc_helpers.map_field(number, key_type, value_type, group)`
- `_grpc_helpers.message_field(number, group, wraps, optional)`
- `_grpc_helpers.protobuf_to_dataclass(pb_obj, dataclass_type)`
- `_grpc_helpers.sfixed32_field(number, group, optional)`
- `_grpc_helpers.sfixed64_field(number, group, optional)`
- `_grpc_helpers.sint32_field(number, group, optional)`
- `_grpc_helpers.sint64_field(number, group, optional)`
- `_grpc_helpers.string_field(number, group, optional)`
- `_grpc_helpers.to_unsafe_field_name(field_name)`
- `_grpc_helpers.ts_to_datetime(value)`
- `_grpc_helpers.uint32_field(number, group, optional)`
- `_grpc_helpers.uint64_field(number, group, optional)`
- `_quotation_patch.__abs__(self)`
- `_quotation_patch.__add__(other)`
- `_quotation_patch.__eq__(other)`
- `_quotation_patch.__ge__(other)`
- `_quotation_patch.__gt__(other)`
- `_quotation_patch.__hash__(self)`
- `_quotation_patch.__init__(units, nano)`
- `_quotation_patch.__le__(other)`
- `_quotation_patch.__lt__(other)`
- `_quotation_patch.__sub__(other)`
- `account_manager.__init__(services, strategy_settings)`
- `account_manager.ensure_marginal_trade(self)`
- `account_manager.get_current_balance(self)`
- `adaptive_tp_sl._calculate_atr(highs, lows, closes, period)`
- `adaptive_tp_sl._calculate_levels(current_price, side, atr_pct, rsi, trend, trend_strength, support, resistance)`
- `adaptive_tp_sl._calculate_rsi(closes, period)`
- `adaptive_tp_sl._default_levels(side)`
- `adaptive_tp_sl._detect_trend(closes)`
- `adaptive_tp_sl._extract_ohlc(candles)`
- `adaptive_tp_sl._find_support_resistance(closes, current_price)`
- `adaptive_tp_sl._get_candles(figi, days)`
- `adaptive_tp_sl.calculate(figi, current_price, side, days)`
- `advanced_strategy.__init__(self)`
- `advanced_strategy._cluster(prices, tolerance)`
- `advanced_strategy.aggregate(mtf_signal, volume_profile_signal, volatility_signal, levels_signal, technical_signal)`
- `advanced_strategy.analyze_trend(prices)`
- `advanced_strategy.calculate_profile(candles)`
- `advanced_strategy.calculate_volatility(prices)`
- `advanced_strategy.find_levels(candles)`
- `advanced_strategy.find_round_levels(current_price)`
- `advanced_strategy.find_waves(prices)`
- `advanced_strategy.get_entry_signal(prices, current_volatility)`
- `advanced_strategy.get_key_levels(current_price, profile_points)`
- `advanced_strategy.get_nearest_levels(price, supports, resistances)`
- `advanced_strategy.get_signal(candles_by_tf)`
- `advanced_strategy.identify_impulse(waves)`
- `all_candles.main(self)`
- `analyze_project.__init__(root_dir)`
- `analyze_project._analyze_file(file_path)`
- `analyze_project._find_python_files(self)`
- `analyze_project._parse_class(node, content)`
- `analyze_project._parse_function(node)`
- `analyze_project.find_broken_methods(self)`
- `analyze_project.generate_full_report(analyzer)`
- `analyze_project.generate_markdown_report(analyzer)`
- `analyze_project.main(self)`
- `analyze_project.scan(self)`
- `annotation_generator.process_annotation(annotation_type)`
- `api_gateway.__init__(token)`
- `api_gateway.account_id(self)`
- `api_gateway.cancel_order(order_id)`
- `api_gateway.cancel_stop_order(stop_order_id)`
- `api_gateway.client(self)`
- `api_gateway.get_all_shares(limit)`
- `api_gateway.get_candles(figi, from_date, to_date, interval)`
- `api_gateway.get_current_price(figi)`
- `api_gateway.get_instrument_by_figi(figi)`
- `api_gateway.get_margin_attributes(self)`
- `api_gateway.get_max_lots(figi, price)`
- `api_gateway.get_order_price(figi, direction, quantity, price)`
- `api_gateway.get_orders(self)`
- `api_gateway.get_positions(self)`
- `api_gateway.get_stop_orders(self)`
- `api_gateway.get_trading_status(figi)`
- `api_gateway.get_user_info(self)`
- `api_gateway.post_order(figi, quantity, direction, price, order_type, confirm_margin)`
- `api_gateway.post_stop_order(figi, quantity, stop_price, direction, confirm_margin)`
- `app._get_fundamental_bot(self)`
- `app._get_ticker_sector(ticker)`
- `app._get_watchlist(bot)`
- `app.bot_status(self)`
- `app.fundamental_history(ticker)`
- `app.fundamental_multipliers(self)`
- `app.fundamental_status(self)`
- `app.fundamental_summary(self)`
- `app.fundamental_ticker(ticker)`
- `app.fundamental_trends(self)`
- `app.fundamental_update(self)`
- `app.fundamental_watchlist(self)`
- `app.fundamental_watchlist_add(self)`
- `app.fundamental_watchlist_clear(self)`
- `app.health_check(self)`
- `app.health_detailed(self)`
- `app.init_app(self)`
- `app.internal_error(error)`
- `app.internal_update_status(self)`
- `app.liveness_check(self)`
- `app.metrics(self)`
- `app.moex_status(self)`
- `app.not_found(error)`
- `app.now_msk(self)`
- `app.ping(self)`
- `app.readiness_check(self)`
- `app.run_update(self)`
- `app.set_telegram_bot(bot)`
- `app.update_bot_status(running, cycle_count, positions, capital)`
- `app.update_single(self)`
- `app.validation_clear(self)`
- `app.validation_status(self)`
- `async_client.__init__(token)`
- `async_market_data_stream_manager.__aiter__(self)`
- `async_market_data_stream_manager.__anext__(self)`
- `async_market_data_stream_manager.__init__(market_data_stream)`
- `async_market_data_stream_manager._enqueue_resubscribe_requests(self)`
- `async_market_data_stream_manager._open_new_stream(self)`
- `async_market_data_stream_manager.stop(self)`
- `async_market_data_stream_manager.subscribe(market_data_request)`
- `async_market_data_stream_manager.unsubscribe(market_data_request)`
- `async_services.__init__(channel, token, sandbox_token, app_name)`
- `async_services.create_market_data_stream(self)`
- `async_utils.run_async(coro)`
- `backtest.__init__(ticker, days)`
- `backtest._apply_slippage(price, side)`
- `backtest._calculate_position_size(price)`
- `backtest._calculate_stats(self)`
- `backtest._calculate_volatility(prices)`
- `backtest._close_position(pos, price, time, reason)`
- `backtest._fetch_candles_moex(ticker, interval_minutes, days)`
- `backtest._get_best_parameters(best_result)`
- `backtest._get_stats(ticker)`
- `backtest._open_position(ticker, price, time, side, analysis)`
- `backtest._save_best_params_to_file(best_result)`
- `backtest._should_close(signal, position, current_price)`
- `backtest.export_results(self)`
- `backtest.get_cached_commission(self)`
- `backtest.get_report(self)`
- `backtest.load_historical_data(ticker)`
- `backtest.optimize(self)`
- `backtest.plot_equity_curve(ticker)`
- `backtest.run_backtest(signals, prices, volumes, timestamps)`
- `backtest.run_single(ticker)`
- `backtest_configs.mock_debug(msg)`
- `backtest_configs.mock_error(msg, exc_info)`
- `backtest_configs.mock_info(msg)`
- `backtest_configs.mock_success(msg)`
- `backtest_configs.mock_warning(msg)`
- `backtest_configs.test_strategies(ticker, days)`
- `backtest_runner.get_auto_commission(self)`
- `backtest_runner.mock_balance(amount)`
- `backtest_runner.mock_debug(msg)`
- `backtest_runner.mock_error(msg, exc_info)`
- `backtest_runner.mock_info(msg)`
- `backtest_runner.mock_sep(title)`
- `backtest_runner.mock_success(msg)`
- `backtest_runner.mock_trade(ticker, direction, qty, price)`
- `backtest_runner.mock_trade_profit(ticker, profit_pct, profit_amount)`
- `backtest_runner.mock_warning(msg)`
- `backtest_runner.run_backtest(ticker, days, optimize)`
- `base_generators.__init__(importer, protobuf_importer, pyfile)`
- `base_generators._add_function_body_imports(self)`
- `base_generators._get_annotation(class_type, is_stream)`
- `base_generators._get_args(input_class)`
- `base_generators._get_dataclass_from_protobuf_call(request_class_name)`
- `base_generators.create(method)`
- `base_retry_manager.__init__(settings)`
- `base_retry_manager.extract_seconds_to_sleep(metadata)`
- `base_retry_manager.get_initial_retries(self)`
- `base_service.__init__(channel, metadata)`
- `base_service_source_generator.__init__(importer)`
- `base_service_source_generator.create_source(self)`
- `bot.__init__(self)`
- `bot._get_available_balance(self)`
- `bot._get_detailed_pnl(self)`
- `bot._get_portfolio(self)`
- `bot._get_tbank(self)`
- `bot._get_ticker_by_figi(figi)`
- `bot._save_daily_stats(self)`
- `bot._save_state_to_db(self)`
- `bot._update_flask_status(total)`
- `bot.check_and_close_if_margin_high(self)`
- `bot.clear_cache(self)`
- `bot.clear_scanner_cache(self)`
- `bot.clear_validation_cache(self)`
- `bot.emergency_close_all_positions(self)`
- `bot.emergency_close_all_shorts(self)`
- `bot.get_all_cache_stats(self)`
- `bot.get_available_balance(self)`
- `bot.get_cache_stats(self)`
- `bot.get_detailed_metrics(self)`
- `bot.get_detailed_pnl(self)`
- `bot.get_margin_status(self)`
- `bot.get_portfolio(self)`
- `bot.get_scanner_cache_stats(self)`
- `bot.get_validation_cache_stats(self)`
- `bot.get_validation_stats(self)`
- `bot.health_check(self)`
- `bot.is_market_open(ticker)`
- `bot.print_all_cache_stats(self)`
- `bot.print_cache_stats(self)`
- `bot.print_scanner_cache_stats(self)`
- `bot.start(self)`
- `bot.stop(self)`
- `bot_diagnostic.__init__(self)`
- `bot_diagnostic._analyze_file(file_path)`
- `bot_diagnostic._find_python_files(self)`
- `bot_diagnostic._load_known_issues(self)`
- `bot_diagnostic._parse_class(node, content)`
- `bot_diagnostic._parse_function(node)`
- `bot_diagnostic.add_issue(issue)`
- `bot_diagnostic.add_pass(self)`
- `bot_diagnostic.analyze_logs(self)`
- `bot_diagnostic.check_book_compliance(self)`
- `bot_diagnostic.check_config(self)`
- `bot_diagnostic.find_broken_methods(self)`
- `bot_diagnostic.generate_markdown_report(output_file)`
- `bot_diagnostic.generate_report(output_file)`
- `bot_diagnostic.get_summary(self)`
- `bot_diagnostic.print_header(title, char)`
- `bot_diagnostic.run_diagnostics(self)`
- `bot_diagnostic.scan_project(self)`
- `cache.__init__(settings, services)`
- `cache._alias_key(self)`
- `cache._filter_complete_candles(candles)`
- `cache._get_candles_from_net(figi, interval, from_, to, instrument_id, candle_source_type)`
- `cache._get_figi_cache_storage(figi, interval)`
- `cache._get_instrument_name(method_name)`
- `cache._round_net_range(net_range, interval_delta)`
- `cache._with_saving_into_cache(storage, from_net)`
- `cache.cache_instrument_call(func)`
- `cache.get(instrument_name, id_type, class_code, id)`
- `cache.get_all_candles(self)`
- `cache.put(instrument_name, response)`
- `cache.sync_wrapper(self)`
- `cache_manager.__init__(config)`
- `cache_manager._get_hit_rate(hits, misses)`
- `cache_manager.add_temp_skip(figi, minutes)`
- `cache_manager.add_to_blacklist(figi, minutes)`
- `cache_manager.cleanup_expired(self)`
- `cache_manager.clear_all(self)`
- `cache_manager.get_figi_by_ticker(ticker)`
- `cache_manager.get_positions(self)`
- `cache_manager.get_price(figi)`
- `cache_manager.get_stats(self)`
- `cache_manager.get_ticker_by_figi(figi)`
- `cache_manager.get_validation(ticker)`
- `cache_manager.invalidate_positions(self)`
- `cache_manager.invalidate_price(figi)`
- `cache_manager.invalidate_validation(ticker)`
- `cache_manager.is_blacklisted(figi)`
- `cache_manager.is_temp_skipped(figi)`
- `cache_manager.print_stats(self)`
- `cache_manager.set_figi_ticker_mapping(figi, ticker)`
- `cache_manager.set_positions(positions, ttl)`
- `cache_manager.set_price(figi, price, ttl)`
- `cache_manager.set_validation(ticker, passed, stats)`
- `cache_settings.meta_file_context(meta_file_path)`
- `calculator.__init__(self)`
- `calculator.adjust(score, patterns, supports, resistances, current_price, round_support, round_resistance)`
- `calculator.reasons(self)`
- `calculator.total_change(self)`
- `cancel_orders.main(self)`
- `candle_builder.__init__(data)`
- `candle_builder.__new__(self)`
- `candle_builder._calculate_price_change(prices, days)`
- `candle_builder._cleanup_old_cache(self)`
- `candle_builder._generate_mock_candles(ticker, days)`
- `candle_builder._get_cache_ratio(self)`
- `candle_builder._price_to_rub(price)`
- `candle_builder._wait_for_rate_limit(operation_type)`
- `candle_builder.calculate_all_indicators(prices, volumes, candles)`
- `candle_builder.calculate_atr(candles, period)`
- `candle_builder.calculate_bollinger(prices, period, std_dev)`
- `candle_builder.calculate_macd(prices, fast, slow, signal)`
- `candle_builder.calculate_moving_averages(prices, periods)`
- `candle_builder.calculate_obv(prices, volumes)`
- `candle_builder.calculate_rsi(prices, period)`
- `candle_builder.calculate_stochastic(candles, period)`
- `candle_builder.calculate_vwap(candles)`
- `candle_builder.clear_cache(self)`
- `candle_builder.diff(arr)`
- `candle_builder.ewm(span, adjust)`
- `candle_builder.get_stats(self)`
- `candle_builder.mean(self)`
- `candle_builder.reset_stats(self)`
- `candle_builder.std(arr)`
- `candle_builder.to_dict(self)`
- `candle_builder.update(price, volume, timestamp)`
- `candle_builder.where(condition, x, y)`
- `candle_extractor.extract(candles, prices)`
- `candle_extractor.extract_closes(candles)`
- `candle_extractor.extract_prices(candles)`
- `candle_getter_protocol.get_all_candles(self)`
- `candle_parsers.__init__(self)`
- `candle_parsers.get_parser(candle)`
- `candle_parsers.parse(candle)`
- `candle_parsers.parse_candle(candle, prices, index)`
- `candle_parsers.parse_candle_simple(candle)`
- `candle_parsers.supports(candle)`
- `candle_sync_wrapper._run_loop(loop)`
- `candle_sync_wrapper.calc_rsi(prices, period)`
- `candle_sync_wrapper.get_candles_sync(ticker, interval_minutes, days)`
- `candle_sync_wrapper.get_current_price_sync(ticker)`
- `candle_sync_wrapper.get_indicators_sync(ticker, interval_minutes)`
- `candle_sync_wrapper.init_candle_builder(test_mode)`
- `candle_sync_wrapper.shutdown_candle_builder(self)`
- `candles_client.__init__(token)`
- `candles_client._get_client(self)`
- `candles_client.get_candles(figi, interval_minutes, days, limit)`
- `candles_client.get_candles_client(self)`
- `candles_client.get_current_price(figi)`
- `candles_client.get_figi_by_ticker(ticker)`
- `capital_manager.__init__(initial_capital)`
- `capital_manager.calculate_position_size(score, volatility, is_short)`
- `capital_manager.can_open_position(required_capital, current_positions)`
- `capital_manager.get_max_positions(self)`
- `capital_manager.get_stats(self)`
- `capital_manager.record_trade(profit_pct, profit_amount)`
- `capital_manager.should_reduce_positions(self)`
- `capital_manager.update_capital(new_capital)`
- `capital_manager.update_margin_rate(margin_rate)`
- `channels._contains_option(options, expected_option_name)`
- `channels._with_option(options, key, value)`
- `channels._with_options(options, _required_options)`
- `channels.create_channel(self)`
- `check_book_compliance.check_book_compliance(self)`
- `check_book_compliance.check_config(self)`
- `check_book_compliance.check_position_manager(self)`
- `check_book_compliance.check_position_opener(self)`
- `check_book_compliance.check_section(title, checks)`
- `check_book_compliance.check_stock_scanner(self)`
- `check_book_compliance.check_technical_analyzer(self)`
- `check_book_compliance.is_market_open(ticker)`
- `check_book_compliance.print_header(text, char)`
- `check_book_compliance.test_delta_calculation(self)`
- `check_book_compliance.test_multi_timeframe(self)`
- `check_book_compliance.test_protection_status(self)`
- `circuit_breaker.__enter__(self)`
- `circuit_breaker.__exit__(exc_type, exc_val, exc_tb)`
- `circuit_breaker.__init__(name, failure_threshold, recovery_timeout, half_open_max_calls)`
- `circuit_breaker.__new__(self)`
- `circuit_breaker.can_execute(self)`
- `circuit_breaker.failure_count(self)`
- `circuit_breaker.get(name)`
- `circuit_breaker.get_all_status(self)`
- `circuit_breaker.get_status(self)`
- `circuit_breaker.record_failure(self)`
- `circuit_breaker.record_success(self)`
- `circuit_breaker.reset(name)`
- `circuit_breaker.reset_all(self)`
- `circuit_breaker.state(self)`
- `client.__init__(token)`
- `client.main(self)`
- `clients.__enter__(self)`
- `clients.__exit__(exc_type, exc_val, exc_tb)`
- `clients.__init__(token)`
- `config.__post_init__(self)`
- `config.can_use_margin(total_capital)`
- `config.check_reserve_after_trade(available_funds, trade_cost)`
- `config.emergency_disable_short(margin_rate, consecutive_losses)`
- `config.get_adaptive_cycle(capital)`
- `config.get_adaptive_long_threshold(capital)`
- `config.get_adaptive_max_positions(capital)`
- `config.get_adaptive_min_trade_amount(capital)`
- `config.get_adaptive_params_by_volatility(capital, volatility)`
- `config.get_adaptive_position_size(capital)`
- `config.get_adaptive_short_threshold(capital)`
- `config.get_adaptive_stop_loss(capital)`
- `config.get_adaptive_take_profit(capital)`
- `config.get_adaptive_timeout(capital)`
- `config.get_adaptive_trailing(capital)`
- `config.get_adaptive_volume_spike(capital)`
- `config.get_adaptive_vwap_threshold(capital)`
- `config.get_cache_settings(capital)`
- `config.get_cache_ttl_for_mode(capital, cache_type)`
- `config.get_capital_mode(capital)`
- `config.get_dynamic_timeframes(session_minutes, step)`
- `config.get_max_drawdown_for_mode(capital)`
- `config.get_max_positions_for_timeframe(timeframe)`
- `config.get_protection_config_summary(self)`
- `config.get_sltp_from_risk(capital, volatility)`
- `config.get_timeframe_drawdown_limit(timeframe)`
- `config.get_timeout_for_mode(capital)`
- `config.get_trading_style_name(capital)`
- `config.get_volatility_adjustment(volatility)`
- `config.is_timeframe_blocked(timeframe, drawdown)`
- `config.is_trading_allowed_by_capital(capital)`
- `config.print_protection_config(self)`
- `config.should_recover_timeframe(timeframe, drawdown)`
- `config.update_market_conditions(volatility, trend)`
- `config.update_short_settings(total_capital)`
- `conftest._market_data_stream(self)`
- `conftest._post_order(self)`
- `conftest.account_manager(mocked_services, settings)`
- `conftest.create_noise(s0, mu, sigma)`
- `conftest.current_market_data(self)`
- `conftest.fake_base_init(channel, metadata)`
- `conftest.generate_range(limit)`
- `conftest.initial_candles(settings, stock_prices_generator, stock_volume_generator)`
- `conftest.marginal_trade_active(self)`
- `conftest.mock_market_data_service(real_services, mocker, initial_candles)`
- `conftest.mock_market_data_stream_service(real_services, mocker, figi, stock_prices_generator, stock_volume_generator, settings, current_market_data, freezer)`
- `conftest.mock_operations_service(real_services, mocker, portfolio_response)`
- `conftest.mock_orders_service(real_services, mocker, portfolio_positions, balance, current_market_data, settings, marginal_trade_active)`
- `conftest.mock_users_service(real_services, mocker, marginal_trade_active)`
- `conftest.mocked_services(real_services, mock_market_data_service, mock_market_data_stream_service, mock_operations_service, mock_users_service, mock_orders_service)`
- `conftest.moving_average_strategy_trader(strategy, settings, mocked_services, state, signal_executor, account_manager, supervisor)`
- `conftest.patch_base_service_init(mocker)`
- `conftest.plotter(settings)`
- `conftest.pytest_addoption(parser)`
- `conftest.pytest_collection_modifyitems(config, items)`
- `conftest.real_services(token)`
- `conftest.signal_executor(mocked_services, state, settings)`
- `conftest.state(self)`
- `conftest.stock_prices_generator(self)`
- `conftest.stock_volume_generator(self)`
- `conftest.strategy(settings, account_manager, state)`
- `conftest.supervisor(self)`
- `currency_transfer.main(self)`
- `daily_loss_limit.__init__(bot)`
- `daily_loss_limit._get_tbank(self)`
- `daily_loss_limit._get_telegram(self)`
- `daily_loss_limit.check(self)`
- `daily_loss_limit.is_trading_allowed(self)`
- `daily_loss_limit.should_close_positions(self)`
- `data_fetcher.__init__(gateway, rate_limiter)`
- `data_fetcher.can_place_stop_orders(figi)`
- `data_fetcher.check_margin_trading_allowed(self)`
- `data_fetcher.clear_cache(self)`
- `data_fetcher.get_all_shares(limit)`
- `data_fetcher.get_available_funds(self)`
- `data_fetcher.get_candles(figi, days, interval_minutes)`
- `data_fetcher.get_candles_fast(figi, interval_seconds, days)`
- `data_fetcher.get_current_price(figi)`
- `data_fetcher.get_figi_by_ticker(ticker)`
- `data_fetcher.get_margin_info(self)`
- `data_fetcher.get_max_lots(figi, direction, price)`
- `data_fetcher.get_operations_by_cursor(from_date, to_date, cursor, limit)`
- `data_fetcher.get_positions(self)`
- `data_fetcher.get_ticker_by_figi(figi)`
- `data_fetcher.get_trading_status(figi)`
- `data_fetcher.is_instrument_tradable(figi)`
- `download_all_candles.main(self)`
- `download_protos._clear_in_end(self)`
- `download_protos._clear_in_start(self)`
- `download_protos._download_protos(self)`
- `download_protos._extract_protos(self)`
- `download_protos._modify_protos(self)`
- `download_protos._move_protos(self)`
- `download_protos.main(self)`
- `easy_stream_client.main(self)`
- `entry_precision.__init__(self)`
- `entry_precision._analyze_factors(closes, volumes, price, side)`
- `entry_precision._calculate_atr(closes, period)`
- `entry_precision._calculate_rsi(closes, period)`
- `entry_precision._calculate_sltp(closes, current_price, entry_price, side)`
- `entry_precision._calculate_vwap(closes, volumes)`
- `entry_precision._find_optimal_price(figi, current_price, side)`
- `entry_precision.analyze(figi, side, current_price)`
- `entry_precision.set_min_score(value)`
- `entry_precision.summary(self)`
- `enum_generator.__init__(importer)`
- `enum_generator.process_enum(element)`
- `exceptions.__init__(code, details, metadata)`
- `figi_resolver.__init__(self)`
- `figi_resolver._get_all_shares(self)`
- `figi_resolver._get_tbank(self)`
- `figi_resolver.get_figi_by_ticker(ticker)`
- `figi_resolver.get_ticker_by_figi(figi)`
- `file_generator.__init__(proto_file, out_dir, pyfile, parser, type_mapper, global_importer, protobuf_importer)`
- `file_generator._read_proto(self)`
- `file_generator.generate_source(self)`
- `fundamental_analyzer.__init__(enable_cache, cache_ttl_hours)`
- `fundamental_analyzer._generate_reasons(metrics, action)`
- `fundamental_analyzer._get_hit_rate(self)`
- `fundamental_analyzer.chart(msg)`
- `fundamental_analyzer.clear_cache(self)`
- `fundamental_analyzer.data(msg)`
- `fundamental_analyzer.debug(msg)`
- `fundamental_analyzer.error(msg)`
- `fundamental_analyzer.get_stats(self)`
- `fundamental_analyzer.info(msg)`
- `fundamental_analyzer.liquidity_score(self)`
- `fundamental_analyzer.money(msg)`
- `fundamental_analyzer.overall_score(self)`
- `fundamental_analyzer.quality_score(self)`
- `fundamental_analyzer.recommendation(self)`
- `fundamental_analyzer.safety_score(self)`
- `fundamental_analyzer.separator(char, length)`
- `fundamental_analyzer.success(msg)`
- `fundamental_analyzer.to_dict(self)`
- `fundamental_analyzer.value_score(self)`
- `fundamental_analyzer.warning(msg)`
- `fundamental_db.__init__(db_path)`
- `fundamental_db._init_tables(self)`
- `fundamental_db.cleanup_old_records(days)`
- `fundamental_db.get_all_current_multipliers(self)`
- `fundamental_db.get_current_multipliers(ticker)`
- `fundamental_db.get_history(ticker, days)`
- `fundamental_db.get_sector_multipliers(sector)`
- `fundamental_db.get_stale_tickers(self)`
- `fundamental_db.get_summary(self)`
- `fundamental_db.get_trend(ticker, metric, days)`
- `fundamental_db.save_metrics(ticker, metrics, source)`
- `fundamental_db.update_sector_multipliers(sector, multipliers)`
- `fundamental_updater.__init__(db, analyzer)`
- `fundamental_updater._get_dynamic_watchlist(self)`
- `fundamental_updater.get_status(self)`
- `fundamental_updater.get_update_report(self)`
- `fundamental_updater.is_running(self)`
- `fundamental_updater.print_report(self)`
- `generators_of_async_methods._get_function_body(method)`
- `generators_of_async_methods._get_protobuf_to_dataclass_call(response_class_name)`
- `generators_of_async_methods._get_stub_initialization(request_variable_name, method_name, is_stream)`
- `generators_of_async_methods.process_service_method(method)`
- `generators_of_sync_methods.__get_function_body(method)`
- `generators_of_sync_methods._get_function_body(method)`
- `generators_of_sync_methods.process_service_method(method)`
- `get_active_orders.main(self)`
- `get_asset_fundamentals.main(self)`
- `get_asset_reports.main(self)`
- `get_assets.main(self)`
- `get_bank_accounts.main(self)`
- `get_bond_events.main(self)`
- `get_bonds.main(self)`
- `get_brands.main(self)`
- `get_candles_with_limit.main(self)`
- `get_consensus_forecasts.main(self)`
- `get_dfa_by.main(self)`
- `get_dfas.main(self)`
- `get_forecast_by.main(self)`
- `get_insider_deals.main(self)`
- `get_last_prices.main(self)`
- `get_last_trades.main(self)`
- `get_market_values.main(self)`
- `get_news.main(self)`
- `get_operations_by_cursor.get_request(cursor)`
- `get_orders.main(self)`
- `get_risk_rates.main(self)`
- `get_sandbox_max_lots.main(self)`
- `get_signals.main(self)`
- `get_strategies.main(self)`
- `get_tech_analysis.main(self)`
- `get_user_info.main(self)`
- `grpc_interceptor.__init__(retry_manager)`
- `grpc_interceptor._intercept_with_retry(continuation, client_call_details, request)`
- `grpc_interceptor.call(self)`
- `grpc_interceptor.intercept_unary_unary(continuation, client_call_details, request)`
- `grpc_services.__abs__(self)`
- `grpc_services.__add__(other)`
- `grpc_services.__eq__(other)`
- `grpc_services.__ge__(other)`
- `grpc_services.__gt__(other)`
- `grpc_services.__hash__(self)`
- `grpc_services.__init__(units, nano)`
- `grpc_services.__le__(other)`
- `grpc_services.__lt__(other)`
- `grpc_services.__sub__(other)`
- `grpc_services.cancel_all_orders(account_id)`
- `grpc_services.create_market_data_stream(self)`
- `grpc_services.get_all_candles(self)`
- `grpc_services.init_instruments_cache(instruments_service, method_names, warmup_cache_methods)`
- `grpc_services.make_candle_fields_tuple(candle)`
- `grpc_services.warmup_instruments_cache(self)`
- `health_monitor.__init__(components, check_interval)`
- `health_monitor.get_status(self)`
- `health_monitor.is_healthy(self)`
- `helpers.decorator(func)`
- `helpers.retry_on_fail(max_retries, delay)`
- `helpers.safe_divide(a, b, default)`
- `helpers.safe_float(value, default)`
- `helpers.wrapper(self)`
- `imports_resolver.__init__(parser, suffix, pyfiles)`
- `imports_resolver._init_imports(self)`
- `imports_resolver._read_proto(proto_file)`
- `imports_resolver.define_dependency(name, package)`
- `imports_resolver.get_attribute(element_name, protobuf_package_name, importer)`
- `imports_resolver.import_dependency(name, package)`
- `imports_resolver.remove_circular_dependencies(self)`
- `indicatives.main(self)`
- `instrument_cache.main(self)`
- `instrument_cache_warmup.main(self)`
- `instrument_favorites.main(self)`
- `instrument_filter.__init__(self)`
- `instrument_filter._get_candles_direct(ticker, days)`
- `instrument_filter._get_candles_for_candidate(cand)`
- `instrument_filter._get_figi_by_ticker(ticker)`
- `instrument_filter._get_from_cache(cache, cache_time, key)`
- `instrument_filter._get_tbank(self)`
- `instrument_filter._set_cache(cache, cache_time, key, value)`
- `instrument_filter.check_liquidity(ticker, candles)`
- `instrument_filter.check_liquidity_with_thresholds(ticker, candles, min_volume, min_ratio)`
- `instrument_filter.check_spread(figi)`
- `instrument_filter.check_trading_quality(ticker)`
- `instrument_filter.clear_cache(self)`
- `instrument_filter.filter_candidates(candidates, is_otc_mode)`
- `instrument_filter.get_blocked_reason(ticker)`
- `instrument_filter.get_stats(self)`
- `instrument_filter.is_instrument_tradable(figi, ticker)`
- `instrument_filter.is_otc_instrument(figi)`
- `instrument_filter.update_for_otc_mode(is_otc)`
- `instrument_find_by_ticker.main(self)`
- `instrument_market_data_storage.__init__(figi, interval, settings)`
- `instrument_market_data_storage._candle_from_row(row)`
- `instrument_market_data_storage._datetime_to_safe_filename(dt)`
- `instrument_market_data_storage._get_base_file_path(figi, interval)`
- `instrument_market_data_storage._get_cache_dir_for_instrument(figi)`
- `instrument_market_data_storage._get_cache_file_for_instrument(instrument_dir, interval)`
- `instrument_market_data_storage._get_cached_items_sorted_by_start(cached_range_in_file)`
- `instrument_market_data_storage._get_candles_from_cache(file, request_range)`
- `instrument_market_data_storage._get_distinct_product(cached_range_in_file)`
- `instrument_market_data_storage._get_file_path(date_range)`
- `instrument_market_data_storage._get_intersection(request_range, cached_range)`
- `instrument_market_data_storage._get_metafile(file)`
- `instrument_market_data_storage._get_range_from_file(reader, request_range)`
- `instrument_market_data_storage._merge_intersecting_files(file1, range1, file2, range2)`
- `instrument_market_data_storage._order_candles(tmp_dict_reader, historic_candles)`
- `instrument_market_data_storage._order_rows(dict_reader1, dict_reader2)`
- `instrument_market_data_storage._try_merge_files(cached_range_in_file)`
- `instrument_market_data_storage._write_candles_file(data)`
- `instrument_market_data_storage.get(request_range)`
- `instrument_market_data_storage.merge(self)`
- `instrument_market_data_storage.update(data_list)`
- `instruments.__post_init__(self)`
- `instruments.bond_by(request)`
- `instruments.bonds(request)`
- `instruments.create_favorite_group(request)`
- `instruments.currencies(request)`
- `instruments.currency_by(request)`
- `instruments.delete_favorite_group(request)`
- `instruments.dfa_by(request)`
- `instruments.dfas(request)`
- `instruments.edit_favorites(request)`
- `instruments.etf_by(request)`
- `instruments.etfs(request)`
- `instruments.find_instrument(request)`
- `instruments.future_by(request)`
- `instruments.futures(request)`
- `instruments.get_accrued_interests(request)`
- `instruments.get_asset_by(request)`
- `instruments.get_asset_fundamentals(request)`
- `instruments.get_asset_reports(request)`
- `instruments.get_assets(request)`
- `instruments.get_bond_coupons(request)`
- `instruments.get_bond_events(request)`
- `instruments.get_brand_by(request)`
- `instruments.get_brands(request)`
- `instruments.get_consensus_forecasts(request)`
- `instruments.get_countries(request)`
- `instruments.get_dividends(request)`
- `instruments.get_favorite_groups(request)`
- `instruments.get_favorites(request)`
- `instruments.get_forecast_by(request)`
- `instruments.get_futures_margin(request)`
- `instruments.get_insider_deals(request)`
- `instruments.get_instrument_by(request)`
- `instruments.get_risk_rates(request)`
- `instruments.indicatives(request)`
- `instruments.main(self)`
- `instruments.news(request)`
- `instruments.option_by(request)`
- `instruments.options(request)`
- `instruments.options_by(request)`
- `instruments.share_by(request)`
- `instruments.shares(request)`
- `instruments.structured_note_by(request)`
- `instruments.structured_notes(request)`
- `instruments.trading_schedules(request)`
- `instruments_pb2_grpc.BondBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Bonds(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.CreateFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Currencies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.CurrencyBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.DeleteFavoriteGroup(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.DfaBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Dfas(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.EditFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.EtfBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Etfs(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.FindInstrument(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.FutureBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Futures(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetAccruedInterests(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetAssetBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetAssetFundamentals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetAssetReports(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetAssets(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetBondCoupons(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetBondEvents(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetBrandBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetBrands(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetConsensusForecasts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetCountries(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetDividends(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetFavoriteGroups(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetFavorites(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetForecastBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetFuturesMargin(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetInsiderDeals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetInstrumentBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.GetRiskRates(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Indicatives(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.News(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.OptionBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Options(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.OptionsBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.ShareBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.Shares(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.StructuredNoteBy(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.StructuredNotes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.TradingSchedules(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `instruments_pb2_grpc.__init__(channel)`
- `instruments_pb2_grpc.add_InstrumentsServiceServicer_to_server(servicer, server)`
- `interface.get(request_range)`
- `interface.update(data_list)`
- `logger.__init__(self)`
- `logger.__new__(self)`
- `logger._setup_logger(self)`
- `logger.balance(amount)`
- `logger.critical(message)`
- `logger.debug(message)`
- `logger.error(message, exc_info)`
- `logger.exception(message)`
- `logger.format(record)`
- `logger.get_logger(name)`
- `logger.get_stats(self)`
- `logger.info(message)`
- `logger.main(self)`
- `logger.margin_status(margin_rate, used_margin, available_margin)`
- `logger.sep(title)`
- `logger.separator(title)`
- `logger.success(message)`
- `logger.trade(ticker, direction, quantity, price)`
- `logger.trade_profit(ticker, profit_pct, profit_amount)`
- `logger.warning(message)`
- `logging.get_current_tracking_id(self)`
- `logging.get_metadata_from_aio_error(err)`
- `logging.get_metadata_from_call(call)`
- `logging.get_tracking_id_from_call(call)`
- `logging.log_error(tracking_id, name, text)`
- `logging.log_request(tracking_id, name)`
- `main.main(self)`
- `main.signal_handler(sig, frame)`
- `margin_guard.__init__(bot)`
- `margin_guard._get_tbank(self)`
- `margin_guard._get_telegram(self)`
- `margin_guard.check_safety(self)`
- `margin_guard.get_margin_status(self)`
- `market_analyzer.__init__(self)`
- `market_analyzer._calculate_price_filters(self)`
- `market_analyzer._get_tbank(self)`
- `market_analyzer.analyze_market_conditions(self)`
- `market_analyzer.calculate_adaptive_parameters(total_capital, market)`
- `market_analyzer.emoji(self)`
- `market_analyzer.select_trading_style(total_capital, market)`
- `market_checker.__init__(self)`
- `market_checker._is_otc_by_time(self)`
- `market_checker.get_session_name(self)`
- `market_checker.is_evening_session(self)`
- `market_checker.is_main_session(self)`
- `market_checker.is_morning_session(self)`
- `market_checker.is_otc_mode(figi)`
- `market_data_stream_interface.__init__(self)`
- `market_data_stream_interface._update_list(request, subscribe, subscribe_field, active_field)`
- `market_data_stream_interface._update_state_from_request(request, subscribe)`
- `market_data_stream_interface.candles(self)`
- `market_data_stream_interface.info(self)`
- `market_data_stream_interface.last_price(self)`
- `market_data_stream_interface.order_book(self)`
- `market_data_stream_interface.stop(self)`
- `market_data_stream_interface.subscribe(market_data_request)`
- `market_data_stream_interface.trades(self)`
- `market_data_stream_interface.unsubscribe(market_data_request)`
- `market_data_stream_manager.__init__(market_data_stream_service)`
- `market_data_stream_manager.__iter__(self)`
- `market_data_stream_manager.__next__(self)`
- `market_data_stream_manager._enqueue_resubscribe_requests(self)`
- `market_data_stream_manager._get_request_generator(self)`
- `market_data_stream_manager._open_new_stream(self)`
- `market_data_stream_manager.stop(self)`
- `market_data_stream_manager.subscribe(market_data_request)`
- `market_data_stream_manager.unsubscribe(market_data_request)`
- `market_order_stop_order.main(self)`
- `market_order_stop_order.post_stop_orders(client, account_id, post_order_response)`
- `marketdata.__post_init__(self)`
- `marketdata.get_candles(request)`
- `marketdata.get_close_prices(request)`
- `marketdata.get_last_prices(request)`
- `marketdata.get_last_trades(request)`
- `marketdata.get_market_values(request)`
- `marketdata.get_order_book(request)`
- `marketdata.get_tech_analysis(request)`
- `marketdata.get_trading_status(request)`
- `marketdata.get_trading_statuses(request)`
- `marketdata.market_data_server_side_stream(request)`
- `marketdata.market_data_stream(requests)`
- `marketdata_pb2_grpc.GetCandles(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetClosePrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetLastPrices(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetLastTrades(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetMarketValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetOrderBook(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetTechAnalysis(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetTradingStatus(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.GetTradingStatuses(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.MarketDataServerSideStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.MarketDataStream(request_iterator, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `marketdata_pb2_grpc.__init__(channel)`
- `marketdata_pb2_grpc.add_MarketDataServiceServicer_to_server(servicer, server)`
- `marketdata_pb2_grpc.add_MarketDataStreamServiceServicer_to_server(servicer, server)`
- `max_lots.main(self)`
- `memory_monitor.__init__(warning_threshold_mb)`
- `memory_monitor.get_usage_mb(self)`
- `memory_monitor.log_usage(self)`
- `memory_utils.get_memory_usage_mb(self)`
- `memory_utils.trim_caches(bot)`
- `message_class_field_generator.__init__(importer, type_mapper)`
- `message_class_field_generator._construct_field(field, annotation, is_optional)`
- `message_class_field_generator._get_post_import_deprecation_warning(deprecated_fields)`
- `message_class_field_generator._process_element(element, class_body, inner_classes, class_name, deprecated_fields, outer_class_name)`
- `message_class_field_generator._process_repeated_field(field)`
- `message_class_field_generator._process_single_field(field, is_optional)`
- `message_class_field_generator._safe_field_name(unsafe_field_name)`
- `message_class_field_generator.process(one_of)`
- `message_class_field_generator.process_field(field)`
- `message_class_field_generator.process_proto_message(current_element)`
- `metadata.get_metadata(token, app_name)`
- `metrics_collector.__init__(port, enabled)`
- `metrics_collector.increment_errors(count)`
- `metrics_collector.start_server(self)`
- `metrics_collector.update_bot_config(key, value)`
- `metrics_collector.update_bot_status(running)`
- `metrics_collector.update_cycle_count(cycle)`
- `metrics_collector.update_daily_pnl(pnl)`
- `metrics_collector.update_margin_rate(margin_rate)`
- `metrics_collector.update_portfolio(total, available, positions)`
- `metrics_collector.update_system_metrics(self)`
- `metrics_collector.update_uptime(start_time)`
- `mock_services.MockedClient(token)`
- `mock_services.MockedSandboxClient(token)`
- `mock_services.__del__(self)`
- `mock_services.__init__(channel, token, balance)`
- `mock_services._after_start_candles(self)`
- `mock_services._close_account(self)`
- `mock_services._get_candles(self)`
- `mock_services._get_margin_attributes(self)`
- `mock_services._get_portfolio(self)`
- `mock_services._get_sandbox_portfolio(self)`
- `mock_services._initial_candles(self)`
- `mock_services._market_data_stream(self)`
- `mock_services._mocked_market_data_get_candles(self)`
- `mock_services._mocked_market_data_stream(self)`
- `mock_services._mocked_operations_get_portfolio(self)`
- `mock_services._mocked_orders_post_order(self)`
- `mock_services._mocked_users_get_margin_attributes(self)`
- `mock_services._open_account(self)`
- `mock_services._pay_in(amount)`
- `mock_services._portfolio_response(self)`
- `mock_services._post_order(self)`
- `mock_services._real_market_data(self)`
- `models.__post_init__(self)`
- `models.calculate_pnl(entry, exit_price, quantity, side)`
- `models.calculate_pnl_with_commission(entry, exit_price, quantity, side, commission_pct)`
- `models.calculate_sltp(entry_price, side, take_profit_pct, stop_loss_pct)`
- `models.can_open(self)`
- `models.confidence(self)`
- `models.current_profit_amount(current_price)`
- `models.current_profit_pct(current_price)`
- `models.emoji(self)`
- `models.ensure_tz(dt)`
- `models.get_trailing_stop_price(current_price)`
- `models.hold_hours(self)`
- `models.hold_minutes(self)`
- `models.holding_minutes(self)`
- `models.is_active(self)`
- `models.is_bear_trend(self)`
- `models.is_bull_trend(self)`
- `models.is_cancelled(self)`
- `models.is_critical(self)`
- `models.is_filled(self)`
- `models.is_high_volatility(self)`
- `models.is_low_volatility(self)`
- `models.is_margin_safe(self)`
- `models.is_profitable(self)`
- `models.margin_level(self)`
- `models.name_ru(self)`
- `models.now_msk(self)`
- `models.opposite(self)`
- `models.position_value(self)`
- `models.quantity(self)`
- `models.should_timeout(max_minutes)`
- `models.should_trailing_stop(current_price)`
- `models.should_use_limit(self)`
- `models.side(self)`
- `models.signal_strength(self)`
- `models.signal_type(self)`
- `models.ticker_display(self)`
- `models.to_dict(self)`
- `models.update_high_low(current_price)`
- `models.utilization_pct(self)`
- `models.validate_price(price, min_price, max_price)`
- `models.validate_quantity(quantity, lot, min_quantity)`
- `models.volume_confirmation(self)`
- `moex_client.__init__(timeout, min_interval)`
- `moex_client._get_cache_key(ticker, interval_minutes, days)`
- `moex_client._get_from_cache(key)`
- `moex_client._record_error(ticker)`
- `moex_client._record_success(ticker)`
- `moex_client._set_cache(key, data)`
- `moex_client._should_skip_ticker(ticker)`
- `moex_client.clear_cache(self)`
- `moex_client.get_candles_sync(ticker, interval_minutes, days)`
- `moex_client.get_current_price_sync(ticker, market)`
- `moex_client.get_stats(self)`
- `moex_client.reset_error_stats(ticker)`
- `moex_sync_fetcher.__init__(self)`
- `moex_sync_fetcher._rate_limit(self)`
- `moex_sync_fetcher.close(self)`
- `moex_sync_fetcher.get_candles(ticker, interval_minutes, days)`
- `moving_average.main(self)`
- `noxfile.tests(session)`
- `open_sandbox_account.main(self)`
- `operations.__post_init__(self)`
- `operations.get_broker_report(request)`
- `operations.get_dividends_foreign_issuer(request)`
- `operations.get_operations(request)`
- `operations.get_operations_by_cursor(request)`
- `operations.get_portfolio(request)`
- `operations.get_positions(request)`
- `operations.get_withdraw_limits(request)`
- `operations.operations_stream(request)`
- `operations.portfolio_stream(request)`
- `operations.positions_stream(request)`
- `operations_pb2_grpc.GetBrokerReport(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.GetDividendsForeignIssuer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.GetOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.GetOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.GetPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.GetPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.GetWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.OperationsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.PortfolioStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.PositionsStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `operations_pb2_grpc.__init__(channel)`
- `operations_pb2_grpc.add_OperationsServiceServicer_to_server(servicer, server)`
- `operations_pb2_grpc.add_OperationsStreamServiceServicer_to_server(servicer, server)`
- `operations_stream.main(self)`
- `options.main(self)`
- `order_emulator.__init__(self)`
- `order_emulator._register_position(figi, ticker, quantity, price, direction)`
- `order_emulator._send_notification(figi, ticker, quantity, price, direction)`
- `order_emulator.clear_emulated_orders(self)`
- `order_emulator.emulate(figi, quantity, direction, price, ticker)`
- `order_emulator.get_emulated_orders(self)`
- `order_executor.__init__(gateway, rate_limiter, price_rounder, validation_service, order_emulator, data_fetcher)`
- `order_executor._adjust_stop_price(figi, stop_price, side)`
- `order_executor._adjust_take_profit_price(figi, tp_price, side)`
- `order_executor._get_ticker(figi)`
- `order_executor._handle_order_error(e, figi, ticker, direction, quantity, price)`
- `order_executor._is_market_order_available(figi)`
- `order_executor._is_otc_mode(figi)`
- `order_executor._is_shutting_down(self)`
- `order_executor._needs_margin(figi, direction)`
- `order_executor._place_market_order(figi, quantity, direction, is_short)`
- `order_executor._place_order_direct(figi, quantity, direction, price, use_market)`
- `order_executor._should_use_market(figi)`
- `order_executor.buy(figi, quantity, use_market)`
- `order_executor.get_recommended_order_type(figi, score)`
- `order_executor.is_confirmation_required(figi)`
- `order_executor.place_limit_order(figi, quantity, direction, target_price)`
- `order_executor.place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
- `order_executor.place_stop_loss_order(figi, quantity, stop_price, side)`
- `order_executor.place_take_profit_order(figi, quantity, take_profit_price, side)`
- `order_executor.sell(figi, quantity, use_market)`
- `order_executor.sell_short(figi, quantity)`
- `order_placement.__init__(bot)`
- `order_placement._get_tbank(self)`
- `order_placement.cancel_all_orders(self)`
- `order_placement.place_limit_order(figi, quantity, side, price)`
- `order_placement.place_market_order(figi, quantity, side)`
- `order_price.main(self)`
- `order_state_stream.main(self)`
- `orders.__post_init__(self)`
- `orders.cancel_order(request)`
- `orders.get_max_lots(request)`
- `orders.get_order_price(request)`
- `orders.get_order_state(request)`
- `orders.get_orders(request)`
- `orders.order_state_stream(request)`
- `orders.post_order(request)`
- `orders.post_order_async(request)`
- `orders.replace_order(request)`
- `orders.trades_stream(request)`
- `orders_pb2_grpc.CancelOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.GetMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.GetOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.GetOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.GetOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.OrderStateStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.PostOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.PostOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.ReplaceOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.TradesStream(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `orders_pb2_grpc.__init__(channel)`
- `orders_pb2_grpc.add_OrdersServiceServicer_to_server(servicer, server)`
- `orders_pb2_grpc.add_OrdersStreamServiceServicer_to_server(servicer, server)`
- `overnight_manager.__init__(bot)`
- `overnight_manager._create_decision(should_hold, reason, fee, expected_move, confidence, action, ticker, profit_pct)`
- `overnight_manager._get_market_trend(self)`
- `overnight_manager._get_position_attr(position, attr, default)`
- `overnight_manager._get_position_figi(position)`
- `overnight_manager._get_position_price(position)`
- `overnight_manager._get_position_quantity(position)`
- `overnight_manager._get_position_side(position)`
- `overnight_manager._get_position_ticker(position)`
- `overnight_manager._load_history(self)`
- `overnight_manager._predict_from_short_data(ticker, figi)`
- `overnight_manager._save_decision_history(decision, ticker, profit_pct)`
- `overnight_manager._save_history(self)`
- `overnight_manager.calculate_overnight_fee(position, days)`
- `overnight_manager.calculate_weekend_fee(position)`
- `overnight_manager.get_overnight_manager(bot)`
- `overnight_manager.get_statistics(self)`
- `overnight_manager.manage_overnight_positions(self)`
- `overnight_manager.predict_next_day_move(ticker, figi)`
- `overnight_manager.should_hold_overnight(position, current_price, is_weekend)`
- `overrides.__init__(maxsize, ttl, timer, getsizeof)`
- `package_generator.__init__(self)`
- `package_generator._create_base_service(importer, out_dir)`
- `package_generator._extende_types(self)`
- `package_generator.generate_sources(proto_dir, out_dir, base_lib_dir)`
- `parameter_optimizer.__init__(ticker, capital, days)`
- `parameter_optimizer._calculate_score(result, params)`
- `parameter_optimizer._get_adaptive_param_grid(self)`
- `parameter_optimizer._get_best_parameters(self)`
- `parameter_optimizer._get_risk_level(self)`
- `parameter_optimizer._load_cached_data(self)`
- `parameter_optimizer._save_results(self)`
- `parameter_optimizer.optimize(verbose)`
- `parameter_optimizer.optimize_with_validation(ticker, capital, days)`
- `parameter_optimizer.run_optimization_for_portfolio(tickers, days)`
- `pay_in.main(self)`
- `performance.__init__(bot)`
- `performance._get_telegram(self)`
- `performance.analyze(self)`
- `pivot_analyzer.__init__(left_bars, right_bars)`
- `pivot_analyzer.calculate_pivot_levels(high, low, close, open_price, method)`
- `pivot_analyzer.find_nearest_levels(current_price, levels)`
- `pivot_analyzer.find_pivot_highs(high, left_bars, right_bars)`
- `pivot_analyzer.find_pivot_lows(low, left_bars, right_bars)`
- `plotter.__init__(settings)`
- `plotter._filter_data_events(strategy_events)`
- `plotter._filter_signal_events(strategy_events)`
- `plotter._get_interval_count_between_dates(start, end, interval_delta)`
- `plotter._get_plot_for_signal_type(signal_type, signal_event_types_to_event_index, data_events, was_executed_flag)`
- `plotter.get_candle_plot_kwargs(strategy_events)`
- `plotter.get_plot_kwargs(strategy_events, ax)`
- `plotter.get_signal_plot_kwargs(strategy_events)`
- `plotter.plot(strategy_events)`
- `porfolio_stream_client.main(self)`
- `portfolio_rebalancer.__init__(capital_manager, bot)`
- `portfolio_rebalancer._check_position_limits(pos)`
- `portfolio_rebalancer._execute_action(action)`
- `portfolio_rebalancer._get_current_positions(self)`
- `portfolio_rebalancer._get_ticker_by_figi(figi)`
- `portfolio_rebalancer._rebalance_loop(self)`
- `portfolio_rebalancer._reduce_all_positions(self)`
- `portfolio_rebalancer.check_and_rebalance(self)`
- `portfolio_rebalancer.get_portfolio_rebalancer(capital_manager, bot)`
- `portfolio_rebalancer.get_stats(self)`
- `portfolio_rebalancer.start(self)`
- `portfolio_rebalancer.stop(self)`
- `position_cache.__init__(default_ttl)`
- `position_cache.clear(self)`
- `position_cache.get(key)`
- `position_cache.set(key, data, ttl)`
- `position_closer.__init__(bot)`
- `position_closer._emergency_close_long(figi, quantity, ticker)`
- `position_closer._emergency_close_short(figi, quantity, ticker, is_critical)`
- `position_closer._get_lot(figi)`
- `position_closer._get_position_manager(self)`
- `position_closer._get_tbank(self)`
- `position_closer._get_telegram(self)`
- `position_closer._remove_position(figi)`
- `position_closer._round_price(price)`
- `position_closer._update_position_quantity(figi, new_quantity)`
- `position_closer.close_all_positions(self)`
- `position_closer.close_all_positions_forced(session, minutes_left)`
- `position_closer.close_by_pnl_threshold(max_loss)`
- `position_closer.close_losing_positions(self)`
- `position_closer.close_position(figi, quantity)`
- `position_closer.close_profitable_positions(self)`
- `position_closer.emergency_close_all(self)`
- `position_closer.emergency_close_shorts(self)`
- `position_closer.sync_existing_positions(self)`
- `position_manager.__init__(self)`
- `position_manager._cancel_stop_orders(position)`
- `position_manager._close_position(position, current_price, reason, profit_pct)`
- `position_manager._get_positions_with_pnl(self)`
- `position_manager._get_tbank(self)`
- `position_manager._get_telegram(self)`
- `position_manager._get_ticker_by_figi(figi)`
- `position_manager._get_timeout_for_position(position, profit_pct)`
- `position_manager._is_otc_instrument(figi)`
- `position_manager._round_price_for_order(price, figi)`
- `position_manager.add_point(value)`
- `position_manager.add_position(figi, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop, ticker)`
- `position_manager.add_temp_skip(figi, minutes)`
- `position_manager.add_temp_skip_adaptive(figi, error_code, minutes)`
- `position_manager.add_to_blacklist(figi, minutes)`
- `position_manager.apply_three_rules(available_funds, total_capital)`
- `position_manager.can_open_new_position(available_funds, total_capital)`
- `position_manager.cancel_iceberg(iceberg_id)`
- `position_manager.cancel_trailing_stop(trailing_id)`
- `position_manager.check(self)`
- `position_manager.check_all_positions(self)`
- `position_manager.check_critical_margin(self)`
- `position_manager.check_timeframe_drawdown(timeframe, pnl)`
- `position_manager.cleanup_expired_skips(self)`
- `position_manager.clear_all_skips(self)`
- `position_manager.close_position(figi, quantity)`
- `position_manager.emergency_close_all_positions(self)`
- `position_manager.emergency_close_worst_positions(max_to_close)`
- `position_manager.get_all_blocked(self)`
- `position_manager.get_all_positions(self)`
- `position_manager.get_iceberg_status(self)`
- `position_manager.get_max_drawdown(self)`
- `position_manager.get_position(figi)`
- `position_manager.get_position_status_summary(self)`
- `position_manager.get_skip_remaining_seconds(figi)`
- `position_manager.get_timeframe_status(self)`
- `position_manager.get_trailing_status(self)`
- `position_manager.init_advanced_managers(bot)`
- `position_manager.is_margin_trading_allowed(self)`
- `position_manager.is_temp_blacklisted(figi)`
- `position_manager.is_temp_skipped(figi)`
- `position_manager.is_trading_allowed(figi)`
- `position_manager.manage_long_position(position, current_price)`
- `position_manager.manage_short_position(position, current_price)`
- `position_manager.print_protection_status(self)`
- `position_manager.remove_position(figi)`
- `position_manager.reset(self)`
- `position_manager.set_stop_loss(figi, side, stop_price, max_attempts)`
- `position_manager.set_take_profit(figi, side, take_profit_price, max_attempts)`
- `position_manager.set_trading_bot(trading_bot)`
- `position_manager.sync_with_broker(self)`
- `position_manager.update_equity(current_equity)`
- `position_manager_refactored.__init__(bot)`
- `position_manager_refactored._close_position(position, current_price, reason)`
- `position_manager_refactored._set_stop_orders(position)`
- `position_manager_refactored.add(position)`
- `position_manager_refactored.add_position(figi, ticker, quantity, price, side, take_profit_pct, stop_loss_pct, trailing_stop_pct, auto_set_stop)`
- `position_manager_refactored.add_temp_skip(figi, minutes)`
- `position_manager_refactored.add_to_blacklist(figi, minutes)`
- `position_manager_refactored.cancel_stop_loss(figi)`
- `position_manager_refactored.cancel_take_profit(figi)`
- `position_manager_refactored.check_all_positions(self)`
- `position_manager_refactored.check_position(position, current_price)`
- `position_manager_refactored.check_timeframe_drawdown(timeframe, pnl)`
- `position_manager_refactored.clear(self)`
- `position_manager_refactored.count(self)`
- `position_manager_refactored.get(figi)`
- `position_manager_refactored.get_all(self)`
- `position_manager_refactored.get_all_positions(self)`
- `position_manager_refactored.get_max_drawdown(self)`
- `position_manager_refactored.get_position(figi)`
- `position_manager_refactored.is_blacklisted(figi)`
- `position_manager_refactored.is_temp_skipped(figi)`
- `position_manager_refactored.remove(figi)`
- `position_manager_refactored.remove_position(figi)`
- `position_manager_refactored.set_stop_loss(figi, side, stop_price, quantity)`
- `position_manager_refactored.set_take_profit(figi, side, tp_price, quantity)`
- `position_manager_refactored.should_close_all(positions)`
- `position_manager_refactored.update_equity(current_equity)`
- `position_opener.__init__(bot)`
- `position_opener._add_temp_skip(figi, error_code, minutes)`
- `position_opener._add_temp_skip_adaptive(figi, error_code, minutes)`
- `position_opener._adjust_to_lot(quantity, lot)`
- `position_opener._calculate_long_quantity(stock, quantity, available, available_margin)`
- `position_opener._calculate_short_quantity(stock, quantity, available, available_margin)`
- `position_opener._calculate_tf_allocation(multi_tf_result, total_capital)`
- `position_opener._check_existing_position(figi, ticker)`
- `position_opener._check_pending(pending_dict, key, stock_name)`
- `position_opener._check_protection_before_open(stock)`
- `position_opener._check_trading_status(figi, ticker)`
- `position_opener._get_tbank(self)`
- `position_opener._get_telegram(self)`
- `position_opener._is_instrument_ready_for_trading(figi, ticker)`
- `position_opener._register_position(stock, quantity, side, timeframe)`
- `position_opener._validate_short(stock, quantity)`
- `position_opener.get_protection_status(self)`
- `position_opener.open_long_market(stock, quantity)`
- `position_opener.open_short_market(stock, quantity)`
- `position_opener.print_protection_status(self)`
- `position_sizer.__init__(bot)`
- `position_sizer._calculate_long(stock, available_funds, score)`
- `position_sizer._calculate_short(stock, available_funds, score)`
- `position_sizer._get_minutes_to_end(self)`
- `position_sizer._get_tbank(self)`
- `position_sizer._get_volatility(ticker)`
- `position_sizer.calculate(stock, available_funds, score)`
- `position_sizer.init_capital_manager(total_capital)`
- `positions_stream.main(self)`
- `post_order.main(self)`
- `post_order_async.main(self)`
- `pre_market_trader.__init__(bot)`
- `pre_market_trader._generate_reason(analysis, final_score, fundamental_data)`
- `pre_market_trader._should_open_position(ticker, figi)`
- `pre_market_trader._update_dynamic_params(total_capital)`
- `pre_market_trader.can_trade_now(self)`
- `pre_market_trader.get_current_session(self)`
- `pre_market_trader.get_filled_orders_summary(self)`
- `pre_market_trader.get_stats(self)`
- `pre_market_trader.is_evening_session(self)`
- `pre_market_trader.is_main_session(self)`
- `pre_market_trader.is_pre_market_time(self)`
- `pre_market_trader.load_pre_market_tickers(self)`
- `price_cache.__init__(default_ttl)`
- `price_cache.clear(self)`
- `price_cache.get(figi)`
- `price_cache.invalidate(figi)`
- `price_cache.set(figi, price, ttl)`
- `price_rounder.__init__(gateway)`
- `price_rounder.clear_cache(self)`
- `price_rounder.get_min_price_increment(figi)`
- `price_rounder.round_price(figi, price)`
- `price_rounder.round_price_safe(figi, price)`
- `prometheus_metrics.__init__(port, enabled)`
- `prometheus_metrics.__new__(self)`
- `prometheus_metrics._get_logger(self)`
- `prometheus_metrics._init_metrics(self)`
- `prometheus_metrics.debug(msg)`
- `prometheus_metrics.error(msg)`
- `prometheus_metrics.get_metrics_summary(self)`
- `prometheus_metrics.increment_errors(count)`
- `prometheus_metrics.info(msg)`
- `prometheus_metrics.noop(self)`
- `prometheus_metrics.record_api_request(latency, success)`
- `prometheus_metrics.record_trade(direction, volume)`
- `prometheus_metrics.start_server(self)`
- `prometheus_metrics.update_bot_status(running)`
- `prometheus_metrics.update_cycle_count(count)`
- `prometheus_metrics.update_daily_pnl(pnl)`
- `prometheus_metrics.update_margin_rate(rate)`
- `prometheus_metrics.update_portfolio(value, cash, positions_count)`
- `prometheus_metrics.update_system_metrics(self)`
- `prometheus_metrics.update_uptime(start_time)`
- `rate_limiter.__init__(self)`
- `rate_limiter.get_stats(self)`
- `rate_limiter.record_error(operation_type)`
- `rate_limiter.reset_errors(operation_type)`
- `rate_limiter.wait(operation_type)`
- `retry_manager._sleep(seconds_to_sleep)`
- `retry_manager.call_with_retries(call)`
- `rules.__init__(weight)`
- `rules.apply(context)`
- `rules.has_doji(self)`
- `rules.is_bearish_pattern(self)`
- `rules.is_bullish_pattern(self)`
- `run.init_telegram(self)`
- `run.init_trading_bot(self)`
- `run.run_bot(self)`
- `sandbox.cancel_sandbox_order(request)`
- `sandbox.cancel_sandbox_stop_order(request)`
- `sandbox.close_sandbox_account(request)`
- `sandbox.get_sandbox_accounts(request)`
- `sandbox.get_sandbox_max_lots(request)`
- `sandbox.get_sandbox_operations(request)`
- `sandbox.get_sandbox_operations_by_cursor(request)`
- `sandbox.get_sandbox_order_price(request)`
- `sandbox.get_sandbox_order_state(request)`
- `sandbox.get_sandbox_orders(request)`
- `sandbox.get_sandbox_portfolio(request)`
- `sandbox.get_sandbox_positions(request)`
- `sandbox.get_sandbox_stop_orders(request)`
- `sandbox.get_sandbox_withdraw_limits(request)`
- `sandbox.open_sandbox_account(request)`
- `sandbox.post_sandbox_order(request)`
- `sandbox.post_sandbox_order_async(request)`
- `sandbox.post_sandbox_stop_order(request)`
- `sandbox.replace_sandbox_order(request)`
- `sandbox.sandbox_pay_in(request)`
- `sandbox_cancel_stop_order.cancel_stop_order(sandbox_service, account_id, stop_order_id)`
- `sandbox_cancel_stop_order.main(self)`
- `sandbox_client.main(self)`
- `sandbox_get_accounts.main(self)`
- `sandbox_get_order_price.get_order_price(sandbox_service, account_id, instrument_id, price)`
- `sandbox_get_order_price.main(self)`
- `sandbox_get_stop_orders.get_stop_orders(sandbox_service, account_id, status)`
- `sandbox_get_stop_orders.main(self)`
- `sandbox_pb2_grpc.CancelSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.CancelSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.CloseSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxMaxLots(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxOperations(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxOperationsByCursor(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxOrderPrice(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxOrderState(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxPortfolio(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxPositions(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.GetSandboxWithdrawLimits(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.OpenSandboxAccount(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.PostSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.PostSandboxOrderAsync(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.PostSandboxStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.ReplaceSandboxOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.SandboxPayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `sandbox_pb2_grpc.__init__(channel)`
- `sandbox_pb2_grpc.add_SandboxServiceServicer_to_server(servicer, server)`
- `sandbox_post_stop_order.main(self)`
- `sandbox_post_stop_order.post_stop_order(sandbox_service, account_id, instrument_id, stop_order_direction, quantity, price)`
- `schemas.__abs__(self)`
- `schemas.__add__(other)`
- `schemas.__eq__(other)`
- `schemas.__ge__(other)`
- `schemas.__gt__(other)`
- `schemas.__hash__(self)`
- `schemas.__init__(units, nano)`
- `schemas.__le__(other)`
- `schemas.__lt__(other)`
- `schemas.__sub__(other)`
- `schemas._get_all_classes(self)`
- `schemas.loads(obj)`
- `serialization.convert_value(obj)`
- `serialization.custom_asdict_factory(data)`
- `service_generators.__init__(importer, pyfile, protobuf_importer)`
- `service_generators._process_service(service, generator_cls)`
- `service_generators.process_aio_service(service)`
- `service_generators.process_sync_service(service)`
- `service_method_generator.__init__(importer, protobuf_importer, pyfile)`
- `service_method_generator.process_service_method(method)`
- `services.__init__(channel, token, sandbox_token, app_name)`
- `services._convert_market_data_server_side_stream_request(request_iterator)`
- `services._convert_market_data_stream_request(request_iterator)`
- `services.bond_by(self)`
- `services.bonds(self)`
- `services.cancel_all_orders(account_id)`
- `services.cancel_order(self)`
- `services.cancel_sandbox_order(self)`
- `services.cancel_sandbox_stop_order(self)`
- `services.cancel_stop_order(self)`
- `services.close_sandbox_account(self)`
- `services.create_favorite_group(request)`
- `services.create_market_data_stream(self)`
- `services.currencies(self)`
- `services.currency_by(self)`
- `services.currency_transfer(request)`
- `services.delete_favorite_group(request)`
- `services.dfa_by(request)`
- `services.dfas(self)`
- `services.edit_favorites(self)`
- `services.etf_by(self)`
- `services.etfs(self)`
- `services.find_instrument(self)`
- `services.future_by(self)`
- `services.futures(self)`
- `services.get_account_values(request)`
- `services.get_accounts(self)`
- `services.get_accrued_interests(self)`
- `services.get_all_candles(self)`
- `services.get_asset_by(self)`
- `services.get_asset_fundamentals(request)`
- `services.get_asset_reports(request)`
- `services.get_assets(request)`
- `services.get_bank_accounts(self)`
- `services.get_bond_coupons(self)`
- `services.get_bond_events(request)`
- `services.get_brands(paging)`
- `services.get_brands_by(id)`
- `services.get_broker_report(self)`
- `services.get_candles(self)`
- `services.get_close_prices(self)`
- `services.get_consensus_forecasts(request)`
- `services.get_countries(self)`
- `services.get_dividends(self)`
- `services.get_dividends_foreign_issuer(self)`
- `services.get_favorite_groups(request)`
- `services.get_favorites(self)`
- `services.get_forecast_by(request)`
- `services.get_futures_margin(self)`
- `services.get_info(self)`
- `services.get_insider_deals(request)`
- `services.get_instrument_by(self)`
- `services.get_last_prices(self)`
- `services.get_last_trades(self)`
- `services.get_margin_attributes(self)`
- `services.get_market_values(self)`
- `services.get_max_lots(request)`
- `services.get_operations(self)`
- `services.get_operations_by_cursor(request)`
- `services.get_order_book(self)`
- `services.get_order_price(request)`
- `services.get_order_state(self)`
- `services.get_orders(self)`
- `services.get_portfolio(self)`
- `services.get_positions(self)`
- `services.get_risk_rates(request)`
- `services.get_sandbox_accounts(self)`
- `services.get_sandbox_max_lots(self)`
- `services.get_sandbox_operations(self)`
- `services.get_sandbox_order_price(request)`
- `services.get_sandbox_order_state(self)`
- `services.get_sandbox_orders(self)`
- `services.get_sandbox_portfolio(self)`
- `services.get_sandbox_positions(self)`
- `services.get_sandbox_stop_orders(self)`
- `services.get_sandbox_withdraw_limits(self)`
- `services.get_signals(self)`
- `services.get_stop_orders(self)`
- `services.get_strategies(self)`
- `services.get_tech_analysis(self)`
- `services.get_trading_status(self)`
- `services.get_trading_statuses(self)`
- `services.get_user_tariff(self)`
- `services.get_withdraw_limits(self)`
- `services.indicatives(request)`
- `services.market_data_server_side_stream(request_iterator)`
- `services.market_data_stream(request_iterator)`
- `services.open_sandbox_account(name)`
- `services.operations_stream(request)`
- `services.option_by(self)`
- `services.options(self)`
- `services.options_by(self)`
- `services.order_state_stream(self)`
- `services.pay_in(request)`
- `services.portfolio_stream(self)`
- `services.positions_stream(self)`
- `services.post_order(self)`
- `services.post_order_async(request)`
- `services.post_sandbox_order(self)`
- `services.post_sandbox_order_async(self)`
- `services.post_sandbox_stop_order(self)`
- `services.post_stop_order(self)`
- `services.replace_order(request)`
- `services.replace_sandbox_order(request)`
- `services.sandbox_pay_in(self)`
- `services.share_by(self)`
- `services.shares(self)`
- `services.structured_note_by(request)`
- `services.structured_notes(request)`
- `services.trades_stream(self)`
- `services.trading_schedules(self)`
- `session_manager.__init__(bot)`
- `session_manager._get_evening_session_tickers(self)`
- `session_manager._is_trading_time_by_schedule(self)`
- `session_manager._on_session_change(old_session, new_session)`
- `session_manager._run(self)`
- `session_manager.get_current_session(self)`
- `session_manager.get_minutes_to_end(self)`
- `session_manager.is_trading_allowed(ticker, figi)`
- `session_manager.start(trading_bot)`
- `session_manager.stop(self)`
- `settings_manager.__init__(config_file)`
- `settings_manager._apply_to_config(self)`
- `settings_manager._load(self)`
- `settings_manager._save(self)`
- `settings_manager.get(key, default)`
- `settings_manager.get_all(self)`
- `settings_manager.get_settings_text(self)`
- `settings_manager.reset_to_defaults(self)`
- `settings_manager.set(key, value)`
- `short_controller.__init__(bot)`
- `short_controller._get_tbank(self)`
- `short_controller._get_telegram(self)`
- `short_controller.auto_disable(total_capital)`
- `short_controller.can_open_short(total_capital)`
- `short_controller.check_short_availability(total_capital)`
- `short_controller.get_status_message(self)`
- `shutdown_handler.__init__(bot)`
- `shutdown_handler._close_all_positions(self)`
- `shutdown_handler._save_state(self)`
- `shutdown_handler._should_close_positions(self)`
- `shutdown_handler.shutdown(self)`
- `signal_analyzer.__init__(bot)`
- `signal_analyzer._calculate_confidence(technical, fundamental)`
- `signal_analyzer._get_capital(self)`
- `signal_analyzer._get_fundamental_analysis(ticker)`
- `signal_analyzer._get_technical_analysis(figi, ticker, name, is_backtest)`
- `signal_analyzer.analyze_stock(figi, ticker, name, is_backtest)`
- `signal_analyzer.clear_cache(self)`
- `signal_analyzer.get_cache_stats(self)`
- `signal_analyzer.get_cached_analysis(ticker)`
- `signal_executor.__init__(services, state, settings)`
- `signal_executor._execute_close_long_market_order(signal)`
- `signal_executor._execute_close_short_market_order(signal)`
- `signal_executor._execute_open_long_market_order(signal)`
- `signal_executor._execute_open_short_market_order(signal)`
- `signal_executor.execute(signal)`
- `signal_executor_base.__init__(services, settings)`
- `signal_executor_base.execute_close_long_market_order(signal)`
- `signal_executor_base.execute_close_short_market_order(signal)`
- `signal_executor_base.execute_open_long_market_order(signal)`
- `signal_executor_base.execute_open_short_market_order(signal)`
- `signals.get_signals(request)`
- `signals.get_strategies(request)`
- `signals_pb2_grpc.GetSignals(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `signals_pb2_grpc.GetStrategies(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `signals_pb2_grpc.__init__(channel)`
- `signals_pb2_grpc.add_SignalServiceServicer_to_server(servicer, server)`
- `stock_scanner.__init__(bot)`
- `stock_scanner._analyze_parallel(stocks, prices, is_short_disabled, min_price, max_price, max_lot_allowed)`
- `stock_scanner._fast_filter(all_shares, max_lot_allowed, min_price, max_price)`
- `stock_scanner._get_analyzer(self)`
- `stock_scanner._get_instrument_filter(self)`
- `stock_scanner._get_prices_parallel(stocks)`
- `stock_scanner._get_tbank(self)`
- `stock_scanner._get_validator(self)`
- `stock_scanner._is_tradable_cached(figi, ticker)`
- `stock_scanner.clear_cache(self)`
- `stock_scanner.get_cache_stats(self)`
- `stock_scanner.get_price(figi)`
- `stock_scanner.print_cache_stats(self)`
- `stock_scanner.scan(available_funds, force_refresh)`
- `stoporders.__post_init__(self)`
- `stoporders.cancel_stop_order(request)`
- `stoporders.get_stop_orders(request)`
- `stoporders.post_stop_order(request)`
- `stoporders_pb2_grpc.CancelStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `stoporders_pb2_grpc.GetStopOrders(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `stoporders_pb2_grpc.PostStopOrder(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `stoporders_pb2_grpc.__init__(channel)`
- `stoporders_pb2_grpc.add_StopOrdersServiceServicer_to_server(servicer, server)`
- `strategy._(event)`
- `strategy.__init__(settings, account_manager, state)`
- `strategy._append_candle_event(candle_event)`
- `strategy._calculate_moving_average(period)`
- `strategy._calculate_std(period)`
- `strategy._ensure_enough_candles(self)`
- `strategy._filter_from_the_end_with_early_stop(predicate)`
- `strategy._get_first_candle_before(date)`
- `strategy._get_newer_than_datetime_predicate(anchor)`
- `strategy._get_prices(events)`
- `strategy._init_MA_LONG_START(self)`
- `strategy._is_long_close_signal(MA_LONG, PRICE, STD, has_short_open_signal)`
- `strategy._is_long_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
- `strategy._is_short_close_signal(MA_LONG, PRICE, STD, has_long_open_signal)`
- `strategy._is_short_open_signal(MA_SHORT, MA_LONG, PRICE, STD, MA_LONG_START)`
- `strategy._select_for_period(period)`
- `strategy.fit(candles)`
- `strategy.observe(candle)`
- `strategy.predict(self)`
- `strategy_engine.__init__(config)`
- `strategy_engine._calculate_atr(candles, period)`
- `strategy_engine._calculate_bollinger(prices, period, std_devs)`
- `strategy_engine._calculate_macd(prices)`
- `strategy_engine._calculate_rsi(prices, period)`
- `strategy_engine.analyze_signal(prices, volumes, name, candles)`
- `strategy_engine.create_strategy_engine(capital, market_volatility)`
- `strategy_engine.ema(data, period)`
- `strategy_engine.std_dev(data)`
- `strategy_interface.fit(candles)`
- `strategy_interface.observe(candle)`
- `strategy_interface.predict(self)`
- `strategy_settings_base.candle_interval_timedelta(self)`
- `strategy_state.__init__(self)`
- `strategy_state.long_open(value)`
- `strategy_state.position(value)`
- `strategy_state.short_open(value)`
- `strategy_supervisor.get_events(self)`
- `strategy_supervisor.get_events_of_type(self)`
- `strategy_supervisor.notify(event)`
- `stream_client.main(self)`
- `stream_client.request_iterator(self)`
- `stream_managers.__init__(parent_manager)`
- `stream_managers._get_request(subscription_action, instruments)`
- `stream_managers.subscribe(instruments)`
- `stream_managers.unsubscribe(instruments)`
- `stream_managers.waiting_close(enabled)`
- `structured_notes.main(self)`
- `structured_notes_by.main(self)`
- `supervisor.__init__(self)`
- `supervisor.get_events(self)`
- `supervisor.get_events_of_type(self)`
- `supervisor.notify(event)`
- `tbank_client.__init__(self)`
- `tbank_client._get_figi_by_ticker(ticker)`
- `tbank_client._get_ticker_by_figi(figi)`
- `tbank_client.account_id(self)`
- `tbank_client.buy(figi, quantity, use_market)`
- `tbank_client.can_place_stop_orders(figi)`
- `tbank_client.cancel_order(order_id)`
- `tbank_client.cancel_stop_order(stop_order_id)`
- `tbank_client.check_margin_trading_allowed(self)`
- `tbank_client.check_qual_status(self)`
- `tbank_client.emulate_order(figi, quantity, direction, price)`
- `tbank_client.get_active_orders(self)`
- `tbank_client.get_all_shares(limit)`
- `tbank_client.get_available_funds(self)`
- `tbank_client.get_candles(figi, days, interval_minutes)`
- `tbank_client.get_candles_fast(figi, interval_seconds, days)`
- `tbank_client.get_current_price(figi)`
- `tbank_client.get_margin_info(self)`
- `tbank_client.get_max_lots(figi, direction, price)`
- `tbank_client.get_operations_by_cursor(from_date, to_date, cursor, limit)`
- `tbank_client.get_order_price(figi, direction, quantity, price)`
- `tbank_client.get_order_price_info(figi, direction, quantity, price)`
- `tbank_client.get_positions(self)`
- `tbank_client.get_recommended_order_type(figi, score)`
- `tbank_client.get_stop_orders(self)`
- `tbank_client.get_timeout_stats(self)`
- `tbank_client.get_trading_status(figi)`
- `tbank_client.get_user_info(self)`
- `tbank_client.get_user_tariff(self)`
- `tbank_client.is_confirmation_required(figi)`
- `tbank_client.is_instrument_tradable(figi)`
- `tbank_client.place_limit_order(figi, quantity, direction, target_price)`
- `tbank_client.place_pending_order(figi, quantity, direction, target_price, expiry_hours)`
- `tbank_client.place_stop_loss_order(figi, quantity, stop_price, side)`
- `tbank_client.place_take_profit_order(figi, quantity, take_profit_price, side)`
- `tbank_client.sell(figi, quantity, use_market)`
- `tbank_client.sell_short(figi, quantity)`
- `tbank_client.validate_order_before_send(figi, quantity, direction, price)`
- `technical_analyzer.__init__(engine, capital)`
- `technical_analyzer._calculate_atr(prices, period)`
- `technical_analyzer._calculate_rsi(prices, period)`
- `technical_analyzer._cluster_levels(levels, tolerance)`
- `technical_analyzer._cluster_levels_advanced(levels, tolerance)`
- `technical_analyzer._fetch_candles_candlebuilder(ticker, interval_minutes, days)`
- `technical_analyzer._fetch_candles_moex(ticker, interval_minutes, days)`
- `technical_analyzer._find_support_resistance(prices)`
- `technical_analyzer._get_figi_by_ticker(ticker, tbank)`
- `technical_analyzer._get_optimal_interval(ticker, days)`
- `technical_analyzer._get_tbank(self)`
- `technical_analyzer.analyze_candle_patterns(candles)`
- `technical_analyzer.analyze_multi_timeframe(ticker, timeframes)`
- `technical_analyzer.analyze_stock_sync(figi, name, ticker, is_backtest)`
- `technical_analyzer.analyze_timeframe(candles, timeframe_minutes)`
- `technical_analyzer.calculate_delta(high, low, open_price, close)`
- `technical_analyzer.calculate_dynamic_sltp(prices, volumes, side)`
- `technical_analyzer.fetch_candles(ticker, interval_minutes, days)`
- `technical_analyzer.find_support_resistance_advanced(candles)`
- `technical_analyzer.get_volatility_adjusted_params(prices, base_params)`
- `technical_analyzer.log_candle_patterns(patterns, ticker)`
- `technical_analyzer.should_enter_long_by_delta(candle)`
- `technical_analyzer.should_enter_short_by_delta(candle)`
- `telegram_bot.__init__(trading_bot)`
- `telegram_bot._background_worker(self)`
- `telegram_bot._clear_user_state(chat_id)`
- `telegram_bot._get_tbank(self)`
- `telegram_bot._get_telegram(self)`
- `telegram_bot._get_user_state(chat_id)`
- `telegram_bot._process_setting_value(chat_id, text)`
- `telegram_bot._send_message(message, parse_mode)`
- `telegram_bot._show_settings_menu(chat_id)`
- `telegram_bot.cancel_order(chat_id)`
- `telegram_bot.clear_validation_cache(self)`
- `telegram_bot.close_all_positions(chat_id)`
- `telegram_bot.execute_order(chat_id)`
- `telegram_bot.get_balance_text(self)`
- `telegram_bot.get_config_text(self)`
- `telegram_bot.get_help_text(self)`
- `telegram_bot.get_margin_text(self)`
- `telegram_bot.get_pnl_text(self)`
- `telegram_bot.get_portfolio_text(self)`
- `telegram_bot.get_positions_text(self)`
- `telegram_bot.get_reply_menu_buttons(self)`
- `telegram_bot.get_status_text(chat_id)`
- `telegram_bot.init_telegram_bot(trading_bot)`
- `telegram_bot.now_msk(self)`
- `telegram_bot.process_command(command, chat_id)`
- `telegram_bot.process_price_input(chat_id, price_str)`
- `telegram_bot.process_quantity_input(chat_id, quantity_str)`
- `telegram_bot.process_settings_input(chat_id, text)`
- `telegram_bot.process_ticker_input(chat_id, ticker)`
- `telegram_bot.send_reply_menu(chat_id)`
- `telegram_bot.start(self)`
- `telegram_bot.start_buy_flow(chat_id)`
- `telegram_bot.start_sell_flow(chat_id)`
- `telegram_bot.stop(self)`
- `telegram_notifier.__init__(self)`
- `telegram_notifier._init_connection(self)`
- `telegram_notifier._send_reply_keyboard_sync(chat_id, text, buttons)`
- `telegram_notifier._send_sync(message, parse_mode)`
- `telegram_notifier._start_worker(self)`
- `telegram_notifier._worker(self)`
- `telegram_notifier.get_telegram_notifier(self)`
- `telegram_notifier.send(message, parse_mode)`
- `telegram_notifier.send_async(message, parse_mode)`
- `telegram_notifier.send_error(message)`
- `telegram_notifier.send_info(message)`
- `telegram_notifier.send_message(message, parse_mode)`
- `telegram_notifier.send_reply_keyboard(chat_id, text, buttons)`
- `telegram_notifier.send_shutdown(self)`
- `telegram_notifier.send_startup(total_capital, min_trade_amount, stop_loss_pct)`
- `telegram_notifier.send_success(message)`
- `telegram_notifier.send_trade_closed(side, reason, profit_pct, profit_amount)`
- `telegram_notifier.send_trade_opened(side, name, quantity, price)`
- `telegram_notifier.send_warning(message)`
- `telegram_notifier.stop(self)`
- `telegram_notifier.try_connect(self)`
- `telegram_polling.clear_validation_cache(chat_id)`
- `telegram_polling.close_all_positions(chat_id)`
- `telegram_polling.get_bot_token(self)`
- `telegram_polling.get_chat_id(self)`
- `telegram_polling.handle_auto_settings(chat_id)`
- `telegram_polling.handle_buy_command(chat_id)`
- `telegram_polling.handle_cancel(chat_id)`
- `telegram_polling.handle_confirm_order(chat_id)`
- `telegram_polling.handle_price_input(chat_id, price_str)`
- `telegram_polling.handle_quantity_input(chat_id, quantity_str)`
- `telegram_polling.handle_reset_settings(chat_id)`
- `telegram_polling.handle_sell_command(chat_id)`
- `telegram_polling.handle_setting_value(chat_id, text)`
- `telegram_polling.handle_ticker_input(chat_id, ticker)`
- `telegram_polling.health_check_message(chat_id)`
- `telegram_polling.main(self)`
- `telegram_polling.now_msk(self)`
- `telegram_polling.polling_loop(self)`
- `telegram_polling.process_command(text, chat_id)`
- `telegram_polling.send_balance_message(chat_id)`
- `telegram_polling.send_help_message(chat_id)`
- `telegram_polling.send_margin_message(chat_id)`
- `telegram_polling.send_message(chat_id, text, parse_mode)`
- `telegram_polling.send_pnl_message(chat_id)`
- `telegram_polling.send_portfolio_message(chat_id)`
- `telegram_polling.send_positions_message(chat_id)`
- `telegram_polling.send_reply_keyboard(chat_id)`
- `telegram_polling.send_service_message(chat_id)`
- `telegram_polling.send_settings_message(chat_id)`
- `telegram_polling.send_status_message(chat_id)`
- `telegram_polling.show_settings_menu(chat_id)`
- `telegram_polling.start_polling_in_background(self)`
- `telegram_polling.test_connection_message(chat_id)`
- `telegram_proxy.__init__(bot_token)`
- `telegram_proxy._check_api(self)`
- `telegram_proxy.get_session(self)`
- `telegram_proxy.get_telegram_detector(bot_token)`
- `telegram_proxy.should_use_telegram(self)`
- `test_all_methods.is_market_open(ticker)`
- `test_all_methods.main(self)`
- `test_all_methods.print_results(title, results)`
- `test_all_methods.test_config(self)`
- `test_all_methods.test_models(self)`
- `test_all_methods.test_position_manager(self)`
- `test_all_methods.test_position_opener(self)`
- `test_all_methods.test_stock_scanner(self)`
- `test_all_methods.test_technical_analyzer(self)`
- `test_all_methods.test_time_utils(self)`
- `test_analyzer.main(self)`
- `test_analyzer.test_analyze_stock(stock)`
- `test_analyzer.test_fetch_candles(stock)`
- `test_analyzer.test_filter_shares(shares)`
- `test_analyzer.test_get_shares(self)`
- `test_analyzer.test_multi_timeframe(ticker, figi)`
- `test_async_orders_canceler.account_id(self)`
- `test_cached_load._get_candles(figi, from_, to, interval, instrument_id, candle_source_type)`
- `test_cached_load._get_date_point_by_index(self)`
- `test_cached_load.assert_distinct_candles(candles, interval_delta)`
- `test_cached_load.assert_file_count(cache_storage, count)`
- `test_cached_load.assert_has_cached_ranges(cache_storage, ranges)`
- `test_cached_load.assert_in_range(result_candles, start, end, interval)`
- `test_cached_load.client(mocker, market_data_service)`
- `test_cached_load.figi(self)`
- `test_cached_load.get_by_range_and_assert_has_cache(range, has_from_net, figi, interval, market_data_cache, market_data_service)`
- `test_cached_load.get_by_range_and_assert_ranges(request_range, from_cache_ranges, from_net_ranges, figi, interval, market_data_cache, market_data_service)`
- `test_cached_load.get_candles_response(start, end, interval, candle_source_type)`
- `test_cached_load.get_historical_candle(time, is_complete, candle_source)`
- `test_cached_load.log(caplog)`
- `test_cached_load.market_data_cache(settings, client)`
- `test_cached_load.market_data_service(mocker)`
- `test_cached_load.settings(self)`
- `test_cached_load.test_creates_files_with_correct_extensions(market_data_service, market_data_cache, settings, log, figi)`
- `test_cached_load.test_loads_cache_merge_in_right(market_data_service, market_data_cache, settings, log, figi)`
- `test_cached_load.test_loads_cache_merge_out(market_data_service, market_data_cache, settings, log, figi)`
- `test_cached_load.test_loads_cache_merge_out_right(market_data_service, market_data_cache, settings, log, figi)`
- `test_cached_load.test_loads_cache_miss(market_data_service, market_data_cache, settings, figi)`
- `test_cached_load.test_loads_from_cache_and_left_from_net(market_data_service, market_data_cache, figi)`
- `test_cached_load.test_loads_from_cache_and_right_from_net(market_data_service, market_data_cache, figi)`
- `test_cached_load.test_loads_from_net(market_data_cache, figi)`
- `test_cached_load.test_loads_from_net_then_from_cache(market_data_service, market_data_cache, log, figi)`
- `test_datetime_utils.interval(request)`
- `test_datetime_utils.test_floor_ceil(interval)`
- `test_get_all_candles._get_duplicated_candle_response(self)`
- `test_get_all_candles.candles_response(historical_candle)`
- `test_get_all_candles.figi(self)`
- `test_get_all_candles.from_(self)`
- `test_get_all_candles.historical_candle(self)`
- `test_get_all_candles.market_data_service(mocker)`
- `test_get_all_candles.test_deduplicates(figi, mocker, market_data_service, from_, to, candles_response, interval, historical_candle)`
- `test_get_all_candles.test_get_all_candles(figi, mocker, market_data_service, from_, to, candles_response, interval, call_count, use_to)`
- `test_get_all_candles.to(self)`
- `test_instruments.instruments_client_service(self)`
- `test_instruments.instruments_service(self)`
- `test_instruments.test_bond_by(instruments_service)`
- `test_instruments.test_bonds(instruments_service)`
- `test_instruments.test_create_favorite_group(instruments_service)`
- `test_instruments.test_currencies(instruments_service)`
- `test_instruments.test_currency_by(instruments_service)`
- `test_instruments.test_delete_favorite_group(instruments_service)`
- `test_instruments.test_edit_favorites(instruments_service)`
- `test_instruments.test_etf_by(instruments_service)`
- `test_instruments.test_etfs(instruments_service)`
- `test_instruments.test_future_by(instruments_service)`
- `test_instruments.test_futures(instruments_service)`
- `test_instruments.test_get_accrued_interests(instruments_service)`
- `test_instruments.test_get_dividends(instruments_service)`
- `test_instruments.test_get_favorite_groups(instruments_service)`
- `test_instruments.test_get_favorites(instruments_service)`
- `test_instruments.test_get_favorites_with_group(instruments_service)`
- `test_instruments.test_get_futures_margin(instruments_service)`
- `test_instruments.test_get_insider_deals(instruments_service)`
- `test_instruments.test_get_instrument_by(instruments_service)`
- `test_instruments.test_get_risk_rates(instruments_service)`
- `test_instruments.test_share_by(instruments_service)`
- `test_instruments.test_shares(instruments_service)`
- `test_instruments.test_structured_notes(instruments_client_service)`
- `test_instruments.test_structured_notes_by(instruments_client_service)`
- `test_instruments.test_trading_schedules(instruments_service)`
- `test_instruments_cache.instrument_response(self)`
- `test_instruments_cache.test_cache(method_to_cache, mocker, instrument_response)`
- `test_marketdata.market_data_service(self)`
- `test_marketdata.test_get_candles(market_data_service)`
- `test_marketdata.test_get_last_prices(market_data_service)`
- `test_marketdata.test_get_order_book(market_data_service)`
- `test_marketdata.test_get_trading_status(market_data_service)`
- `test_marketdata.test_market_data_request_get_my_subscriptions(self)`
- `test_marketdata.test_subscribe_trades_request(self)`
- `test_new_architecture.run_all_tests(self)`
- `test_new_architecture.test_bot_integration(self)`
- `test_new_architecture.test_cache_manager(self)`
- `test_new_architecture.test_capital_manager(self)`
- `test_new_architecture.test_circuit_breaker(self)`
- `test_new_architecture.test_order_emulator(self)`
- `test_new_architecture.test_price_rounder(self)`
- `test_new_architecture.test_signal_analyzer(self)`
- `test_new_architecture.test_trading_orchestrator(self)`
- `test_operations.operations_service(self)`
- `test_operations.test_get_operations(operations_service)`
- `test_operations.test_get_portfolio(operations_service)`
- `test_operations.test_get_positions(operations_service)`
- `test_operations.test_get_withdraw_limits(operations_service)`
- `test_orders.orders_service(self)`
- `test_orders.test_cancel_order(orders_service)`
- `test_orders.test_get_order_state(orders_service)`
- `test_orders.test_get_orders(orders_service)`
- `test_orders.test_post_order(orders_service)`
- `test_orders_canceler.account_id(self)`
- `test_orders_canceler.orders_service(mocker)`
- `test_orders_canceler.services(mocker, orders_service, stop_orders_service)`
- `test_orders_canceler.stop_orders_service(mocker)`
- `test_orders_canceler.test_cancels_all_orders(services, orders_service, stop_orders_service, account_id, orders, stop_orders)`
- `test_position_opening.__init__(ticker, figi, price)`
- `test_position_opening._check_api(self)`
- `test_position_opening._check_capital(self)`
- `test_position_opening._check_instruments(self)`
- `test_position_opening._get_figi_by_ticker(ticker)`
- `test_position_opening._print_summary(self)`
- `test_position_opening._test_direct_purchase(self)`
- `test_position_opening._test_filtering_detailed(self)`
- `test_position_opening._test_signal_detection(self)`
- `test_position_opening.main(self)`
- `test_position_opening.run_diagnostic(self)`
- `test_position_opening.separator(char, length)`
- `test_protobuf_to_dataclass.test_protobuf_to_dataclass_does_not_raise_by_default(unsupported_model, caplog)`
- `test_protobuf_to_dataclass.test_protobuf_to_dataclass_does_not_raise_when_set_true(unsupported_model, use_default_enum_if_error)`
- `test_protobuf_to_dataclass.test_protobuf_to_dataclass_does_raise_when_set_false(unsupported_model, use_default_enum_if_error)`
- `test_protobuf_to_dataclass.unsupported_model(self)`
- `test_quotation_convert.quotation(request)`
- `test_quotation_convert.test_abs(quotation)`
- `test_quotation_convert.test_comparison(quotation_left, quotation_right, comparator)`
- `test_quotation_convert.test_decimal_to_quotation(decimal, quotation)`
- `test_quotation_convert.test_nano_overfill_transfers(units, nano)`
- `test_quotation_convert.test_operations(quotation_left, quotation_right, operation)`
- `test_quotation_convert.test_quotation_to_decimal(quotation, decimal)`
- `test_round_datetime_range.test_round_datetime_range(interval, date_range, expected_range)`
- `test_sandbox.account_id(sandbox_service, initial_balance_pay_in)`
- `test_sandbox.async_order(instrument_id, quantity, price, direction, account_id, order_type, async_order_id)`
- `test_sandbox.async_order_id(self)`
- `test_sandbox.direction(self)`
- `test_sandbox.figi(self)`
- `test_sandbox.initial_balance_pay_in(self)`
- `test_sandbox.instrument_id(self)`
- `test_sandbox.order(instrument_id, quantity, price, direction, account_id, order_type, order_id)`
- `test_sandbox.order_id(self)`
- `test_sandbox.order_type(self)`
- `test_sandbox.price(self)`
- `test_sandbox.quantity(self)`
- `test_sandbox.sandbox_service(self)`
- `test_sandbox.stop_order_direction(self)`
- `test_sandbox.stop_order_status(self)`
- `test_sandbox.test_cancel_sandbox_order(sandbox_service, order, account_id)`
- `test_sandbox.test_close_sandbox_account(sandbox_service)`
- `test_sandbox.test_get_sandbox_accounts(sandbox_service, account_id)`
- `test_sandbox.test_get_sandbox_operations(sandbox_service, account_id, order, figi)`
- `test_sandbox.test_get_sandbox_order_state(sandbox_service, order, account_id, instrument_id, direction, quantity)`
- `test_sandbox.test_get_sandbox_orders(sandbox_service, order, account_id)`
- `test_sandbox.test_get_sandbox_portfolio(sandbox_service, account_id, initial_balance_pay_in)`
- `test_sandbox.test_get_sandbox_positions(sandbox_service, account_id, order, order_type)`
- `test_sandbox.test_open_sandbox_account(sandbox_service)`
- `test_sandbox.test_post_sandbox_order(sandbox_service, order, instrument_id, direction, quantity)`
- `test_sandbox.test_post_sandbox_order_async(sandbox_service, async_order, instrument_id, direction, quantity, async_order_id)`
- `test_sandbox.test_sandbox_cancel_stop_order(sandbox_service, account_id)`
- `test_sandbox.test_sandbox_get_order_prices(sandbox_service, account_id, instrument_id)`
- `test_sandbox.test_sandbox_get_stop_orders(sandbox_service, account_id, stop_order_status)`
- `test_sandbox.test_sandbox_pay_in(sandbox_service, account_id, initial_balance_pay_in)`
- `test_sandbox.test_sandbox_post_stop_order(sandbox_service, account_id, instrument_id, stop_order_direction, quantity, price)`
- `test_sandbox.wait_for_ratelimit(self)`
- `test_sandbox_cached_load.sandbox_service(self)`
- `test_sandbox_cached_load.test_same_from_net_and_cache(sandbox_service, calls_kwargs)`
- `test_signals.signals_service(self)`
- `test_signals.test_get_signals(signals_service)`
- `test_signals.test_get_strategies(signals_service)`
- `test_stoporders.stop_orders_service(self)`
- `test_stoporders.test_cancel_stop_order(stop_orders_service)`
- `test_stoporders.test_get_stop_orders(stop_orders_service)`
- `test_stoporders.test_post_stop_order(stop_orders_service)`
- `test_trader.account_id(self)`
- `test_trader.balance(self)`
- `test_trader.figi(self)`
- `test_trader.portfolio_positions(self)`
- `test_trader.portfolio_response(portfolio_positions, balance)`
- `test_trader.settings(figi, account_id)`
- `test_trader.test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`
- `test_trader.token(self)`
- `test_trader_in_sandbox._ensure_is_market_active(settings)`
- `test_trader_in_sandbox.account(token, real_services, balance)`
- `test_trader_in_sandbox.account_id(account)`
- `test_trader_in_sandbox.balance(self)`
- `test_trader_in_sandbox.figi(self)`
- `test_trader_in_sandbox.mock_market_data_service(real_services)`
- `test_trader_in_sandbox.mock_market_data_stream_service(real_services)`
- `test_trader_in_sandbox.mock_operations_service(real_services)`
- `test_trader_in_sandbox.mock_orders_service(real_services)`
- `test_trader_in_sandbox.mock_users_service(real_services, mocker)`
- `test_trader_in_sandbox.mocked_services(real_services, mock_market_data_service, mock_market_data_stream_service, mock_operations_service, mock_users_service, mock_orders_service)`
- `test_trader_in_sandbox.settings(figi, account_id)`
- `test_trader_in_sandbox.test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog)`
- `test_trader_in_sandbox.token(self)`
- `test_trader_on_real_market_data._market_data_stream(self)`
- `test_trader_on_real_market_data.account_id(self)`
- `test_trader_on_real_market_data.after_start_candles(real_market_data_test_start, real_market_data)`
- `test_trader_on_real_market_data.balance(self)`
- `test_trader_on_real_market_data.current_market_data(self)`
- `test_trader_on_real_market_data.figi(self)`
- `test_trader_on_real_market_data.initial_candles(real_market_data_test_start, real_market_data)`
- `test_trader_on_real_market_data.mock_market_data_stream_service(real_services, mocker, figi, settings, current_market_data, freezer, after_start_candles, real_market_data_test_from, real_market_data_test_start, real_market_data_test_end)`
- `test_trader_on_real_market_data.portfolio_positions(self)`
- `test_trader_on_real_market_data.portfolio_response(portfolio_positions, balance)`
- `test_trader_on_real_market_data.real_market_data(real_services, real_market_data_test_from, real_market_data_test_end, figi, settings)`
- `test_trader_on_real_market_data.real_market_data_test_end(request)`
- `test_trader_on_real_market_data.real_market_data_test_from(request)`
- `test_trader_on_real_market_data.real_market_data_test_start(request)`
- `test_trader_on_real_market_data.settings(figi, account_id)`
- `test_trader_on_real_market_data.start_datetime(self)`
- `test_trader_on_real_market_data.test_trade(moving_average_strategy_trader, strategy, account_manager, signal_executor, plotter, supervisor, caplog, freezer)`
- `test_trader_on_real_market_data.token(self)`
- `test_ttl_cache._assert_ttl_cache(ttl_cache_class, expires)`
- `test_ttl_cache.test_overriden_cache(self)`
- `test_ttl_cache.test_standard_cache(self)`
- `test_users.test_currency_transfer(users_service)`
- `test_users.test_get_accounts(users_service)`
- `test_users.test_get_bank_accounts(users_service)`
- `test_users.test_get_info(users_service)`
- `test_users.test_get_margin_attributes(users_service)`
- `test_users.test_get_user_tariff(users_service)`
- `test_users.users_service(self)`
- `test_utils.test_get_intervals(candle_interval, interval, intervals)`
- `test_utils.test_is_empty_or_uuid(s, expected)`
- `test_weekend_trading.__init__(live_mode)`
- `test_weekend_trading._is_weekend_trading_allowed(self)`
- `test_weekend_trading._print_summary(self)`
- `test_weekend_trading._save_results(self)`
- `test_weekend_trading._test_api_availability(self)`
- `test_weekend_trading._test_instrument_list(self)`
- `test_weekend_trading._test_is_weekend(self)`
- `test_weekend_trading._test_place_order(self)`
- `test_weekend_trading._test_price_fetching(self)`
- `test_weekend_trading._test_trading_status(self)`
- `test_weekend_trading._test_weekend_schedule(self)`
- `test_weekend_trading.main(self)`
- `test_weekend_trading.run(self)`
- `time_utils._get_static_holidays(year)`
- `time_utils.ensure_moscow_tz(dt)`
- `time_utils.format_time_for_log(dt)`
- `time_utils.format_time_short(dt)`
- `time_utils.get_current_session_name(self)`
- `time_utils.get_moscow_time(self)`
- `time_utils.get_moscow_time_iso(self)`
- `time_utils.get_next_trading_start(self)`
- `time_utils.get_priority_session(self)`
- `time_utils.get_russian_holidays(year)`
- `time_utils.get_session_time_remaining(self)`
- `time_utils.get_trading_status(self)`
- `time_utils.get_trading_status_message(self)`
- `time_utils.is_auction_close(self)`
- `time_utils.is_auction_open(self)`
- `time_utils.is_collect_orders(self)`
- `time_utils.is_dsvd_auction(self)`
- `time_utils.is_dsvd_order_execution(self)`
- `time_utils.is_dsvd_trading_time(self)`
- `time_utils.is_evening_session(self)`
- `time_utils.is_exchange_time(self)`
- `time_utils.is_holiday(dt)`
- `time_utils.is_holiday_date(dt)`
- `time_utils.is_main_session(self)`
- `time_utils.is_morning_session(self)`
- `time_utils.is_order_execution_time(self)`
- `time_utils.is_technical_break(self)`
- `time_utils.is_trading_time(self)`
- `time_utils.is_trading_time_for_ticker(ticker, figi)`
- `time_utils.is_weekend(self)`
- `time_utils.seconds_until_trading(self)`
- `trader.__init__(strategy, settings, services, state, signal_executor, account_manager, supervisor)`
- `trader._convert_to_data_event(candle_event)`
- `trader._ensure_marginal_trade_active(self)`
- `trader._execute(signal)`
- `trader._filter_closing_signals(signals)`
- `trader._filter_opening_signals(signals)`
- `trader._get_signals(self)`
- `trader._is_candle_fresh(candle)`
- `trader._make_observations(self)`
- `trader._refresh_data(self)`
- `trader._subscribe(self)`
- `trader.request_iterator(self)`
- `trader.trade(self)`
- `trader_base.__init__(strategy, services, settings)`
- `trader_base._convert_candle(candle)`
- `trader_base._convert_historic_candles_into_candle_events(historic_candles)`
- `trader_base._load_candles(period)`
- `trader_interface.trade(self)`
- `trading_loop.__init__(bot)`
- `trading_loop._adaptive_configuration(total_capital)`
- `trading_loop._apply_trading_parameters(self)`
- `trading_loop._calculate_sleep_time(cycle_time)`
- `trading_loop._check_margin(self)`
- `trading_loop._check_overnight_positions(self)`
- `trading_loop._check_positions(self)`
- `trading_loop._check_trading_time(self)`
- `trading_loop._close_by_time(current_time, positions)`
- `trading_loop._close_positions_if_needed(positions, total_capital)`
- `trading_loop._configure_short(total_capital)`
- `trading_loop._get_capital(self)`
- `trading_loop._get_consecutive_losses(self)`
- `trading_loop._get_positions(self)`
- `trading_loop._get_tbank(self)`
- `trading_loop._get_telegram(self)`
- `trading_loop._handle_margin_status(margin_rate)`
- `trading_loop._is_exchange_time(self)`
- `trading_loop._is_holiday(self)`
- `trading_loop._log_configuration(self)`
- `trading_loop._log_final_stats(self)`
- `trading_loop._log_positions(positions)`
- `trading_loop._log_status(total_capital, positions_count, margin_rate)`
- `trading_loop._open_positions(total_capital, available_funds, current_positions)`
- `trading_loop._run(self)`
- `trading_loop._sync_positions(self)`
- `trading_loop._update_flask_status(total_capital)`
- `trading_loop._update_market_conditions(self)`
- `trading_loop._update_trading_mode(self)`
- `trading_loop.cleanup_memory(self)`
- `trading_loop.start(self)`
- `trading_loop.stop(self)`
- `trading_orchestrator.__init__(bot)`
- `trading_orchestrator._calculate_sleep_time(cycle_duration)`
- `trading_orchestrator._can_open_position(stock)`
- `trading_orchestrator._check_margin(self)`
- `trading_orchestrator._check_positions(self)`
- `trading_orchestrator._get_available_funds(self)`
- `trading_orchestrator._get_available_stocks(available)`
- `trading_orchestrator._get_capital(self)`
- `trading_orchestrator._get_positions(self)`
- `trading_orchestrator._is_trading_time(self)`
- `trading_orchestrator._open_position(stock, available)`
- `trading_orchestrator._open_positions(total_capital, available, current_positions)`
- `trading_orchestrator._run(self)`
- `trading_orchestrator._save_state(self)`
- `trading_orchestrator._sleep(seconds)`
- `trading_orchestrator._update_market_conditions(self)`
- `trading_orchestrator._update_status(total, positions)`
- `trading_orchestrator.get_stats(self)`
- `trading_orchestrator.start(self)`
- `trading_orchestrator.stop(self)`
- `trailing_stop.__init__(bot)`
- `trailing_stop._check_single(figi, stop)`
- `trailing_stop.add_trailing_stop(figi, activation_price, trailing_pct)`
- `trailing_stop.check_all(self)`
- `trailing_stop.check_chebotarev_stops(positions, prices, atrs)`
- `trailing_stop.main(self)`
- `trailing_stop.set_chebotarev_trailing_stop(position, current_price, highest_price, atr)`
- `ttl_cache.__contains__(key)`
- `ttl_cache.__init__(default_ttl, max_size, name)`
- `ttl_cache.__len__(self)`
- `ttl_cache.__repr__(self)`
- `ttl_cache._cleanup_expired(key)`
- `ttl_cache._enforce_max_size(self)`
- `ttl_cache._test_ttl_cache(self)`
- `ttl_cache.cached(ttl, key_prefix)`
- `ttl_cache.clear(self)`
- `ttl_cache.clear_all(self)`
- `ttl_cache.debug(msg)`
- `ttl_cache.decorator(func)`
- `ttl_cache.delete(key)`
- `ttl_cache.exists(key)`
- `ttl_cache.get(key, default)`
- `ttl_cache.get_stats(self)`
- `ttl_cache.get_ttl(key)`
- `ttl_cache.info(msg)`
- `ttl_cache.items(self)`
- `ttl_cache.keys(self)`
- `ttl_cache.set(key, value, ttl)`
- `ttl_cache.warning(msg)`
- `ttl_cache.wrapper(self)`
- `update_issue_templates.add_version(version, file)`
- `update_issue_templates.main(self)`
- `update_package_version.main(self)`
- `update_package_version.set_version(new_value, constant_name, file_path)`
- `users.currency_transfer(request)`
- `users.get_account_values(request)`
- `users.get_accounts(request)`
- `users.get_bank_accounts(request)`
- `users.get_info(request)`
- `users.get_margin_attributes(request)`
- `users.get_user_tariff(request)`
- `users.pay_in(request)`
- `users_pb2_grpc.CurrencyTransfer(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.GetAccountValues(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.GetAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.GetBankAccounts(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.GetInfo(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.GetMarginAttributes(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.GetUserTariff(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.PayIn(request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata)`
- `users_pb2_grpc.__init__(channel)`
- `users_pb2_grpc.add_UsersServiceServicer_to_server(servicer, server)`
- `utils._(self)`
- `utils.candle_interval_to_subscription_interval(candle_interval)`
- `utils.candle_interval_to_timedelta(candle_interval)`
- `utils.ceil_datetime(datetime_, delta)`
- `utils.dataclass_from_dict(klass, d)`
- `utils.decimal_to_money(decimal, currency)`
- `utils.decimal_to_quotation(decimal)`
- `utils.decorator_func(f)`
- `utils.empty_or_uuid(s)`
- `utils.filter_distinct_candles(candles)`
- `utils.floor_datetime(datetime_, delta)`
- `utils.get_intervals(interval, from_, to)`
- `utils.money_to_decimal(money)`
- `utils.now(self)`
- `utils.quotation_to_decimal(quotation)`
- `utils.quotation_to_money(quotation, currency)`
- `utils.round_datetime_range(date_range, interval)`
- `utils.skip_when(exception_type, is_error_message_expected, reason)`
- `utils.with_filtering_distinct_candles(f)`
- `utils.wrapper(self)`
- `validation_cache.__init__(default_ttl_hours)`
- `validation_cache.clear(self)`
- `validation_cache.get(ticker)`
- `validation_cache.set(ticker, passed, stats)`
- `validation_service.__init__(gateway, price_rounder)`
- `validation_service._check_margin_trading(self)`
- `validation_service._has_position(figi)`
- `validation_service.validate_order(figi, quantity, direction, price)`
- `validator.__init__(bot)`
- `validator._get_instrument_filter(self)`
- `validator._get_tbank(self)`
- `validator._perform_validation(ticker)`
- `validator.clear_cache(self)`
- `validator.get_cached_validation(ticker)`
- `validator.get_stats(self)`
- `validator.validate(ticker, force)`
- `version.get_current_version(self)`
- `version.main(self)`
- `version.next_beta_version(version)`
- `version.parse_version(version)`
- `version.remove_prefix(text, prefix)`
- `version.version_to_str(version)`
- `watchdog.__init__(bot, check_interval, max_idle_cycles, max_memory_mb, max_cpu_percent)`
- `watchdog._check_bot_health(self)`
- `watchdog._restart_bot(reason)`
- `watchdog._watchdog_loop(self)`
- `watchdog.do_restart(self)`
- `watchdog.get_stats(self)`
- `watchdog.start(self)`
- `watchdog.stop(self)`
- `web_server.health_check(self)`
- `web_server.set_telegram_bot(bot)`
- `web_server.status(self)`
- `web_server.telegram_webhook(self)`
- `wiseplat_cancel_all_stop_orders.main(self)`
- `wiseplat_create_take_profit_stop_order.main(self)`
- `wiseplat_get_figi_for_ticker.main(self)`
- `wiseplat_live_strategy_print_ohlcv.__init__(figi, timeframe, days_back, check_interval, client)`
- `wiseplat_set_get_sandbox_balance.add_money_sandbox(client, account_id, money, currency)`
- `wiseplat_set_get_sandbox_balance.main(self)`
- `worker.main(self)`
- `worker.ping_health_check(self)`
- `worker.signal_handler(signum, frame)`