# main.py - исправленная версия

# !/usr/bin/env python
# -*- coding: utf-8 -*-
"""Главный файл для запуска торгового бота"""

import sys
import os
import time
import signal
import asyncio
from pathlib import Path

# Добавляем корень проекта в путь
PROJECT_ROOT = Path(__file__).parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Импортируем бот и запускаем
from trading_bot import create_bot
from trading_bot.logger import info, success, warning, error, debug
from trading_bot.config import config

# Глобальная переменная для бота
_bot = None
_loop = None


def signal_handler(sig, frame):
    """Обработчик сигналов для корректной остановки"""
    info("\n🛑 Получен сигнал остановки...")

    if _loop and _loop.is_running():
        try:
            for task in asyncio.all_tasks(_loop):
                if task is not asyncio.current_task():
                    task.cancel()
            _loop.run_until_complete(asyncio.sleep(0.5))
        except Exception as e:
            debug(f"Ошибка при отмене задач: {e}")

    if _bot:
        try:
            _bot.stop()
        except Exception as e:
            debug(f"Ошибка при остановке бота: {e}")

    info("🛑 Бот остановлен")
    sys.exit(0)


def main():
    global _bot, _loop

    print("🚀 ЗАПУСК ТОРГОВОГО БОТА")
    print("=" * 60)

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    try:
        _loop = asyncio.get_event_loop()
    except RuntimeError:
        _loop = asyncio.new_event_loop()
        asyncio.set_event_loop(_loop)

    try:
        # Создаём бота
        _bot = create_bot()

        # ========== ✅ СИНХРОНИЗАЦИЯ ПЕРЕД ЗАПУСКОМ ==========
        info("🔄 Синхронизация позиций...")
        _bot.position_closer.sync_existing_positions()

        # ========== ✅ ОБНОВЛЕНИЕ КАПИТАЛА ==========
        _, total, _ = _bot._get_tbank().get_available_funds()
        config.total_capital = total
        info(f"💰 Капитал обновлён в конфиге: {total:.2f}₽")

        # ========== ✅ ОЧИСТКА КЭША СКАНЕРА ==========
        _bot.clear_scanner_cache()
        info("🧹 Кэш сканера очищен")

        info("⏳ Бот запускается...")
        _bot.start()

        info("✅ Бот запущен и работает")
        info("🔄 Бот работает в фоновом режиме. Нажмите Ctrl+C для остановки.")

        while True:
            try:
                _loop.run_until_complete(asyncio.sleep(1))
                if int(time.time()) % 60 == 0:
                    pass
            except KeyboardInterrupt:
                raise
            except RuntimeError:
                break
            except Exception as e:
                error(f"⚠️ Ошибка в основном цикле: {e}")
                time.sleep(5)

    except KeyboardInterrupt:
        info("\n🛑 Бот остановлен пользователем (Ctrl+C)")
        try:
            if _bot:
                _bot.stop()
        except:
            pass
    except Exception as e:
        error(f"❌ Ошибка: {e}")
        import traceback
        traceback.print_exc()
        try:
            if _bot:
                _bot.stop()
        except:
            pass
    finally:
        if _loop and not _loop.is_closed():
            try:
                for task in asyncio.all_tasks(_loop):
                    task.cancel()
                _loop.run_until_complete(asyncio.sleep(0.1))
                _loop.close()
            except:
                pass

        info("🛑 Бот завершил работу")


if __name__ == "__main__":
    main()