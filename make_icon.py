# -*- coding: utf-8 -*-
"""Генератор иконки JeakmaneSwap -> jeakmaneswap.ico.

Запуск: python make_icon.py
Цвета и буквы можно поменять ниже и перегенерировать.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 512          # размер холста (рендерим с запасом, потом уменьшаем)
RADIUS = 110     # скругление углов
COLOR_TOP = (37, 99, 235)     # синий
COLOR_BOTTOM = (139, 92, 246) # фиолетовый
LETTER_1 = 'A'   # верхний левый угол
LETTER_2 = 'Z'   # нижний правый угол

ICO_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'jeakmaneswap.ico')


def _load_font(size):
    for name in ('segoeuib.ttf', 'arialbd.ttf', 'arial.ttf'):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def _vertical_gradient(size, top, bottom):
    grad = Image.new('RGB', (size, size))
    d = ImageDraw.Draw(grad)
    for y in range(size):
        t = y / (size - 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (size, y)], fill=color)
    return grad


def _arrow(d, x1, y1, x2, y2, width, color):
    """Линия со стрелками на обоих концах (символ смены раскладки)."""
    d.line([(x1, y1), (x2, y2)], fill=color, width=width)
    angle = math.atan2(y2 - y1, x2 - x1)
    head = width * 2.6
    spread = math.radians(28)
    for px, py, a in ((x2, y2, angle), (x1, y1, angle + math.pi)):
        for sign in (1, -1):
            ha = a + math.pi + sign * spread
            d.line([(px, py),
                    (px + head * math.cos(ha), py + head * math.sin(ha))],
                   fill=color, width=width)


def main():
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))

    # фон: вертикальный градиент в скруглённом квадрате
    mask = Image.new('L', (S, S), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([8, 8, S - 8, S - 8], radius=RADIUS, fill=255)
    img.paste(_vertical_gradient(S, COLOR_TOP, COLOR_BOTTOM), (0, 0), mask)

    d = ImageDraw.Draw(img)
    font = _load_font(210)

    # буквы по диагонали
    d.text((70, 60), LETTER_1, font=font, fill=(255, 255, 255, 255))
    d.text((278, 228), LETTER_2, font=font, fill=(255, 255, 255, 255))

    # двусторонняя стрелка по другой диагонали
    _arrow(d, 100, 400, 412, 100, 20, (255, 255, 255, 235))

    img = img.resize((256, 256), Image.LANCZOS)
    img.save(ICO_PATH,
             sizes=[(16, 16), (24, 24), (32, 32), (48, 48),
                    (64, 64), (128, 128), (256, 256)])
    print('Иконка сохранена:', ICO_PATH)


if __name__ == '__main__':
    main()
