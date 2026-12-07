# -*- coding: utf-8 -*-
"""Перехват клавиатуры: буфер слова, детект неправильной раскладки, автозамена.

Важно: библиотека keyboard сообщает имя физической клавиши (латиницу),
а не реально напечатанный символ. Поэтому символ определяем сами через
WinAPI ToUnicodeEx с раскладкой активного окна — иначе русский текст
вообще не распознавался бы как русский.
"""

import ctypes
import time
import winsound

import keyboard
import pyperclip

from layout import flip, SYMBOL_LETTERS
from detector import suggest_correction, MODE_BOTH

# Разделители, завершающие слово
SEPARATOR_KEYS = {'space', 'enter', 'tab'}
MANUAL_HOTKEY = 'f8'

SOUND_ON_REPLACE = True   # звуковой сигнал при автозамене
BACKSPACE_DELAY = 0.008   # пауза между стираниями символов

# Модификаторы, которые НЕ сбрасывают буфер слова
_IGNORED_KEYS = {'shift', 'right shift', 'left shift', 'caps lock',
                 'ctrl', 'right ctrl', 'left ctrl', 'alt', 'right alt',
                 'left alt'}

_user32 = ctypes.windll.user32
MAPVK_VSC_TO_VK = 1


def _resolve_char(scan_code: int):
    """Реальный напечатанный символ с учётом раскладки активного окна."""
    try:
        hwnd = _user32.GetForegroundWindow()
        thread_id = _user32.GetWindowThreadProcessId(hwnd, None)
        layout = _user32.GetKeyboardLayout(thread_id)
        vk = _user32.MapVirtualKeyExW(scan_code, MAPVK_VSC_TO_VK, layout)
        if not vk:
            return None

        state = (ctypes.c_ubyte * 256)()
        state[vk] = 0x80
        if keyboard.is_pressed('shift'):
            state[0x10] = 0x80
        if _user32.GetKeyState(0x14) & 1:  # Caps Lock
            state[0x14] = 1

        buf = ctypes.create_unicode_buffer(4)
        n = _user32.ToUnicodeEx(vk, scan_code, state, buf, 4, 0, layout)
        if n == 1:
            return buf.value
    except Exception:
        pass
    return None


class TypingMonitor:
    def __init__(self):
        self.buffer = []          # символы текущего набираемого слова
        self.last_word = None     # последнее завершённое слово
        self.trailing = 0         # разделители, набранные после last_word
        self.post_chars = 0       # буквы, набранные после завершения last_word
        self._last_separator = None  # разделитель после last_word (для отката)
        self.mode = MODE_BOTH     # направление конвертации (меняется из трея)
        self.enabled = True
        self._suppress = False    # игнорировать собственные нажатия при замене

    def start(self):
        keyboard.hook(self._on_event)
        keyboard.add_hotkey(MANUAL_HOTKEY, self.manual_convert)

    # ---------------- перехват ----------------

    def _on_event(self, event):
        if self._suppress or not self.enabled:
            return
        if event.event_type != 'down':
            return

        name = event.name
        if name is None:
            return

        if name == 'backspace':
            if self.buffer:
                self.buffer.pop()
            if self.last_word is not None:
                self.post_chars += 1
            return

        if name in SEPARATOR_KEYS:
            self._commit_word(separator=name)
            return

        if len(name) > 1:
            # модификаторы игнорируем, остальное сбрасывает контекст
            if name not in _IGNORED_KEYS:
                self.buffer.clear()
                self.last_word = None
            return

        # комбинации с Ctrl/Alt (Ctrl+C и т.п.) — не часть слова
        if keyboard.is_pressed('ctrl') or keyboard.is_pressed('alt'):
            self.buffer.clear()
            self.last_word = None
            return

        # печатная клавиша — выясняем реальный символ
        ch = _resolve_char(event.scan_code)
        if ch is None:
            ch = name

        # символьные клавиши [ ] ; ' ` , . — это русские буквы (х ъ ж э ё б ю)
        # при печати в неправильной раскладке, считаем их частью слова
        if ch.isalpha() or ch in SYMBOL_LETTERS:
            self.buffer.append(ch)
            if self.last_word is not None:
                self.post_chars += 1
        else:
            # цифры и остальная пунктуация завершают слово
            self._commit_word(separator=ch)

    def _commit_word(self, separator=None):
        word = ''.join(self.buffer)
        self.buffer.clear()
        if not word:
            return

        correction = suggest_correction(word, self.mode)
        if correction:
            self._auto_replace(word, correction, separator)
        else:
            self.last_word = word
            self.trailing = 1 if separator else 0
            self._last_separator = separator
            self.post_chars = 0

    # ---------------- замена ----------------

    def _auto_replace(self, word, correction, separator):
        self._suppress = True
        try:
            time.sleep(0.05)
            # стираем слово + разделитель, который уже успел напечататься
            for _ in range(len(word) + (1 if separator else 0)):
                keyboard.send('backspace')
                time.sleep(BACKSPACE_DELAY)
            time.sleep(0.03)
            self._paste(correction)
            time.sleep(0.05)
            # возвращаем разделитель
            if separator in SEPARATOR_KEYS:
                keyboard.send(separator)
            elif separator:
                keyboard.write(separator)
            if SOUND_ON_REPLACE:
                winsound.Beep(1200, 60)
        finally:
            self._suppress = False

        # запоминаем результат, чтобы F8 мог откатить ошибочную замену
        self.last_word = correction
        self.trailing = 1 if separator else 0
        self._last_separator = separator
        self.post_chars = 0

    def manual_convert(self):
        """F8: конвертировать текущее/последнее слово (в т.ч. откат автозамены)."""
        if self._suppress or not self.enabled:
            return
        if self.buffer:
            word = ''.join(self.buffer)
            self._suppress = True
            try:
                for _ in range(len(word)):
                    keyboard.send('backspace')
                    time.sleep(BACKSPACE_DELAY)
                time.sleep(0.03)
                self._paste(flip(word))
            finally:
                self._suppress = False
            self.buffer.clear()
            self.last_word = None
        elif self.last_word is not None and self.post_chars == 0:
            word = self.last_word
            self._suppress = True
            try:
                for _ in range(len(word) + self.trailing):
                    keyboard.send('backspace')
                    time.sleep(BACKSPACE_DELAY)
                time.sleep(0.03)
                self._paste(flip(word))
                time.sleep(0.05)
                sep = self._last_separator
                if sep in SEPARATOR_KEYS:
                    keyboard.send(sep)
                elif sep:
                    keyboard.write(sep)
            finally:
                self._suppress = False
            self.last_word = None

    @staticmethod
    def _paste(text):
        old_clip = None
        try:
            old_clip = pyperclip.paste()
        except Exception:
            pass
        pyperclip.copy(text)
        time.sleep(0.05)
        keyboard.send('ctrl+v')
        time.sleep(0.15)
        if old_clip is not None:
            try:
                pyperclip.copy(old_clip)
            except Exception:
                pass
