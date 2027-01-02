# Pavlovsk core — единая точка входа (оптимизировано)
# Чистый перенос из QSP. Москва не тронута.
# Визуал: modular_v3 + [IMG:] заглушки.

label pavlovsk_main:
    "[IMG: pav_map_bg — карта Павловска, заглушка]"
    menu:
        "Дом родителей":
            jump pav_parents_home
        "Дискотека":
            jump pav_disco_events_pure
        "Парк":
            jump pav_park_events_pure
        "Отель":
            "Отель Павловска. Можно снять номер."
            menu:
                "Снять номер":
                    "Номер снят. Можно отдохнуть."
                "Уйти":
                    return
        "Озеро":
            jump pav_lake_pure
        "18+":
            jump pavlovsk_18plus_main
        "Финал":
            jump pav_finish_pure
        "Уйти":
            return
    return
