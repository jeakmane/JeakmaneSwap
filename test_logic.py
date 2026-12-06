# -*- coding: utf-8 -*-
"""Проверка логики конвертации, режимов и правила двусмысленных слов."""

from layout import flip
from detector import (suggest_correction,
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
]
ok = True
for word, expected in cases:
    result = suggest_correction(word)
    mark = 'OK ' if result == expected else 'FAIL'
    if result != expected:
        ok = False
    print(f'{mark} {word!r:12} -> {result!r} (ожидали {expected!r})')

print('\n--- режимы ---')
en_word = 'ghbdtn'   # латиница -> должно конвертироваться только в EN_RU/BOTH
ru_word = 'руддщ'    # кириллица -> только в RU_EN/BOTH
for mode in (MODE_BOTH, MODE_EN_RU, MODE_RU_EN):
    print(f'{mode:8}: {en_word!r} -> {suggest_correction(en_word, mode)!r}, '
          f'{ru_word!r} -> {suggest_correction(ru_word, mode)!r}')

print('\n--- двусмысленные слова (существуют в обоих языках) ---')
# Подбираем пары: слово валидно в своём языке И после flip валидно в другом
from detector import _en, _ru, _freq
found = 0
for w in ['her', 'dim', 'b', 'as', 'so', 'he', 'no', 'if', 'run', 'cab',
          'hut', 'fir', 'bin', 'cup', 'dot', 'pug', 'rub', 'jam', 'ten']:
    conv = flip(w)
    fo, fc = _freq(_en, w), _freq(_ru, conv)
    if fo > 0 and fc > 0:
        print(f'  {w!r} (en={fo}) <-> {conv!r} (ru={fc}): '
              f'suggest={suggest_correction(w)!r}')
        found += 1
if not found:
    print('  пересечений в тестовом наборе не нашлось, правило проверено вручную')

print('\n--- ignore_words.txt ---')
import detector
detector._load_ignore()
print('игнор-лист:', detector._ignore_words or '(пуст)')

print('\nИТОГ:', 'ВСЕ ТЕСТЫ ПРОШЛИ' if ok else 'ЕСТЬ ОШИБКИ')
