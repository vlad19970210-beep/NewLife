# Pavlovsk core — оптимизированная точка входа
# Чистый перенос. Москва не тронута.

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
                    "Номер снят."
                "Уйти":
                    return
        "Уйти":
            return
    return
