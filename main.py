# -*- coding: utf-8 -*-
"""JeakmaneSwap — автозамена текста, набранного в неправильной раскладке.

Обычно запускается через JeakmaneSwap.vbs (без окна консоли)
или автозапуском с Windows (галочка в меню трея).
Выход:   иконка в трее -> Выход
F8:      откатить ошибочную автозамену / конвертировать последнее слово вручную
"""

import ctypes
import os
import sys
import threading

# Под pythonw.exe нет консоли — глушим вывод, чтобы print не падал
if sys.stdout is None:
    sys.stdout = open(os.devnull, 'w', encoding='utf-8')
if sys.stderr is None:
    sys.stderr = open(os.devnull, 'w', encoding='utf-8')

MUTEX_NAME = 'JeakmaneSwapSingleInstance'


def already_running() -> bool:
    """Защита от запуска второй копии (иначе клавиши перехватятся дважды)."""
    ctypes.windll.kernel32.CreateMutexW(None, False, MUTEX_NAME)
    return ctypes.windll.kernel32.GetLastError() == 183  # ERROR_ALREADY_EXISTS


def main():
    if already_running():
        return

    print('Загрузка словарей...')
    from monitor import TypingMonitor
    from tray import run_tray

    monitor = TypingMonitor()
    monitor.start()
    run_tray(monitor)
    print('JeakmaneSwap запущен.')
    threading.Event().wait()  # держим главный поток живым


if __name__ == '__main__':
    main()
