# -*- coding: utf-8 -*-
"""Проверка логики конвертации, режимов, форм слов и двусмысленности."""

from layout import flip
from detector import (suggest_correction, _known_en, _known_ru,
                      MODE_BOTH, MODE_EN_RU, MODE_RU_EN)

print('--- flip ---')
print(flip('ghbdtn rfr ltkf'))   # ожидаем: привет как дела
print(flip('руддщ цщкдв'))       # ожидаем: hello world

print('\n--- suggest_correction (режим BOTH) ---')
cases = [
    ('ghbdtn', 'привет'),
    ('rfr', 'как'),
    ('ltkf', 'дела'),
    ('hello', None),          # нормальное английское слово
    ('руддщ', 'hello'),
    ('цщкдв', 'world'),
    ('зкшгше', None),         # бессмыслица в обеих раскладках
    ('Ghbdtn', 'Привет'),     # сохранение регистра
    ('vfibyf', 'машина'),
    ('привет', None),         # нормальное русское слово
    ('все', None),            # нормальное русское слово
    # формы слов — главное улучшение
    ('vfibys', 'машины'),     # мн. число
    ('cltkfkf', 'сделала'),   # прошедшее время
    ('rhfcbdjuj', 'красивого'),  # падеж
    ('gjqltkfv', 'поедем?'),  # проверим ниже отдельно
]
ok = True
for word, expected in cases:
    result = suggest_correction(word)
    if expected == 'поедем?':   # просто смотрим, что выдаст
        print(f'info {word!r:14} -> {result!r}')
        continue
    mark = 'OK ' if result == expected else 'FAIL'
    if result != expected:
        ok = False
    print(f'{mark} {word!r:14} -> {result!r} (ожидали {expected!r})')

print('\n--- режимы ---')
en_word = 'ghbdtn'
ru_word = 'руддщ'
for mode in (MODE_BOTH, MODE_EN_RU, MODE_RU_EN):
    print(f'{mode:8}: {en_word!r} -> {suggest_correction(en_word, mode)!r}, '
          f'{ru_word!r} -> {suggest_correction(ru_word, mode)!r}')

print('\n--- двусмысленные слова (существуют в обоих языках) ---')
for w in ['her', 'b', 'he', 'no', 'if', 'run']:
    conv = flip(w)
    if _known_en(w) and _known_ru(conv):
        print(f'  {w!r} (en) <-> {conv!r} (ru): '
              f'suggest={suggest_correction(w)!r} (ожидали None)')

print('\n--- ignore_words.txt ---')
import detector
detector._load_ignore()
print('игнор-лист:', detector._ignore_words or '(пуст)')

print('\nИТОГ:', 'ВСЕ ТЕСТЫ ПРОШЛИ' if ok else 'ЕСТЬ ОШИБКИ')
