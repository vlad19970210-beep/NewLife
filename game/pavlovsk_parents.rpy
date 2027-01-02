# Дом родителей — Павловск
# Чистый перенос. Москва исключена.

label pav_parents_home:
    "[IMG: pav_parents_home — дом родителей, заглушка]"
    "Дом родителей."
    menu:
        "Комната":
            jump pav_parents_room
        "События":
            jump pav_parents_events
        "Уйти":
            return
    return

label pav_parents_room:
    "[IMG: pav_parents_room — комната, заглушка]"
    "Комната в доме родителей."
    return

label pav_parents_events:
    "[IMG: pav_parents_events — события, заглушка]"
    "События в доме родителей."
    $ gl_gain("humint", 4)
    return
