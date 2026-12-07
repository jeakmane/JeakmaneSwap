# JeakmaneSwap

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6)
![License](https://img.shields.io/badge/License-MIT-green)

**Автоматическое исправление текста, набранного в неправильной раскладке.**
Напечатали `ghbdtn rfr ltkf` вместо «привет как дела» — программа сама
заменит текст прямо во время набора. Работает в обе стороны: EN → RU и RU → EN.

![Демо](assets/demo.png)

---

## 🇷🇺 Русский

### Возможности

- ⚡ **Автозамена на лету** — без всплывающих окон и подтверждений
- 🔁 **Обе стороны** — EN→RU и RU→EN, с переключением режима из трея
- 🎯 **Умный детектор** — частотные словари двух языков; двусмысленные
  слова (существующие в обоих языках) не трогает
- ↩️ **Откат по F8** — вернуть ошибочную замену или конвертировать слово вручную
- 📝 **Список исключений** — свои слова в `ignore_words.txt` (подхватывается на лету)
- 🪶 **Живёт в трее** — без окна консоли, с автозапуском Windows
- 🔊 **Настраиваемый звук** — сигнал при замене можно выключить,
  выбрать один из встроенных или загрузить свой .wav

### Установка

**Обычный способ (без Python):**
скачайте **`JeakmaneSwap.exe`** из раздела
[Releases](https://github.com/jeakmane/JeakmaneSwap/releases),
положите в любую папку и запустите — ничего больше не нужно.
Windows может показать предупреждение SmartScreen (exe не подписан
сертификатом) — нажмите «Подробнее» → «Выполнить в любом случае».

**Из исходников:**

```
pip install -r requirements.txt
```

### Запуск

Двойной клик по **`JeakmaneSwap.vbs`** — программа стартует молча
и появляется в трее. Для автозапуска: правый клик по иконке →
**«Запускать с Windows»**.

### Меню в трее

| Пункт | Действие |
|---|---|
| Приостановить | Временно выключить автозамену |
| Режим | Обе стороны / только EN→RU / только RU→EN |
| Звук при замене | Вкл/выкл, встроенные звуки, свой .wav |
| Язык / Language | Язык интерфейса меню — Русский / English |
| Запускать с Windows | Автозапуск при входе в систему |
| Выход | Закрыть программу |

### Горячие клавиши

| Клавиша | Действие |
|---|---|
| **F8** | Откатить последнюю автозамену / конвертировать слово вручную |

### Ограничения

- Приложения, запущенные от администратора, не видят перехват клавиш —
  запустите программу тоже от администратора
- Редкие слова могут не распознаваться (ограничение словаря) — для них есть F8
- Работает только при печати «вживую», существующий текст не изменяет

---

## 🇬🇧 English

**Automatic fix for text typed in the wrong keyboard layout.**
Typed `ghbdtn rfr ltkf` instead of «привет как дела»? JeakmaneSwap replaces
it as you type. Works both ways: EN → RU and RU → EN.

### Features

- ⚡ **Instant auto-replace** — no popups, no confirmations
- 🔁 **Both directions** — EN→RU and RU→EN, switchable from the tray
- 🎯 **Smart detection** — frequency dictionaries for both languages;
  ambiguous words (valid in both) are left untouched
- ↩️ **F8 to undo** — revert a wrong replacement or convert manually
- 📝 **Exclusion list** — your own words in `ignore_words.txt` (hot-reloaded)
- 🪶 **Lives in the tray** — no console window, optional Windows autostart
- 🔊 **Customizable sound** — the replacement beep can be disabled,
  swapped for a built-in sound or your own .wav

### Install & run

**Easy way (no Python required):** download **`JeakmaneSwap.exe`** from
[Releases](https://github.com/jeakmane/JeakmaneSwap/releases), put it in any
folder and run it. Windows may show a SmartScreen warning (the exe is not
code-signed) — click "More info" → "Run anyway".

**From source:**

```
pip install -r requirements.txt
```

Double-click **`JeakmaneSwap.vbs`** — the app starts silently in the system
tray. Enable autostart via the tray menu: **"Launch with Windows"**.
The tray menu language can be switched between Russian and English
(**"Language / Язык"** submenu); the choice is saved in `settings.json`.

### Limitations

- Apps running as administrator block key capture — run JeakmaneSwap
  as administrator too
- Rare words may not be recognized (dictionary limits) — use F8
- Only fixes text as you type; existing text is not modified

---

## Лицензия / License

MIT © Ilhan Hulchaev — см. [LICENSE](LICENSE)
