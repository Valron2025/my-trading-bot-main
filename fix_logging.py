# fix_logging.py
import os
import re
from pathlib import Path

print("🔧 ИСПРАВЛЕНИЕ ЛОГИРОВАНИЯ...")
print("=" * 50)

# 1. ИСПРАВИТЬ logger.py
logger_file = Path("trading_bot/logger.py")

if logger_file.exists():
    with open(logger_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Проверяем, есть ли уже propagate = False
    if "self._logger.propagate = False" not in content:
        # Добавляем строку
        content = content.replace(
            'self._logger = logging.getLogger(name)',
            'self._logger = logging.getLogger(name)\n        self._logger.propagate = False'
        )
        with open(logger_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print("✅ logger.py - ИСПРАВЛЕН")
    else:
        print("ℹ️ logger.py - УЖЕ ИСПРАВЛЕН")
else:
    print("❌ Файл logger.py не найден!")

print("=" * 50)

# 2. ПОКАЗАТЬ ФАЙЛЫ С basicConfig (для информации)
print("\n📋 ФАЙЛЫ С basicConfig (нужно удалить вручную):")
print("-" * 50)

files_with_basic = []
for py_file in Path(".").rglob("*.py"):
    if "logger.py" in str(py_file) or ".venv" in str(py_file):
        continue
    try:
        with open(py_file, 'r', encoding='utf-8') as f:
            content = f.read()
            if "basicConfig" in content:
                files_with_basic.append(str(py_file))
    except:
        pass

if files_with_basic:
    for f in files_with_basic[:10]:  # Показываем первые 10
        print(f"   📄 {f}")
    if len(files_with_basic) > 10:
        print(f"   ... и ещё {len(files_with_basic) - 10} файлов")
else:
    print("   ✅ Нет файлов с basicConfig")

print("=" * 50)
print("\n✅ ГОТОВО! Перезапустите бота:")
print("   python run.py")
print("   или")
print("   python app.py")