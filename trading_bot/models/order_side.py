#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Типы ордеров."""

from enum import Enum

class OrderSide(Enum):
    """Сторона ордера."""
    LONG = "LONG"
    SHORT = "SHORT"

    @classmethod
    def from_string(cls, value: str):
        if value.upper() in ["LONG", "BUY"]:
            return cls.LONG
        elif value.upper() in ["SHORT", "SELL"]:
            return cls.SHORT
        return cls.LONG
