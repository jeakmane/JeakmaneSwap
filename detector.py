# -*- coding: utf-8 -*-
"""Определение того, что слово набрано в неправильной раскладке.

Используются частотные словари pyspellchecker (английский и русский).
Логика: если набранное слово — бессмыслица в своём языке,
а после конвертации раскладки становится словом другого языка —
предлагаем замену.

Если слово существует в ОБОИХ языках (например, «все»/«dct»-подобные
совпадения), замену НЕ делаем: нельзя угадать, что имел в виду пользователь.
Слова из ignore_words.txt никогда не конвертируются.
"""

import os

from spellchecker import SpellChecker

from layout import flip, is_latin, is_cyrillic, match_case

_en = SpellChecker(language='en')
_ru = SpellChecker(language='ru')

MIN_WORD_LEN = 3

# Режимы работы
MODE_BOTH = 'both'
MODE_EN_RU = 'en_ru'
MODE_RU_EN = 'ru_en'

IGNORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           'ignore_words.txt')
_ignore_words = set()
_ignore_mtime = 0.0


def _load_ignore():
    """Перечитывает ignore_words.txt, если файл изменился."""
    global _ignore_mtime, _ignore_words
    try:
        mtime = os.path.getmtime(IGNORE_FILE)
    except OSError:
        return
    if mtime == _ignore_mtime:
        return
    _ignore_mtime = mtime
    words = set()
    with open(IGNORE_FILE, encoding='utf-8') as f:
        for line in f:
            line = line.strip().lower()
            if line and not line.startswith('#'):
                words.add(line)
    _ignore_words = words


def _freq(spell: SpellChecker, word: str) -> float:
    # Сырые счётчики частот из словаря
    return spell.word_frequency.dictionary.get(word.lower(), 0)


def suggest_correction(word: str, mode: str = MODE_BOTH):
    """Возвращает исправленный вариант слова или None."""
    if len(word) < MIN_WORD_LEN:
        return None

    _load_ignore()
    if word.lower() in _ignore_words:
        return None

    if is_latin(word) and mode in (MODE_BOTH, MODE_EN_RU):
        converted = flip(word)
        if not is_cyrillic(converted):
            return None
        f_orig = _freq(_en, word)
        f_conv = _freq(_ru, converted)
        if f_conv <= 0:
            return None
        if f_orig > 0:
            return None  # слово существует и в английском — неоднозначно
        return match_case(word, converted)

    if is_cyrillic(word) and mode in (MODE_BOTH, MODE_RU_EN):
        converted = flip(word)
        if not is_latin(converted):
            return None
        f_orig = _freq(_ru, word)
        f_conv = _freq(_en, converted)
        if f_conv <= 0:
            return None
        if f_orig > 0:
            return None  # слово существует и в русском — неоднозначно
        return match_case(word, converted)

    return None
