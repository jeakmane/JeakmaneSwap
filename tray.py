# -*- coding: utf-8 -*-
"""Иконка JeakmaneSwap в системном трее.

Пауза, режим конвертации, выбор языка интерфейса (RU/EN), автозапуск, выход.
Язык сохраняется в settings.json; при смене меню перестраивается на лету.
"""

import os
import threading

import pystray
from PIL import Image, ImageDraw

import autostart
import settings as app_settings
from detector import MODE_BOTH, MODE_EN_RU, MODE_RU_EN
from i18n import LANGUAGES, tr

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
    settings = app_settings.load()

    def lang():
        return settings['language']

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

    def set_language(language):
        def inner(icon, item):
            settings['language'] = language
            app_settings.save(settings)
            icon.title = tr(language, 'tooltip')
            icon.menu = build_menu()
            icon.update_menu()
        return inner

    def is_language(language):
        return lambda item: lang() == language

    def quit_app(icon, item):
        icon.stop()
        os._exit(0)

    def build_menu() -> pystray.Menu:
        l = lang()
        return pystray.Menu(
            pystray.MenuItem(tr(l, 'pause'), toggle_pause, checked=is_paused),
            pystray.MenuItem(tr(l, 'mode'), pystray.Menu(
                pystray.MenuItem(tr(l, 'mode_both'), set_mode(MODE_BOTH),
                                 checked=is_mode(MODE_BOTH), radio=True),
                pystray.MenuItem(tr(l, 'mode_en_ru'), set_mode(MODE_EN_RU),
                                 checked=is_mode(MODE_EN_RU), radio=True),
                pystray.MenuItem(tr(l, 'mode_ru_en'), set_mode(MODE_RU_EN),
                                 checked=is_mode(MODE_RU_EN), radio=True),
            )),
            pystray.MenuItem(tr(l, 'language'), pystray.Menu(
                pystray.MenuItem('Русский', set_language('ru'),
                                 checked=is_language('ru'), radio=True),
                pystray.MenuItem('English', set_language('en'),
                                 checked=is_language('en'), radio=True),
            )),
            pystray.MenuItem(tr(l, 'autostart'), toggle_autostart,
                             checked=is_autostart),
            pystray.MenuItem(tr(l, 'quit'), quit_app),
        )

    icon = pystray.Icon('jeakmaneswap', _load_icon(),
                        tr(lang(), 'tooltip'), build_menu())
    threading.Thread(target=icon.run, daemon=True).start()
