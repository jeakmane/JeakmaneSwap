# -*- coding: utf-8 -*-
"""Определение того, что слово набрано в неправильной раскладке.

Русский язык — через морфологический анализатор pymorphy3: понимает
все формы слов (падежи, числа, времена), а не только словарные формы.
Английский — через частотный словарь pyspellchecker.

Логика: если набранное слово — бессмыслица в своём языке,
а после конвертации раскладки становится осмысленным словом другого —
предлагаем замену.

Если слово существует в ОБОИХ языках, замену НЕ делаем:
нельзя угадать, что имел в виду пользователь.
Слова из ignore_words.txt никогда не конвертируются.
"""

import os

from pymorphy3 import MorphAnalyzer
from spellchecker import SpellChecker

from layout import (flip, flip_keep_punct, is_latin, is_cyrillic,
                    match_case, PUNCT_KEYS)
from paths import app_dir

_en = SpellChecker(language='en')
_morph = MorphAnalyzer()

MIN_WORD_LEN = 2

# Режимы работы
MODE_BOTH = 'both'
MODE_EN_RU = 'en_ru'
MODE_RU_EN = 'ru_en'

IGNORE_FILE = os.path.join(app_dir(), 'ignore_words.txt')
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


def _known_en(word: str) -> bool:
    return _en.word_frequency.dictionary.get(word.lower(), 0) > 0


# Порог частоты для «защиты» английского слова от замены.
# Шум в словаре (опечатки, редкие аббревиатуры вроде yt/hf) имеет счётчик ~50,
# настоящие слова — тысячи и выше
EN_AMBIGUITY_THRESHOLD = 200


def _known_en_strong(word: str) -> bool:
    return _en.word_frequency.dictionary.get(word.lower(), 0) > EN_AMBIGUITY_THRESHOLD


def _known_ru(word: str) -> bool:
    return _morph.word_is_known(word.lower())


def _try_candidates(word, known, alphabet_ok):
    """Пробует две конвертации: знаки ,. как буквы (б/ю) и как пунктуация.

    known — функция проверки слова в целевом языке,
    alphabet_ok — функция проверки алфавита целевого языка.
    Возвращает лучший вариант или None.
    """
    for converted in (flip(word), flip_keep_punct(word)):
        core = converted.strip(PUNCT_KEYS)
        if core and alphabet_ok(core) and known(core):
            return converted
    return None


def suggest_correction(word: str, mode: str = MODE_BOTH):
    """Возвращает исправленный вариант слова или None."""
    if len(word.strip(PUNCT_KEYS)) < MIN_WORD_LEN:
        return None

    _load_ignore()
    if word.lower() in _ignore_words:
        return None

    if is_latin(word) and mode in (MODE_BOTH, MODE_EN_RU):
        # слово частотное в английском — неоднозначно, не трогаем
        if _known_en_strong(word.strip(PUNCT_KEYS)):
            return None
        converted = _try_candidates(word, _known_ru, is_cyrillic)
        if converted:
            return match_case(word, converted)

    elif is_cyrillic(word) and mode in (MODE_BOTH, MODE_RU_EN):
        if _known_ru(word.strip(PUNCT_KEYS)):
            return None
        converted = _try_candidates(word, _known_en, is_latin)
        if converted:
            return match_case(word, converted)

    return None
