# -*- coding: utf-8 -*-
"""Строки интерфейса JeakmaneSwap на двух языках."""

STRINGS = {
    'ru': {
        'pause': 'Приостановить',
        'mode': 'Режим',
        'mode_both': 'Обе стороны',
        'mode_en_ru': 'Только EN → RU',
        'mode_ru_en': 'Только RU → EN',
        'autostart': 'Запускать с Windows',
        'language': 'Язык / Language',
        'quit': 'Выход',
        'tooltip': 'JeakmaneSwap (F8 — откат/конвертация)',
    },
    'en': {
        'pause': 'Pause',
        'mode': 'Mode',
        'mode_both': 'Both directions',
        'mode_en_ru': 'EN → RU only',
        'mode_ru_en': 'RU → EN only',
        'autostart': 'Launch with Windows',
        'language': 'Language / Язык',
        'quit': 'Exit',
        'tooltip': 'JeakmaneSwap (F8 — undo/convert)',
    },
}

LANGUAGES = ('ru', 'en')


def tr(lang: str, key: str) -> str:
    return STRINGS.get(lang, STRINGS['ru'])[key]
