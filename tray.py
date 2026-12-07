# -*- coding: utf-8 -*-
"""Иконка JeakmaneSwap в системном трее.

Пауза, режим конвертации, выбор языка интерфейса (RU/EN), автозапуск, выход.
Язык сохраняется в settings.json; при смене меню перестраивается на лету.
"""

import os
import shutil
import threading

import pystray
from PIL import Image, ImageDraw

import autostart
import settings as app_settings
import sound
from detector import MODE_BOTH, MODE_EN_RU, MODE_RU_EN
from i18n import LANGUAGES, tr
from paths import resource

ICON_FILE = resource('jeakmaneswap.ico')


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

    def toggle_sound(icon, item):
        settings['sound_enabled'] = not settings.get('sound_enabled', True)
        app_settings.save(settings)

    def is_sound_enabled(item):
        return settings.get('sound_enabled', True)

    def choose_sound(icon, item):
        # диалог выбора файла — tkinter создаём и уничтожаем внутри колбэка
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        root.attributes('-topmost', True)
        path = filedialog.askopenfilename(
            title=tr(lang(), 'sound_choose'),
            filetypes=[('WAV', '*.wav')],
        )
        root.destroy()
        if not path:
            return
        try:
            dest = sound.custom_sound_path()
            shutil.copyfile(path, dest)
            settings['sound_file'] = dest
            app_settings.save(settings)
            sound.play_replace_sound()  # сразу слышим результат
        except OSError:
            pass

    def set_sound(value):
        def inner(icon, item):
            settings['sound_file'] = value
            app_settings.save(settings)
            sound.play_replace_sound()  # сразу слышим выбранный вариант
        return inner

    def is_sound(value):
        return lambda item: settings.get('sound_file', '') == value

    def reset_sound(icon, item):
        settings['sound_file'] = ''
        app_settings.save(settings)

    def has_custom_sound(item):
        f = settings.get('sound_file', '')
        return bool(f) and not f.startswith(sound.BUILTIN_PREFIX)

    def sound_menu_items(l):
        items = [
            pystray.MenuItem(tr(l, 'sound_enabled'), toggle_sound,
                             checked=is_sound_enabled),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem(tr(l, 'sound_default'), set_sound(''),
                             checked=is_sound(''), radio=True),
        ]
        for name in sound.builtin_sounds():
            title = os.path.splitext(name)[0]
            items.append(pystray.MenuItem(
                title, set_sound(sound.BUILTIN_PREFIX + name),
                checked=is_sound(sound.BUILTIN_PREFIX + name), radio=True))
        items.append(pystray.MenuItem(tr(l, 'sound_choose'), choose_sound))
        items.append(pystray.MenuItem(tr(l, 'sound_reset'), reset_sound,
                                      enabled=has_custom_sound))
        return items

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
            pystray.MenuItem(tr(l, 'sound'),
                             pystray.Menu(*sound_menu_items(l))),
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
