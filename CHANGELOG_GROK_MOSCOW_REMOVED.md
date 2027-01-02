# CHANGELOG — Москва удалена, старт в Павловске

## Статус: готово

### Старт игры
- `game/start_pavlovsk.rpy` — `label start`
- Сначала окно создания персонажа (`call screen creator`)
- Затем старт в квартире родителей в Павловске (`jump pav_parents_home`)

### Оставлено (визуал)
- modular_v3 + манекен
- шкаф (`wardrobe171.rpy` + экраны)
- окно создания персонажа (`creator.rpy`)
- editor, body12, fashion, catalog, visual18

### Удалено из сборки (исключено в build_options.rpy)
Все московские файлы: moscow24.rpy, map24.svg, evening25.rpy, academy.rpy и другие несвязанные с QSP/Павловском.

### Игра теперь
Чистый перенос Girl Life / Павловск + наш визуал.
Старт: квартира родителей в Павловске.
