# -*- coding: utf-8 -*-
"""Иконка JeakmaneSwap в системном трее: пауза, режим, автозапуск, выход."""

import os
import threading

import pystray
from PIL import Image, ImageDraw

import autostart
from detector import MODE_BOTH, MODE_EN_RU, MODE_RU_EN

ICON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'jeakmaneswap.ico')


def _load_icon() -> Image.Image:
    if os.path.exists(ICON_FILE):
        return Image.open(ICON_FILE)
    # запасной вариант, если .ico потеряли
    img = Image.new('RGB', (64, 64), (37, 99, 235))
    d = ImageDraw.Draw(img)
    d.text((18, 22), 'J', fill='white')
    return img


def run_tray(monitor):
    def toggle_pause(icon, item):
        monitor.enabled = not monitor.enabled

    def is_paused(item):
        return not monitor.enabled

    def toggle_autostart(icon, item):
        autostart.set_enabled(not autostart.is_enabled())

    def is_autostart(item):
        return autostart.is_enabled()

    def set_mode(mode):
        def inner(icon, item):
            monitor.mode = mode
        return inner

    def is_mode(mode):
        return lambda item: monitor.mode == mode

    def quit_app(icon, item):
        icon.stop()
        os._exit(0)

    menu = pystray.Menu(
        pystray.MenuItem('Приостановить', toggle_pause, checked=is_paused),
        pystray.MenuItem('Режим', pystray.Menu(
            pystray.MenuItem('Обе стороны', set_mode(MODE_BOTH),
                             checked=is_mode(MODE_BOTH), radio=True),
            pystray.MenuItem('Только EN → RU', set_mode(MODE_EN_RU),
                             checked=is_mode(MODE_EN_RU), radio=True),
            pystray.MenuItem('Только RU → EN', set_mode(MODE_RU_EN),
                             checked=is_mode(MODE_RU_EN), radio=True),
        )),
        pystray.MenuItem('Запускать с Windows', toggle_autostart,
                         checked=is_autostart),
        pystray.MenuItem('Выход', quit_app),
    )
    icon = pystray.Icon('jeakmaneswap', _load_icon(),
                        'JeakmaneSwap (F8 — откат/конвертация)', menu)
    threading.Thread(target=icon.run, daemon=True).start()
