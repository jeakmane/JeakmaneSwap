# -*- coding: utf-8 -*-
"""Пути для двух режимов: обычный скрипт и собранный PyInstaller exe."""

import os
import sys


def app_dir() -> str:
    """Каталог пользовательских файлов (settings.json, ignore_words.txt).

    Рядом с exe в собранном виде, рядом со скриптами — в обычном.
    """
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def resource(name: str) -> str:
    """Путь к ресурсу, вшитому в exe (иконка), или к файлу рядом со скриптом."""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)
