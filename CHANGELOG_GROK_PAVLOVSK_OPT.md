# CHANGELOG for GPT — Pavlovsk pure transfer (optimized)

## Current state in branch `feature/pavlovsk-pure-transfer`

### Files in game/:
- `pavlovsk_core.rpy` — единая точка входа `label pavlovsk_main` (меню: дом, дискотека, парк, отель, озеро)
- `pure_pavlovsk_parents_home.rpy` — дом родителей
- `pure_pavlovsk_events.rpy` — события дискотеки и парка
- `pure_pavlovsk_full.rpy` — локации (частично)

### Rules followed:
- Чистый перенос из QSP
- Москва полностью исключена
- Визуал только через modular_v3 + [IMG:] заглушки
- Все лейблы с префиксом pav_*

### Next recommended steps for GPT:
- Подключить `pavlovsk_main` в экран города / карту
- Проверить совместимость с существующими хуками gl_gain
- Не трогать московские файлы

Updated: 2027-01-02
