#!/usr/bin/env python3
"""РњРёРЅРёРјР°Р»СЊРЅС‹Р№ web СЃРµСЂРІРµСЂ РґР»СЏ Render - СЃ РїРѕРґРґРµСЂР¶РєРѕР№ Telegram webhook"""

import os
import logging
from flask import Flask, jsonify, request
from datetime import datetime

from trading_bot.logger import get_logger
logger = get_logger(__name__)

app = Flask(__name__)

# Р“Р»РѕР±Р°Р»СЊРЅР°СЏ СЃСЃС‹Р»РєР° РЅР° Telegram Р±РѕС‚Р° (СѓСЃС‚Р°РЅР°РІР»РёРІР°РµС‚СЃСЏ РёР· worker.py)
_telegram_bot = None


def set_telegram_bot(bot):
    """РЈСЃС‚Р°РЅРѕРІРєР° РіР»РѕР±Р°Р»СЊРЅРѕР№ СЃСЃС‹Р»РєРё РЅР° Telegram Р±РѕС‚Р°"""
    global _telegram_bot
    _telegram_bot = bot


@app.route('/')
@app.route('/health')
def health_check():
    return jsonify({
        "status": "running",
        "timestamp": datetime.now().isoformat(),
        "service": "web",
        "telegram_bot": _telegram_bot is not None
    }), 200


@app.route(f'/webhook/{os.getenv("TELEGRAM_TOKEN", "")}', methods=['POST'])
def telegram_webhook():
    """Webhook РґР»СЏ Telegram - РїСЂРёРЅРёРјР°РµС‚ РІС…РѕРґСЏС‰РёРµ СЃРѕРѕР±С‰РµРЅРёСЏ"""
    try:
        data = request.get_json()
        if not data or 'message' not in data:
            return "ok", 200

        msg = data['message']
        text = msg.get('text', '')
        chat_id = msg.get('chat', {}).get('id')

        logger.info(f"рџ“© Telegram: {text} from {chat_id}")

        if _telegram_bot and hasattr(_telegram_bot, 'process_command'):
            # РћР±СЂР°Р±Р°С‚С‹РІР°РµРј РєРѕРјР°РЅРґСѓ РІ РѕС‚РґРµР»СЊРЅРѕРј РїРѕС‚РѕРєРµ
            import threading
            thread = threading.Thread(
                target=_telegram_bot.process_command,
                args=(text, chat_id)
            )
            thread.daemon = True
            thread.start()

        return "ok", 200
    except Exception as e:
        logger.error(f"Webhook error: {e}")
        return "ok", 200


@app.route('/status')
def status():
    return jsonify({
        "service": "web",
        "telegram_bot": _telegram_bot is not None,
        "timestamp": datetime.now().isoformat()
    }), 200


if __name__ == "__main__":
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port, debug=False, threaded=False)