# -*- coding: utf-8 -*-
"""Звуковое оповещение о замене слова.

Стандартный сигнал — короткий бип. Пользователь может выключить звук
или выбрать свой .wav (копируется рядом с программой как custom_sound.wav).
"""

import os
import winsound

import settings as app_settings
from paths import app_dir

DEFAULT_FREQ = 1200
DEFAULT_DURATION_MS = 60


def custom_sound_path() -> str:
    return os.path.join(app_dir(), 'custom_sound.wav')


def play_replace_sound():
    s = app_settings.load()
    if not s.get('sound_enabled', True):
        return

    custom = s.get('sound_file', '')
    if custom and os.path.exists(custom):
        try:
            winsound.PlaySound(custom,
                               winsound.SND_FILENAME | winsound.SND_ASYNC)
            return
        except (OSError, RuntimeError):
            pass  # битый файл — играем стандартный бип

    winsound.Beep(DEFAULT_FREQ, DEFAULT_DURATION_MS)
