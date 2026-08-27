# fix_lot_issue.py
"""
Скрипт для диагностики и исправления проблемы с лотами
Запуск: python fix_lot_issue.py
"""

import sys
import os
from pathlib import Path

# Добавляем корневую директорию в путь
sys.path.insert(0, str(Path(__file__).parent))

from trading_bot.logger import info, success, warning, error, debug, sep
from trading_bot.api.tbank_client import tbank


def check_position_quantity():
    """Проверка текущих позиций на корректность количества"""
    sep("=")
    info("📊 ПРОВЕРКА ТЕКУЩИХ ПОЗИЦИЙ")
    sep("=")
    
    try:
        positions = tbank.get_positions()
        if not positions:
            info("   Нет открытых позиций")
            return
        
        info(f"   Найдено позиций: {len(positions)}")
        for pos in positions:
            figi = pos.get('figi', 'unknown')
            qty = pos.get('quantity', 0)
            avg_price = pos.get('avg_price', 0)
            
            # Получаем лот
            lot = tbank.get_lot(figi)
            
            info(f"\n   📌 {figi[:12]}:")
            info(f"      Количество: {qty} шт")
            info(f"      Лот: {lot} шт")
            info(f"      Лотов: {qty // lot if lot > 0 else 0}")
            info(f"      Средняя цена: {avg_price:.2f}₽")
            
            # Проверка: если количество > 1000, это подозрительно
            if qty > 1000 and lot > 1:
                warning(f"      ⚠️ ПОДОЗРИТЕЛЬНО БОЛЬШОЕ КОЛИЧЕСТВО! {qty} шт")
                warning(f"      ➜ Должно быть около {qty // lot} лотов")
                warning(f"      ➜ Сумма: {qty * avg_price:,.0f}₽")
                
    except Exception as e:
        error(f"   Ошибка: {e}")


def check_lot_for_instrument(figi: str):
    """Проверка лота для конкретного инструмента"""
    try:
        lot = tbank.get_lot(figi)
        info(f"   Лот для {figi}: {lot} шт")
        return lot
    except Exception as e:
        error(f"   Ошибка: {e}")
        return 1


def find_all_figi():
    """Поиск всех FIGI в коде проекта"""
    sep("=")
    info("🔍 ПОИСК ВСЕХ FIGI В КОДЕ")
    sep("=")
    
    project_root = Path(__file__).parent
    figi_found = set()
    
    for py_file in project_root.rglob("*.py"):
        if "venv" in str(py_file) or "__pycache__" in str(py_file):
            continue
        try:
            with open(py_file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                # Ищем FIGI (начинаются с BBG)
                import re
                found = re.findall(r'["\'](BBG[A-Z0-9]{8,})["\']', content)
                for f in found:
                    figi_found.add(f)
        except:
            pass
    
    info(f"   Найдено FIGI в коде: {len(figi_found)}")
    for figi in sorted(figi_found):
        info(f"      {figi}")


def check_code_for_lot_issues():
    """Проверка кода на потенциальные проблемы с лотами"""
    sep("=")
    info("🔍 ПРОВЕРКА КОДА НА ПРОБЛЕМЫ С ЛОТАМИ")
    sep("=")
    
    project_root = Path(__file__).parent
    issues = []
    
    # Файлы для проверки
    files_to_check = [
        "trading_bot/api/order_executor.py",
        "trading_bot/api/tbank_client.py",
        "trading_bot/trading/position_sizer.py",
        "trading_bot/trading/position_opener.py",
        "trading_bot/risk/position_manager.py",
    ]
    
    for file_path in files_to_check:
        full_path = project_root / file_path
        if not full_path.exists():
            warning(f"   ⚠️ Файл не найден: {file_path}")
            continue
        
        try:
            with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
                info(f"\n   📄 {file_path}:")
                
                # Ищем потенциальные проблемы
                has_lot_conversion = False
                has_lot_check = False
                
                for i, line in enumerate(lines):
                    # Проверка на преобразование лотов
                    if 'lot' in line.lower() and ('*' in line or '/' in line):
                        if 'lot' in line and 'quantity' in line:
                            has_lot_conversion = True
                            info(f"      ✅ Строка {i+1}: {line.strip()[:80]}")
                    
                    # Проверка на проверку кратности
                    if 'quantity % lot' in line or 'quantity // lot' in line:
                        has_lot_check = True
                        info(f"      ✅ Проверка лота в строке {i+1}")
                    
                    # Подозрительные паттерны
                    if 'quantity=quantity' in line and 'lot' not in line.lower():
                        if i < len(lines) - 1:
                            next_line = lines[i+1]
                            if 'lot' not in next_line.lower():
                                issues.append((file_path, i+1, "quantity без проверки лота"))
                
                if not has_lot_check:
                    warning(f"      ⚠️ НЕТ ПРОВЕРКИ КРАТНОСТИ ЛОТУ!")
                if not has_lot_conversion:
                    warning(f"      ⚠️ НЕТ ПРЕОБРАЗОВАНИЯ ЛОТОВ!")
                    
        except Exception as e:
            error(f"   Ошибка чтения {file_path}: {e}")
    
    if issues:
        sep("-")
        warning("⚠️ НАЙДЕНЫ ПОТЕНЦИАЛЬНЫЕ ПРОБЛЕМЫ:")
        for file_path, line, issue in issues:
            warning(f"   {file_path}:{line} - {issue}")


def simulate_position_calculation():
    """Симуляция расчёта позиции для AFKS"""
    sep("=")
    info("🧪 СИМУЛЯЦИЯ РАСЧЁТА ПОЗИЦИИ ДЛЯ AFKS")
    sep("=")
    
    # Параметры для AFKS
    price = 7.24
    lot = 100
    capital = 6000
    position_pct = 0.08
    
    max_position_value = capital * position_pct
    info(f"   📊 Параметры:")
    info(f"      Цена: {price}₽")
    info(f"      Лот: {lot} шт")
    info(f"      Капитал: {capital}₽")
    info(f"      % позиции: {position_pct * 100}%")
    info(f"      Макс. сумма: {max_position_value:.0f}₽")
    
    # Расчёт
    quantity = int(max_position_value / price)
    info(f"\n   🔢 Расчёт:")
    info(f"      1. Базовое количество: {quantity} шт")
    
    # Корректировка по лоту
    if lot > 1:
        corrected = (quantity // lot) * lot
        if corrected == 0:
            corrected = lot
        info(f"      2. После корректировки по лоту: {corrected} шт ({corrected//lot} лотов)")
    else:
        corrected = quantity
        info(f"      2. Лот = 1, количество: {corrected} шт")
    
    total_cost = corrected * price
    info(f"      3. Сумма сделки: {total_cost:.0f}₽")
    info(f"      4. Процент от капитала: {total_cost / capital * 100:.1f}%")
    
    # Проверка
    if corrected > 100:
        warning(f"\n   ⚠️ ПОДОЗРИТЕЛЬНО! Количество {corrected} шт > 100")
        warning(f"      Возможно, ошибка в преобразовании лотов!")
        warning(f"      Должно быть: {corrected // lot} лотов")
    else:
        success(f"\n   ✅ Количество корректно: {corrected} шт ({corrected//lot} лотов)")


def main():
    """Главная функция"""
    sep("=")
    info("🔧 ДИАГНОСТИКА ПРОБЛЕМЫ С ЛОТАМИ")
    info("   Версия 1.0")
    sep("=")
    
    # 1. Проверка текущих позиций
    check_position_quantity()
    
    # 2. Проверка кода
    check_code_for_lot_issues()
    
    # 3. Симуляция расчёта
    simulate_position_calculation()
    
    # 4. Поиск FIGI
    find_all_figi()
    
    sep("=")
    success("✅ ДИАГНОСТИКА ЗАВЕРШЕНА")
    info("   Если обнаружены проблемы, выполните:")
    info("   1. Проверьте файлы с ⚠️")
    info("   2. Убедитесь, что quantity передаётся в ШТУКАХ")
    info("   3. Убедитесь, что в API передаются ЛОТЫ")
    sep("=")


if __name__ == "__main__":
    main()