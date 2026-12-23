# Pokémon X/Y Rusifikator

[Русский](#русский) · [English](#english)

## Русский

Неофициальная русская локализация Pokémon X и Pokémon Y для Nintendo 3DS. Версия русификатора — **v1.0.0-beta.1**. Русификатор устанавливается как набор файлов LayeredFS и подменяет ресурсы при запуске игры. Образы игр сохраняются в исходном виде.

### Особенности

- Переведены сюжетные сцены, диалоги тренеров и NPC, меню, системные и боевые сообщения, описания Покедекса, приёмов, способностей и предметов.
- Проверены русские названия всех 721 вида покемонов, терминология, грамматика и динамические подстановки имён.
- Добавлены кириллические шрифты, включая Ё/ё, и две русские экранные клавиатуры — алфавитная и ЙЦУКЕН. Поддерживаются русские имена тренеров и клички покемонов.
- Локализованы выбранные графические элементы, включая боевой интерфейс, значки типов и состояний, Покедекс, Покемон-Ами, Супер-тренировку и Зал славы.
- Для здоровья, очков приёмов и уровня используются обозначения ОЗ, ОС и Ур. Исправлено отображение уровня в списках покемонов, в том числе при выборе цели для предмета из сумки.

Первичный перевод с помощью локальных моделей ИИ прошёл последовательную языковую вычитку и техническую проверку каждой записи.

### Совместимость

Требуются собственная копия Pokémon X или Pokémon Y в формате, поддерживаемом выбранным эмулятором, и обновление игры **v1.5**.

| Конфигурация | Статус |
|---|---|
| Pokémon X/Y v1.5, AzaharPlus, Solus 4.9 Serenity (Linux), сборка `63fe7bb` | Проверена финальная сборка из 17 файлов на игру, пройдены все 16 целевых проверок в двух версиях |
| Azahar на Linux и Windows, AzaharPlus на Windows | Пути и способ установки проверены по документации и исходному коду эмуляторов. Русификатор в этих конфигурациях ещё не протестирован |
| Другие сборки Linux, macOS, Android, Nintendo 3DS с Luma3DS | Игровые проверки не проводились |
| Другие версии Pokémon X/Y | Совместимость не подтверждена |

### Скачать

В разделе файлов выпуска v1.0.0-beta.1 (Releases) выберите архив для своей игры. Оба пакета содержат по 17 файлов RomFS и занимают по 27,41 МиБ (28 741 972 байта). После распаковки каждый занимает 108,17 МиБ (113 424 348 байт).

| Игра | Title ID | ZIP |
|---|---|---|
| Pokémon X v1.5 | `0004000000055D00` | `Pokemon-X-Rusifikator.zip` |
| Pokémon Y v1.5 | `0004000000055E00` | `Pokemon-Y-Rusifikator.zip` |

Скачайте также файл `SHA256SUMS` из того же выпуска для проверки файлов. В ZIP находятся только изменённые файлы утверждённого набора RomFS, без образов игр, обновлений, сохранений, установщиков и дополнительных программ. Все 17 архивов каждого пакета отличаются от оригинала. Побайтово совпадавший с оригиналом архив `a/0/0/5` исключён из финального набора. [Примечания к выпуску](RELEASE_NOTES.md#русский).

При переходе с прежней сборки из 18 файлов на игру, предварительно закрыв эмулятор или выключив консоль, переместите старый файл `romfs/a/0/0/5` русификатора в резервную папку за пределами каталога модов. Игра будет использовать исходный ресурс. Сохраните остальные установленные моды.

### Проверка SHA-256

Контрольные суммы ZIP версии v1.0.0-beta.1 приведены ниже.

```text
f197519039f98912815fb2ff60da5a2e16bcb4ac237d6610f033ad893dfa8f6b  Pokemon-X-Rusifikator.zip
18ecdb2d060dd4709db8732cca172554b8b90d7112cf4a1bd6c99b4dc78e0a77  Pokemon-Y-Rusifikator.zip
```

Поместите скачанный ZIP и `SHA256SUMS` в одну папку. В Linux откройте терминал в этой папке и выполните команду (работает и при наличии только одного из двух ZIP).

```bash
sha256sum --ignore-missing -c SHA256SUMS
```

В Windows откройте PowerShell в папке со скачанными файлами. Выполните команду для своей игры и сравните полученное значение с соответствующей строкой в `SHA256SUMS`.

```powershell
Get-FileHash -Algorithm SHA256 .\Pokemon-X-Rusifikator.zip
# Для Pokémon Y:
Get-FileHash -Algorithm SHA256 .\Pokemon-Y-Rusifikator.zip
```

Распаковывайте архив после успешной проверки. Используйте встроенную программу распаковки ZIP или любой совместимый архиватор.

### Установка в Azahar / AzaharPlus (Linux и Windows)

Установите подходящую сборку эмулятора с официальной страницы соответствующего проекта, запустите её, добавьте свою копию игры и установите обновление v1.5 штатным способом. [Azahar](https://github.com/azahar-emu/azahar/releases) · [AzaharPlus](https://github.com/AzaharPlus/AzaharPlus/releases).

1. Распакуйте ZIP в отдельную папку. Внутри `Rusifikator` находится папка с Title ID выбранной игры, а в ней — `romfs`.
2. В списке игр эмулятора нажмите правой кнопкой мыши на Pokémon X или Y и выберите **Open → Mods Location** (в некоторых сборках — **Open Mods Location**). Откроется папка модов именно этой игры. Через **Open → Save Data Location** и **Extra Data Location** можно найти сохранения и дополнительные данные для резервного копирования.
3. Полностью закройте эмулятор. Сделайте резервную копию сохранений и имеющихся модов в отдельной папке за пределами `load/mods`.
4. Скопируйте папку `romfs` из `Rusifikator/<Title ID>/` в открытую папку модов выбранной игры. Сохраните структуру каталогов. Если установлены другие моды, сохраните резервные копии всех совпадающих файлов и не заменяйте файлы с другими путями.
5. Запустите игру с установленным обновлением v1.5. При начале новой игры выберите Русский (см. ниже). Проверьте русские надписи в меню и обозначение Ур. в списке покемонов, когда он станет доступен.

Обычные пути к общей папке `mods` для настольных сборок указаны в таблице. Пункт меню **Mods Location** показывает фактически используемую папку и предпочтителен при нестандартной установке.

| Эмулятор | Linux | Windows |
|---|---|---|
| Azahar | `~/.local/share/azahar-emu/load/mods/` | `%APPDATA%\Azahar\load\mods\` |
| AzaharPlus | `~/.local/share/azaharplus-emu/load/mods/` | `%APPDATA%\AzaharPlus\load\mods\` |

На Linux расположение может зависеть от `XDG_DATA_HOME` и установки через Flatpak. В переносной сборке или при выборе другой папки данных путь также может отличаться (например, `user/load/mods/`). На Windows путь можно ввести в адресную строку Проводника. Пути и меню сверены с [исходным кодом Azahar](https://github.com/azahar-emu/azahar/blob/master/src/common/common_paths.h), [настройкой каталогов](https://github.com/azahar-emu/azahar/blob/master/src/common/file_util.cpp), [меню игр](https://github.com/azahar-emu/azahar/blob/master/src/citra_qt/game_list.cpp) и [подтверждением разработчика AzaharPlus](https://github.com/AzaharPlus/AzaharPlus/issues/12).

Итоговая структура относительно папки данных эмулятора выглядит так (для двух установленных игр).

```text
load/
└── mods/
    ├── 0004000000055D00/
    │   └── romfs/
    │       └── a/...
    └── 0004000000055E00/
        └── romfs/
            └── a/...
```

Папка `Rusifikator` служит упаковочным контейнером. Копируйте её содержимое по указанной схеме. В папке Title ID должен непосредственно находиться `romfs`, например `load/mods/0004000000055D00/romfs/a/0/7/4`. Подмена ресурсов осуществляется через LayeredFS при запуске. [Реализация загрузки RomFS в Azahar](https://github.com/azahar-emu/azahar/blob/master/src/core/file_sys/ncch_container.cpp).

### Установка через LayeredFS на Nintendo 3DS (Luma3DS)

Этот способ соответствует документации Luma3DS, но данный русификатор на реальной консоли ещё не тестировался. Для установки требуется уже настроенная Luma3DS и игра v1.5.

1. Выключите консоль, сделайте резервную копию сохранения и существующих модов, распакуйте нужный ZIP.
2. Скопируйте папку Title ID из `Rusifikator` в `luma/titles/` на SD-карте. Для X должен получиться путь `SD:/luma/titles/0004000000055D00/romfs/`, для Y — `SD:/luma/titles/0004000000055E00/romfs/`.
3. При включении консоли удерживайте SELECT, включите параметр **Enable game patching** в настройках Luma3DS, сохраните настройки и запустите игру. [Документация Luma3DS](https://github.com/LumaTeam/Luma3DS/wiki/Optional-features).

### Выбор русского языка и совместимость с сохранениями

При начале новой игры выберите **Русский** в меню выбора языка игры. Этот пункт использует исходный английский языковой ID, поэтому сохранения, созданные на английском языке, могут сразу использовать перевод без начала новой игры. Сохранения на других языках продолжают использовать соответствующие оригинальные языковые ресурсы. В этом случае для русской игры можно воспользоваться отдельным новым сохранением.

Сохранения, прогресс, имена тренеров и клички покемонов сохраняются при установке русификатора. Уже записанные в сохранении английские клички, в том числе некоторые имена покемонов из импортированных сохранений, могут остаться английскими. Названия видов в игровых ресурсах локализованы, а индивидуальные имена в сохранениях остаются такими, какими были записаны. Возможность ввода и сохранения русских имён проверена пользователем.

### Удаление русификатора

1. Закройте игру и эмулятор (либо выключите консоль).
2. Откройте папку модов нужной игры, указанную выше. Переместите установленные из ZIP файлы RomFS в резервную папку за пределами каталога модов. Если русификатор был единственным модом в своём каталоге Title ID, можно переместить его целиком. Восстановите прежние версии совпадающих файлов из резервной копии, если они были.
3. Сохраните образ игры, обновление, файлы сохранений и остальные моды. Запустите игру с исходными ресурсами. Имена в сохранениях сохранят записанные значения. Отображение русских кличек в оригинальной игре после удаления шрифтов отдельно не проверялось.

### Статистика и проверки

| Показатель | Результат |
|---|---:|
| Проверено записей | 35 214 из 35 214 |
| Переведённых записей в сборке | 29 521 |
| Исправлено при языковой вычитке | 20 258 |
| Проверено без изменений | 9 263 |
| Намеренно сохранено в исходном виде | 5 693 |
| Проверено терминов / видов покемонов | 6 192 / 721 |
| Проверено достижимых вариантов текста | 36 451 |
| Контрольные суммы файлов RomFS в финальных ZIP | 34 из 34 совпали |
| Воспроизводимость канонической сборки M3C | 36 из 36 совпали |
| Подтверждённых целевых проверок финальной сборки в X/Y | 16 из 16 |
| Ранее подтверждённых проверок исправления уровня в X/Y | 20 из 20 |

Результаты автоматических проверок охватывают весь финальный набор текстовых записей, управляющих кодов, вариантов и ресурсов. Пользователь подтвердил все 16 целевых проверок финальной сборки в X и Y, включая запуск, выбор покемонов в команде и сумке, смену покемонов в бою, боевой интерфейс, экраны сведений и ПК, отображение имён и чисел, стабильность графики и сохранение прогресса. Ранее в сборке из 18 файлов на игру пройдены 20 целевых проверок исправления уровня. В их числе проверены Зал славы, обозначения ОЗ/ОС, выравнивание и отображение латинской L. До исправления уровня также подтверждены две общие выборочные проверки игры в X и Y. После вычитки не осталось незавершённых решений в переводческой базе.

### Известные ограничения

- Алфавитный поиск покемонов, способностей и приёмов по-прежнему использует английский порядок и латинские буквы. Коды боевых видео и необходимые международные обозначения сохранены.
- Имена и клички, уже записанные в сохранениях, остаются без изменений.
- Сохранены предположительно устаревшие японские строки Супер-тренировки, диалога оценщика покемонов, тестового экрана и одна строка титров. Возможность их появления в обычной игре пока не подтверждена. Японская речь в многоязычном расследовании Лукера сохранена намеренно.
- Итоговая проверка текста отметила 368 записей: 320 предупреждений признаны оправданными, одна запись исправлена с сохранением допустимого латинского названия сервиса StreetPass, а 47 записей требуют проверки расположения текста на экране. Ещё 86 записей требуют проверки редких символов в конкретных интерфейсах. Не все сюжетные сцены, варианты диалогов, титры и сетевые функции были проверены в игре.
- В журнале игровых проверок остаются 392 неподтверждённых результата для двух версий. Все 16 целевых проверок финальной сборки пройдены, ещё 22 подтверждённых результата относятся к предыдущим сборкам. Покрытие всей игры ещё не подтверждено.

Если обнаружите ошибку, укажите X или Y, версию игры, эмулятор и его сборку, платформу, место в игре, наблюдаемый результат и по возможности снимок экрана.

### Исходный код

В репозитории опубликованы вспомогательные модули Python для работы с GARC, TextFile, BCLIM, ETC1A4 и LZ11, а также обработки грамматических подстановок. Они работают с данными, предоставленными вызывающей программой. Проверены в Python 3.14.11 с Pillow 13.0.0, NumPy 2.5.5 и texture2ddecoder 1.0.6. Для запуска отдельных функций используются зависимости соответствующего модуля из каталога `scripts/`.

Полная среда сборки русификатора включает локальные рабочие данные. В публичный репозиторий входят только проверенные вспомогательные модули и документация. Игровые ресурсы, база переводов, промежуточные материалы и веса моделей хранятся отдельно. Готовые ZIP-пакеты распространяются как файлы выпуска.

### Благодарности и лицензия

Спасибо участникам проекта за перевод, редактуру, техническую реализацию и тестирование, а также разработчикам Azahar, AzaharPlus и Citra за инструменты эмуляции. Первичный перевод создавался с помощью локальных моделей ИИ, языковая вычитка и техническая проверка выполнялись при содействии Codex.

Оригинальный программный код проекта распространяется на условиях [WTFPL v2](LICENSE). Сторонние инструменты и материалы сохраняют собственные лицензии и принадлежат соответствующим правообладателям. Pokémon, Nintendo 3DS, оригинальные игровые ресурсы, персонажи, графика, музыка и товарные знаки принадлежат их соответствующим правообладателям, включая Nintendo, Creatures Inc. и GAME FREAK inc. в отношении принадлежащих им прав. Русификатор представляет собой независимый неофициальный фанатский проект, не связанный с Nintendo, The Pokémon Company или разработчиками игры и не одобренный ими.

---

## English

An unofficial Russian localization of Pokémon X and Pokémon Y for Nintendo 3DS. Localization version **v1.0.0-beta.1**. The localization is installed as a set of LayeredFS files and replaces resources when the game runs. Original game dumps remain intact.

### Features

- Translated story scenes, Trainer and NPC dialogue, menus, system and battle messages, Pokédex entries, move, Ability and item descriptions.
- Reviewed Russian names for all 721 Pokémon species, terminology, grammar and dynamic name substitutions.
- Cyrillic fonts including Ё/ё and two Russian on-screen keyboards, alphabetical and ЙЦУКЕН. Russian Trainer names and Pokémon nicknames are supported.
- Localized selected graphical elements, including battle UI, type and status badges, Pokédex, Pokémon-Amie, Super Training and Hall of Fame.
- Russian abbreviations ОЗ, ОС and Ур. for HP, PP and level. Level display fixed in Pokémon lists, including the Bag item target selection.

The initial translation using local AI models underwent systematic linguistic review and technical validation of each entry.

### Compatibility

You need your own copy of Pokémon X or Pokémon Y in a format supported by your chosen emulator, and the **v1.5** game update.

| Configuration | Status |
|---|---|
| Pokémon X/Y v1.5, AzaharPlus, Solus 4.9 Serenity (Linux), build `63fe7bb` | Final 17-file-per-game build gameplay-tested, all 16 targeted checks passed across both titles |
| Azahar on Linux and Windows, AzaharPlus on Windows | Paths and installation method verified against emulator documentation and source. The localization has yet to be tested in these configurations |
| Other Linux builds, macOS, Android, Nintendo 3DS with Luma3DS | Gameplay testing pending |
| Other Pokémon X/Y versions | Compatibility unconfirmed |

### Download

Choose the archive for your game from the v1.0.0-beta.1 release assets (Releases). Each package contains 17 RomFS files and is 27.41 MiB (28,741,972 bytes). Each takes 108.17 MiB (113,424,348 bytes) after extraction.

| Game | Title ID | ZIP |
|---|---|---|
| Pokémon X v1.5 | `0004000000055D00` | `Pokemon-X-Rusifikator.zip` |
| Pokémon Y v1.5 | `0004000000055E00` | `Pokemon-Y-Rusifikator.zip` |

Download `SHA256SUMS` from the same release to verify the files. The ZIPs contain only changed files from the approved RomFS set, with no game dumps, updates, saves, installers or additional programs. All 17 archives in each package differ from the original. The byte-identical archive `a/0/0/5` was omitted from the final set. [Release notes](RELEASE_NOTES.md#english).

When upgrading from the previous 18-file-per-game build, close the emulator or turn off the console first, then move the localization's old `romfs/a/0/0/5` file to a backup directory outside the mod folder. The game will use the original resource. Retain other installed mods.

### SHA-256 verification

The v1.0.0-beta.1 ZIP checksums are shown below.

```text
f197519039f98912815fb2ff60da5a2e16bcb4ac237d6610f033ad893dfa8f6b  Pokemon-X-Rusifikator.zip
18ecdb2d060dd4709db8732cca172554b8b90d7112cf4a1bd6c99b4dc78e0a77  Pokemon-Y-Rusifikator.zip
```

Place the downloaded ZIP and `SHA256SUMS` in the same folder. On Linux, open a terminal in that folder and run the following command (it also works when only one of the two ZIPs is present).

```bash
sha256sum --ignore-missing -c SHA256SUMS
```

On Windows, open PowerShell in the download folder. Run the command for your game and compare the result with the corresponding line in `SHA256SUMS`.

```powershell
Get-FileHash -Algorithm SHA256 .\Pokemon-X-Rusifikator.zip
# For Pokémon Y:
Get-FileHash -Algorithm SHA256 .\Pokemon-Y-Rusifikator.zip
```

Extract the archive after successful verification using the built-in ZIP extractor or any compatible archive utility.

### Installation in Azahar / AzaharPlus (Linux and Windows)

Install a suitable emulator build from the respective official project release page, launch it, add your own copy of the game and install the v1.5 update through the normal update procedure. [Azahar](https://github.com/azahar-emu/azahar/releases) · [AzaharPlus](https://github.com/AzaharPlus/AzaharPlus/releases).

1. Extract the ZIP into a separate folder. Inside `Rusifikator`, locate the folder bearing the Title ID of your chosen game, which contains `romfs`.
2. Right-click Pokémon X or Y in the emulator's game list and select **Open → Mods Location** (some builds use **Open Mods Location**). This opens the mod folder for that game. Use **Open → Save Data Location** and **Extra Data Location** to locate saves and extra data for backup.
3. Close the emulator completely. Back up your saves and existing mods into a separate directory outside `load/mods`.
4. Copy the `romfs` folder from `Rusifikator/<Title ID>/` into the opened mod folder for the chosen game. Preserve the directory structure. If other mods are installed, back up all overlapping files and retain files at other paths.
5. Launch the game with its v1.5 update installed. When starting a new game, select Русский (see below). Check Russian menu labels and the Ур. indicator in Pokémon lists when available.

The table shows the usual shared `mods` folder paths for desktop builds. The **Mods Location** menu item shows the actual folder in use and is preferred for nonstandard installations.

| Emulator | Linux | Windows |
|---|---|---|
| Azahar | `~/.local/share/azahar-emu/load/mods/` | `%APPDATA%\Azahar\load\mods\` |
| AzaharPlus | `~/.local/share/azaharplus-emu/load/mods/` | `%APPDATA%\AzaharPlus\load\mods\` |

On Linux, the location can vary with `XDG_DATA_HOME` and Flatpak installations. Portable builds or custom data directories may also use a different path (for example, `user/load/mods/`). On Windows, enter the path in the File Explorer address bar. The paths and menus were checked against [Azahar's source](https://github.com/azahar-emu/azahar/blob/master/src/common/common_paths.h), [directory handling](https://github.com/azahar-emu/azahar/blob/master/src/common/file_util.cpp), [game menu implementation](https://github.com/azahar-emu/azahar/blob/master/src/citra_qt/game_list.cpp) and [confirmation by the AzaharPlus maintainer](https://github.com/AzaharPlus/AzaharPlus/issues/12).

The resulting structure relative to the emulator's user data directory looks like this when both games are installed.

```text
load/
└── mods/
    ├── 0004000000055D00/
    │   └── romfs/
    │       └── a/...
    └── 0004000000055E00/
        └── romfs/
            └── a/...
```

The `Rusifikator` folder is the packaging container. Copy its contents according to the layout above. The Title ID folder should directly contain `romfs`, for example `load/mods/0004000000055D00/romfs/a/0/7/4`. LayeredFS performs resource replacement at launch. [Azahar's RomFS loading implementation](https://github.com/azahar-emu/azahar/blob/master/src/core/file_sys/ncch_container.cpp).

### LayeredFS installation on Nintendo 3DS (Luma3DS)

This procedure follows Luma3DS documentation, but this localization has yet to be tested on real hardware. Installation requires an existing Luma3DS setup and the v1.5 game.

1. Turn the console off, back up your save and existing mods, and extract the appropriate ZIP.
2. Copy the Title ID folder from `Rusifikator` into `luma/titles/` on the SD card. For X the resulting path is `SD:/luma/titles/0004000000055D00/romfs/`, and for Y it is `SD:/luma/titles/0004000000055E00/romfs/`.
3. Hold SELECT when powering on the console, turn on **Enable game patching** in Luma3DS configuration, save the settings and launch the game. [Luma3DS documentation](https://github.com/LumaTeam/Luma3DS/wiki/Optional-features).

### Selecting Russian and save compatibility

When starting a new game, select **Русский** in the in-game language selector. This option uses the original English language ID, so existing English-language saves can immediately use the translation without starting a new game. Saves in other languages continue using their corresponding original language resources. In this case, a separate new save can be used for Russian gameplay.

Saves, progress, Trainer names and Pokémon nicknames are preserved when installing the localization. English nicknames already stored in a save, including some Pokémon names from imported saves, may remain English. Species names in the game resources are localized, and individual names in saves retain their stored spelling. The user has verified entry and persistence of Russian names.

### Uninstallation

1. Close the game and emulator (or turn off the console).
2. Open the relevant game's mod folder described above. Move the RomFS files installed from the ZIP to a backup directory outside the mod location. If the localization was the only mod in its Title ID directory, the entire directory can be moved. Restore previous versions of overlapping files from their backup if present.
3. Keep the game dump, update, saved data and other mods. Launch the game using its original resources. Names in saves retain their stored values. Display of Russian nicknames in the original game after removing the localized fonts has yet to be separately tested.

### Statistics and validation

| Metric | Result |
|---|---:|
| Entries reviewed | 35,214 of 35,214 |
| Translated entries included | 29,521 |
| Corrected during linguistic review | 20,258 |
| Reviewed unchanged | 9,263 |
| Intentionally preserved | 5,693 |
| Terms / Pokémon species verified | 6,192 / 721 |
| Reachable text assignments validated | 36,451 |
| RomFS file checksums in final ZIPs | 34 of 34 matched |
| Reproducibility of the M3C canonical build | 36 of 36 matched |
| Confirmed X/Y targeted checks of final build | 16 of 16 |
| Earlier confirmed X/Y level-fix checks | 20 of 20 |

Automated validation covers the complete final set of text records, control codes, variants and resources. The user confirmed all 16 targeted checks of the final build in X and Y, including startup, party and Bag Pokémon selection, battle switching, battle UI, summaries and PC storage, names and numbers, graphical stability and save persistence. The earlier 18-file-per-game build passed 20 targeted level-fix checks, including Hall of Fame, ОЗ/ОС indicators, alignment and Latin L usage. Before the level fix, two general sampled gameplay checks in X and Y were also confirmed. The linguistic review database has zero unresolved decisions.

### Known limitations

- Alphabetical searching for Pokémon, Abilities and moves still uses English ordering and Latin letters. Battle Video codes and necessary international identifiers are preserved.
- Names and nicknames already stored in saves retain their original spelling.
- Apparent legacy Japanese Super Training, Judge and test-screen strings and a Japanese credit entry are preserved. Their appearance in ordinary gameplay remains unverified. Japanese speech in the multilingual Looker investigation is intentionally retained.
- The final text audit flagged 368 records: 320 warnings are intentional, one corrected entry retains the legitimate Latin service name StreetPass, and 47 entries require on-screen layout checks. A further 86 entries require screen-specific rare-glyph verification. Gameplay testing of all story scenes, dialogue variants, credits and online features is incomplete.
- The runtime tracker retains 392 unconfirmed title-specific observations. All 16 targeted checks of the final build passed, and another 22 confirmed observations apply to the earlier builds. Full gameplay coverage remains unverified.

If you encounter a problem, report the X or Y title, game version, emulator and build, operating system, in-game location, observed behavior and a screenshot if available.

### Source code

The repository includes Python helper modules for GARC, TextFile, BCLIM, ETC1A4 and LZ11 processing and grammatical substitutions. They operate on caller-supplied data. These modules were checked with Python 3.14.11, Pillow 13.0.0, NumPy 2.5.5 and texture2ddecoder 1.0.6. Individual functions use the dependencies of their respective module in `scripts/`.

The complete localization build environment includes local working data. The public repository contains the reviewed helper modules and documentation. Game resources, the translation database, intermediate materials and model weights are kept separately. The finished ZIP packages are distributed as release assets.

### Credits and license

Thanks to project contributors for translation, editing, technical implementation and testing, and to the Azahar, AzaharPlus and Citra developers for the emulation tools. The initial translation used local AI models, with linguistic review and technical validation assisted by Codex.

Original project code is licensed under [WTFPL v2](LICENSE). Third-party tools and materials retain their respective licenses and ownership. Pokémon, Nintendo 3DS, original game resources, characters, artwork, music and trademarks belong to their respective rights holders, including Nintendo, Creatures Inc. and GAME FREAK inc. as applicable. This independent unofficial fan project has no affiliation with or endorsement from Nintendo, The Pokémon Company or the game developers.
