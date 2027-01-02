# Старт игры — квартира родителей в Павловске
# Москва удалена. Визуал: modular_v3 + манекен + шкаф + создание персонажа.

label start:
    # Создание персонажа (окно creator)
    call screen creator
    # Старт в квартире родителей, Павловск
    $ place = "Квартира"
    $ homeroom = "hall"
    jump pav_parents_home

# Из дома родителей можно выйти в Павловск
label pav_parents_home:
    "[IMG: pav_parents_home — квартира родителей, Павловск, заглушка]"
    "Квартира родителей в Павловске."
    menu:
        "Комната":
            jump pav_parents_room
        "Шкаф / одежда":
            call screen wardrobe
            jump pav_parents_home
        "Выйти в город":
            jump pavlovsk_main
        "События дома":
            jump pav_parents_events
        "Лечь спать":
            "Ты ложишься спать."
            return
    return
