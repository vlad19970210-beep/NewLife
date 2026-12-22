# CHANGELOG — NewLife (Ren'Py)

> **Общий журнал изменений для синхронизации между ассистентами `[Grok Bot]` (NewLife Dev) и `[GPT Chat]`.**
> Любые изменения скриптов (`game/*.rpy`), механик, переменных сохранений или ассетов (`game/art/`) фиксируются здесь сверху вниз (новые версии вверху), чтобы оба ассистента видели точный контракт проекта и не ломали код друг друга.

---

## [v0.17] — 2026-12-22 `[Grok Bot]`

### Что добавлено и изменено
1. **Система архетипов расширена с 5/6 до 10 полноценных архетипов:**
   - Индексы и ключи (`arch_keys` / `arch_names`):
     - `0` `Bimbo` — Бимбо
     - `1` `Prep` — Выпендрёжница (Преппи)
     - `2` `Prude` — Скромница
     - `3` `Punk` — Панк
     - `4` `Goth` — Готка
     - `5` `Slut` — Шлюха
     - `6` `Sport` — Спортсменка *(новый)*
     - `7` `Career` — Карьеристка / Деловая *(новый, отделена от Преппи)*
     - `8` `Domina` — Роковая / Домина *(новый)*
     - `9` `Alt` — Альт / Стримерша *(новый)*
   - Обновлены матрицы противодействия (`opposed9`), коэффициенты навыков (`coeffs9`), расчёт начислений (`state9()`), 8 стартовых шаблонов (`types_ru`, `source_scores`, `city_profiles` в `templates.rpy`), 10 готовых образов (`styles15`, `presets15`) и фильтры в Примерочной (`labels15`, `marks15`).
   - Исправлены ранее сломанные связи архетипов: теги одежды, откровенность (`PCloInhibit`), бельё и чулки теперь реально начисляют очки архетипов.

2. **3 тира прокачки архетипа (Tier 1 / 2 / 3):**
   - Функции: `archetype_score(key)`, `archetype_tier(key=None)`, `active_archetype_info()`, `archetype_pay_mult(job_kind)`.
   - Пороги по нормализованной шкале `inclinations[i] // 2500`: **Тир 1 ≥ 15** (37 500), **Тир 2 ≥ 40** (100 000), **Тир 3 ≥ 75** (187 500).
   - Игровые бонусы на Тире 2 и Тире 3:
     - Доход: `Career` (+25%/+50% коворкинг, +200 ₽ к сменам), `Slut`/`Bimbo` (+25%/+50% чаевые и съёмки), `Domina` (+25%/+40% съёмки и +1 к росту отношений), `Alt`/`Goth`/`Punk` (+20%/+35% съёмки и популярность), `Sport` (−30% расхода сил на бег/танцы, +20 макс. выносливости).
     - Магазин: скидка **−15%** на Тире 2 и **−30%** на Тире 3 на вещи своего архетипа (`item_price15()`) + 4 эксклюзивные VIP-вещи (`vip_items15`, индексы `166..169`, разблокировка на Тире 2 через `item_lock15()`).
   - Отображается в HUD (`screens.rpy`), Примерочной (`studio.rpy`) и Книге прогресса (`progress_book` в `archetypes.rpy`).

3. **Реакции NPC и дресс-код локаций:**
   - Функция `location_dresscode_check(loc_key=None, r=None)` поддерживает ключи `club`, `office`, `university`, `cafe`, `street` и русские названия локаций (`Коворкинг`, `Кафе`, `Арбат`, `ВДНХ`, `Парк`, `Магазин`, `Квартира`).
   - Возвращает `status` (`ideal`/`ok`/`warn`), `status_ru`, `reaction` (реплика NPC), `mood_mod`, `pay_mult`, `rep_mod`.
   - Работает при перемещениях (`script.rpy`), на работе/подработках (`work`, `desk`, `gig`), вечеринках (`party` в `activities.rpy`), в общении (`social.rpy`) и в живой панели предпросмотра в Примерочной (`studio.rpy`).

4. **Бонус за цельный сет (Одежда + Бельё + Чулки):**
   - Функция `check_full_set_bonus(r=None)` и таблица совместимости `full_set_rules9`.
   - Если одежда, нижнее бельё и чулки совпадают с активным архетипом: **×1.5 к опыту архетипа** в `advance9()`, **+6 к внешности** в `appearance()`, **+4 к настроению** в активностях.
   - Если образуют гармоничную триаду другого архетипа: **×1.25 опыт**, **+3 внешность**, **+2 настроение**.
   - Бейдж `★` выводится в Редакторе (`creator.rpy`), Примерочной (`studio.rpy`), HUD (`screens.rpy`) и Книге прогресса.

5. **Отдельные слоты одежды, нижнего белья и чулок под все 14 фигур (+336 новых файлов графики):**
   - 6 новых образов под архетипы: `club_mini`, `corset_mini`, `bimbo_glam`, `goth_lace`, `office_pencil`, `sport_crop` (всего 15 образов).
   - 4 новых комплекта белья (всего 5 с `pink_basic`): `black_lace`, `red_satin`, `white_delicate`, `strappy_provocative`.
   - 4 оверлея чулок (всего 5 с `none`): `sheer_black`, `fishnet`, `lace_garters`, `white_thigh` — автоматически обрезаются через `AlphaMask` по маске открытой кожи одежды.

### Изменённые скрипты (`game/*.rpy`)
- `archetypes.rpy`, `logic9.rpy`, `source9.rpy`, `templates.rpy`, `items9.rpy`, `collection.rpy`, `fashion.rpy`, `atelier.rpy`, `studio.rpy`, `creator.rpy`, `activities.rpy`, `progression.rpy`, `social.rpy`, `script.rpy`, `screens.rpy`.
- Версия игры: `config.version = "0.17"`, `config.save_directory = "NewLife-Moscow-017"`.
- Проверка: Ren'Py 8.3.7 `lint` — **0 ошибок**, 618 файлов в `game/art/`, 0 отсутствующих путей.
- Сборка релизов: **только Windows и PC** (`macOS` больше не собирается по просьбе владельца).

---

## [v0.16] — 2026-12-22 `[Grok Bot]`

### Что было сделано
- Перенесена полная основа игры (21 скрипт `.rpy`) и редактор героини v9 в приватный репозиторий `vlad19970210-beep/NewLife`.
- Загружена базовая графика `game/art/` (10 форм тела, 4 телосложения, 6 тонов кожи, 10 причёсок × 8 цветов, глаза, губы, базовые образы).
- Исправлены проблемы запуска: шрифт в `screens.rpy` переключён на встроенный `DejaVuSans.ttf`, добавлен фон `game/art/moscow.png`, добавлена защита `cloth16()` от отсутствующих файлов `atelier/*.png`, добавлен `build_options.rpy`.
- Опубликован первый запускаемый релиз `v0.16` на Ren'Py 8.3.7.

---

## Технический контракт проекта

### Ключевые переменные и функции
- **Внешность и слоты (`creator.rpy`, `atelier.rpy`):**
  - `body_shape` (10 форм: `hourglass`, `model`, `pear`, `inv_triangle`, `rectangle`, `soft_fem`, `sport_v`, `petite`, `wide_hips`, `lush`)
  - `body_build` (4 телосложения: `slim`, `medium`, `athletic`, `curvy`)
  - `skin_tone`, `hair_id`, `hair_style`, `eye_color`, `lip_shape`, `height_id`
  - `start_outfit`, `start_lingerie`, `start_stockings`, `wear13` (12 слотов)
  - `pick_kind16(r)`, `pick_lingerie16(r)`, `pick_stockings16(r)`, `hero_displayable16(...)`
- **Архетипы и механики (`archetypes.rpy`, `logic9.rpy`, `source9.rpy`, `fashion.rpy`):**
  - `persona` (0..7), `types_ru` (8 шаблонов), `inclinations` (список из 10 int)
  - `arch_keys` / `arch_names` (10 архетипов), `state9(v)`, `outfit13()`
  - `archetype_tier(key=None)`, `active_archetype_info()`, `location_dresscode_check(loc_key=None, r=None)`, `check_full_set_bonus(r=None)`

### Контракт папки `game/art/` (618 файлов)
Все адаптированные спрайты имеют единый прекроп **783×1728 RGBA (`.webp`)** и привязаны к 14 телам (`fitted_bodies16` = 10 `shape` + 4 `build`):
- `game/art/new_bodies/` — базовые тела (`shape_*.webp`, `body_*.png`, `pink_base.png`)
- `game/art/new_outfits/` — `fit_{body}_{kind}.webp` (14 тел × 14 образов, кроме 3 базовых `medium` PNG)
- `game/art/new_lingerie/` — `ling_{body}_{lingerie}.webp` (14 тел × 4 комплекта = 56 файлов)
- `game/art/new_stockings/` — `stock_{body}_{stocking}.webp` (14 тел × 4 вида = 56 файлов)
- `game/art/new_masks/` — маски открытой кожи `mask_fit_{body}_{kind}.webp` и `mask_ling_{body}_{lingerie}.webp` (266 файлов)
- `game/art/new_hair/`, `new_eyes/`, `new_lips/` — оверлеи причёсок, глаз и губ
- **Правило наложения чулок (`AlphaMask`):** в режиме белья (`kind == "base"`) чулки рисуются напрямую поверх тела; в одежде — через `AlphaMask(stock_path, mask_crop)`, чтобы чулки никогда не перекрывали сапоги, юбки, джинсы и леггинсы.

---

## Контракт для GPT-чата (`[GPT Chat]`)

Если вносишь изменения в скрипты или предлагаешь новые фичи для NewLife, придерживайся этих правил:
1. **Добавляй запись в начало `CHANGELOG.md`** с тегом `[GPT Chat]`, датой, версией, списком затронутых `.rpy` файлов и новых переменных/функций.
2. **Не ломай порядок индексов в `arch_keys` (0..9) и `raw15` (0..169):** новые архетипы или вещи добавляй строго в конец списков.
3. **Учитывай 10 архетипов и 14 тел:** любые новые функции архетипов должны работать с длиной `len(arch_names) == 10`, а новые образы/бельё/чулки должны соответствовать неймингу `fit_{body}_{kind}.webp` / `ling_{body}_{kind}.webp` / `stock_{body}_{kind}.webp` и маске в `art/new_masks/`.
4. **Не используй внешние системные шрифты** (в проекте работает `DejaVuSans.ttf`) и проверяй пути к ассетам через `renpy.loadable()`.
5. **Не собирай macOS-билды** — релизы выпускаются только под Windows и PC.
