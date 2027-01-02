# Pavlovsk locations + events + finish
# Чистый перенос. Москва исключена.

label pav_disco_events_pure:
    "[IMG: pav_disco_bg — дискотека, заглушка]"
    "Дискотека. События."
    $ gl_gain("danc", 10)
    return

label pav_park_events_pure:
    "[IMG: pav_park_bg — парк, заглушка]"
    "Парк. События."
    $ gl_gain("humint", 6)
    return

label pav_lake_pure:
    "[IMG: pav_lake_bg — озеро, заглушка]"
    "Озеро в Павловске."
    $ gl_gain("humint", 6)
    return

label pav_finish_pure:
    "[IMG: pav_finish_bg — финал, заглушка]"
    "Все основные события Павловска завершены."
    $ gl_gain("humint", 15)
    return
