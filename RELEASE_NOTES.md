# Pokémon X/Y Rusifikator

[Русский](#русский) · [English](#english)

## Русский

### v1.0.0-beta.1 — 23 декабря 2026 г.

Русская локализация Pokémon X и Pokémon Y v1.5. В отдельных ZIP-пакетах для каждой игры находятся полностью проверенные файлы RomFS. Установка выполняется через LayeredFS.

- Завершена языковая вычитка 35 214 записей, включая 29 521 запись перевода и 5 693 намеренно сохранённые записи. Исправлено 20 258 записей, проверены названия всех 721 вида покемонов и 6 192 записи терминологии.
- Локализованы диалоги, интерфейс, описания, боевые сообщения и выбранные графические элементы. Поддерживаются кириллица с Ё/ё, русские имена и клички, алфавитная клавиатура и ЙЦУКЕН.
- Исправлен указатель уровня Ур. в списках покемонов, включая команду, сумку и другие экраны с общим цифровым шрифтом. Пользователь подтвердил исправление в обеих играх, включая 20 целевых регрессионных проверок (BUG-001 закрыта).
- Проверка охватила 36 451 достижимый вариант текста. Независимая сборка воспроизвела хеши 36 архивов канонической сборки. Побайтово совпадавший с оригиналом `a/0/0/5` исключён из каждого ZIP. В финальных пакетах по 17 изменённых файлов RomFS. Проверены все 34 хеша, структура и целостность ZIP после распаковки.
- Пользователь подтвердил все 16 целевых проверок финальной сборки в X/Y v1.5, включая запуск, команду и сумку, смену покемонов в бою, боевой интерфейс, сведения о покемонах и ПК, имена, числа, графику и сохранение прогресса. Две ранние выборочные проверки и 20 проверок исправления уровня учитываются отдельно.

| Пакет | Title ID | Размер ZIP |
|---|---|---:|
| `Pokemon-X-Rusifikator.zip` | `0004000000055D00` | 27,41 МиБ |
| `Pokemon-Y-Rusifikator.zip` | `0004000000055E00` | 27,41 МиБ |

Каждый ZIP содержит 17 архивов, занимает 28 741 972 байта и после распаковки — 113 424 348 байт (108,17 МиБ).

```text
f197519039f98912815fb2ff60da5a2e16bcb4ac237d6610f033ad893dfa8f6b  Pokemon-X-Rusifikator.zip
18ecdb2d060dd4709db8732cca172554b8b90d7112cf4a1bd6c99b4dc78e0a77  Pokemon-Y-Rusifikator.zip
```

ZIP-пакеты и `SHA256SUMS` находятся в разделе файлов выпуска v1.0.0-beta.1 (Releases). [Установка и удаление](README.md#русский).

Проверенная конфигурация — X/Y v1.5 в AzaharPlus `63fe7bb` на Solus 4.9 Serenity (Linux). Установка в Azahar и AzaharPlus на Windows описана в README, однако игровые проверки на этих платформах, в других сборках и на Nintendo 3DS ещё не проводились. Сохранения и существующие клички сохраняются, русская локализация использует исходный английский языковой ID. При обновлении с предыдущей 18-файловой сборки закройте эмулятор или выключите консоль и переместите её старый `romfs/a/0/0/5` в резервную папку за пределами каталога модов.

В сборках сохранены английский алфавитный поиск, индивидуальные имена из сохранений, необходимые международные обозначения и намеренно оставленная японская речь в расследовании Лукера. Достижимость предположительно устаревших японских строк и видимость японской строки титров пока не проверены. Итоговый аудит содержит 368 предупреждений, в том числе 47 проверок расположения текста. Ещё 86 записей требуют проверки редких символов в интерфейсе. В журнале остаётся 392 неподтверждённых результата игровых проверок для двух версий. Полное игровое покрытие пока не подтверждено.

Оригинальный код проекта — [WTFPL v2](LICENSE). Неофициальный фанатский перевод. Права на оригинальные игры и ресурсы принадлежат их правообладателям.

---

## English

### v1.0.0-beta.1 — December 23, 2026

Russian localization of Pokémon X and Pokémon Y v1.5. Separate ZIP packages for each game contain the fully validated RomFS files. Installation uses LayeredFS.

- Completed linguistic review of 35,214 entries, including 29,521 translated records and 5,693 intentionally preserved records. Corrected 20,258 entries and verified 721 Pokémon species and 6,192 terminology records.
- Localized dialogue, interfaces, descriptions, battle messages and selected graphical elements. Supports Cyrillic including Ё/ё, Russian names and nicknames, alphabetical keyboard and ЙЦУКЕН keyboard.
- Fixed the Ур. level indicator in Pokémon lists including party, Bag and other screens using the shared numeric font. The user confirmed the correction in both games, including 20 targeted regression checks (BUG-001 closed).
- Validated all 36,451 reachable text assignments. Independent assembly reproduced the hashes of 36 canonical archives. The byte-identical original archive `a/0/0/5` was omitted from each ZIP. The final packages contain 17 changed RomFS files each. All 34 hashes, directory structures and ZIP integrity were verified after extraction.
- The user confirmed all 16 targeted checks of the final build in X/Y v1.5, including startup, party and Bag selection, battle switching, battle UI, Pokémon summaries and PC storage, names, numbers, graphics and save persistence. Two earlier sampled checks and 20 level-fix checks are recorded separately.

| Package | Title ID | ZIP size |
|---|---|---:|
| `Pokemon-X-Rusifikator.zip` | `0004000000055D00` | 27.41 MiB |
| `Pokemon-Y-Rusifikator.zip` | `0004000000055E00` | 27.41 MiB |

Each ZIP contains 17 archives, is 28,741,972 bytes and takes 113,424,348 bytes (108.17 MiB) after extraction.

```text
f197519039f98912815fb2ff60da5a2e16bcb4ac237d6610f033ad893dfa8f6b  Pokemon-X-Rusifikator.zip
18ecdb2d060dd4709db8732cca172554b8b90d7112cf4a1bd6c99b4dc78e0a77  Pokemon-Y-Rusifikator.zip
```

The ZIP packages and `SHA256SUMS` are provided as v1.0.0-beta.1 release assets (Releases). [Installation and uninstallation](README.md#english).

Tested configuration is X/Y v1.5 in AzaharPlus `63fe7bb` on Solus 4.9 Serenity (Linux). The README describes installation in Azahar and AzaharPlus on Windows, although gameplay testing on these platforms, other builds and Nintendo 3DS is pending. Saves and existing nicknames are preserved, and the Russian localization uses the original English language ID. When upgrading from the preceding 18-file build, close the emulator or turn off the console and move its old `romfs/a/0/0/5` to a backup directory outside the mod folder.

The builds retain English alphabetical searching, individual names saved in the game, necessary international identifiers and intentional Japanese speech in the Looker investigation. Reachability of apparent legacy Japanese strings and visibility of the Japanese credit entry remain unverified. The final audit contains 368 flagged records, including 47 layout checks. A further 86 entries require rare-glyph verification in their interfaces. The tracker retains 392 unconfirmed title-specific gameplay observations. Full gameplay coverage remains unverified.

Original project code uses [WTFPL v2](LICENSE). This is an unofficial fan translation. Rights to the original games and resources belong to their respective owners.
