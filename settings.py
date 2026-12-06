# -*- coding: utf-8 -*-
"""Сохранение настроек JeakmaneSwap в settings.json."""

import json
import os

SETTINGS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             'settings.json')

DEFAULTS = {
    'language': 'ru',
}


def load() -> dict:
    try:
        with open(SETTINGS_FILE, encoding='utf-8') as f:
            data = json.load(f)
        if isinstance(data, dict):
            return {**DEFAULTS, **data}
    except (OSError, json.JSONDecodeError):
        pass
    return dict(DEFAULTS)


def save(settings: dict):
    try:
        with open(SETTINGS_FILE, 'w', encoding='utf-8') as f:
            json.dump(settings, f, ensure_ascii=False, indent=2)
    except OSError:
        pass
