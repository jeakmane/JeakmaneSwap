# -*- coding: utf-8 -*-
"""Таблицы соответствия раскладок EN (QWERTY) <-> RU (ЙЦУКЕН) и конвертация."""

_EN_TO_RU = {
    'q': 'й', 'w': 'ц', 'e': 'у', 'r': 'к', 't': 'е', 'y': 'н', 'u': 'г',
    'i': 'ш', 'o': 'щ', 'p': 'з', '[': 'х', ']': 'ъ',
    'a': 'ф', 's': 'ы', 'd': 'в', 'f': 'а', 'g': 'п', 'h': 'р', 'j': 'о',
    'k': 'л', 'l': 'д', ';': 'ж', "'": 'э',
    'z': 'я', 'x': 'ч', 'c': 'с', 'v': 'м', 'b': 'и', 'n': 'т', 'm': 'ь',
    ',': 'б', '.': 'ю', '`': 'ё',
}

# Полная таблица с учётом регистра и shift-символов
EN_TO_RU = {}
for _en, _ru in _EN_TO_RU.items():
    EN_TO_RU[_en] = _ru
    EN_TO_RU[_en.upper()] = _ru.upper()

RU_TO_EN = {}
for _en, _ru in EN_TO_RU.items():
    RU_TO_EN[_ru] = _en


def flip(text: str) -> str:
    """Конвертирует текст из одной раскладки в другую."""
    out = []
    for ch in text:
        if ch in EN_TO_RU:
            out.append(EN_TO_RU[ch])
        elif ch in RU_TO_EN:
            out.append(RU_TO_EN[ch])
        else:
            out.append(ch)
    return ''.join(out)


def is_latin(word: str) -> bool:
    return all('a' <= c.lower() <= 'z' for c in word) and len(word) > 0


def is_cyrillic(word: str) -> bool:
    return all('а' <= c.lower() <= 'я' or c.lower() == 'ё' for c in word) and len(word) > 0


def match_case(source: str, converted: str) -> str:
    """Переносит регистр исходного слова на конвертированное."""
    if source.isupper():
        return converted.upper()
    if source[:1].isupper():
        return converted.capitalize()
    return converted
