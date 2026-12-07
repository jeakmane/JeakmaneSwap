# -*- coding: utf-8 -*-
"""Звуковое оповещение о замене слова.

Варианты звука (настройка sound_file в settings.json):
  ''              — стандартный короткий бип
  'builtin:имя'   — встроенный звук из папки sounds/ (вшивается в exe)
  полный путь     — пользовательский .wav (копируется как custom_sound.wav)
"""

import os
import winsound

import settings as app_settings
from paths import app_dir, resource

DEFAULT_FREQ = 1200
DEFAULT_DURATION_MS = 60

BUILTIN_PREFIX = 'builtin:'


def custom_sound_path() -> str:
    return os.path.join(app_dir(), 'custom_sound.wav')


def builtin_sounds() -> list:
    """Список встроенных звуков (имена файлов из папки sounds/)."""
    try:
        return sorted(f for f in os.listdir(resource('sounds'))
                      if f.lower().endswith('.wav'))
    except OSError:
        return []


def _resolve(path_setting: str) -> str:
    if path_setting.startswith(BUILTIN_PREFIX):
        return resource(os.path.join('sounds', path_setting[len(BUILTIN_PREFIX):]))
    return path_setting


def play_replace_sound():
    s = app_settings.load()
    if not s.get('sound_enabled', True):
        return

    chosen = _resolve(s.get('sound_file', ''))
    if chosen and os.path.exists(chosen):
        try:
            winsound.PlaySound(chosen,
                               winsound.SND_FILENAME | winsound.SND_ASYNC)
            return
        except (OSError, RuntimeError):
            pass  # битый файл — играем стандартный бип

    winsound.Beep(DEFAULT_FREQ, DEFAULT_DURATION_MS)
