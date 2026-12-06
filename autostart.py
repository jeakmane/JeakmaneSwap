# -*- coding: utf-8 -*-
"""Автозапуск JeakmaneSwap с Windows через реестр (HKCU\\...\\Run)."""

import os
import sys
import winreg

APP_NAME = 'JeakmaneSwap'
LEGACY_NAMES = ('LayoutFixer', 'SmartLayout')  # старые записи — подчищаем
RUN_KEY = r'Software\Microsoft\Windows\CurrentVersion\Run'


def _command() -> str:
    if getattr(sys, 'frozen', False):
        # собранный exe — запускаем его самого
        return f'"{sys.executable}"'
    pythonw = os.path.join(os.path.dirname(sys.executable), 'pythonw.exe')
    if not os.path.exists(pythonw):
        pythonw = sys.executable
    main_py = os.path.abspath(os.path.join(os.path.dirname(__file__), 'main.py'))
    return f'"{pythonw}" "{main_py}"'


def is_enabled() -> bool:
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            for name in (APP_NAME,) + LEGACY_NAMES:
                try:
                    winreg.QueryValueEx(key, name)
                    return True
                except FileNotFoundError:
                    continue
    except FileNotFoundError:
        pass
    return False


def set_enabled(enabled: bool):
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0,
                        winreg.KEY_SET_VALUE) as key:
        # убираем старые записи, если остались от прошлых названий
        for name in LEGACY_NAMES:
            try:
                winreg.DeleteValue(key, name)
            except FileNotFoundError:
                pass
        if enabled:
            winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, _command())
        else:
            try:
                winreg.DeleteValue(key, APP_NAME)
            except FileNotFoundError:
                pass
