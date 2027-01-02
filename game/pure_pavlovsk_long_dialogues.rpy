# ДОДЕЛКА ПАВЛОВСКА — ДЛИННЫЕ ДИАЛОГИ (только QSP)
# Мир Girl Life. Москва исключена.
# Визуал: modular_v3 + заглушки [IMG:].

label pav_disco_katja_long:
    "[IMG: pav_disco_bg — дискотека, заглушка]"
    "Катя подходит."
    menu:
        "Поговорить":
            "Долгий разговор на дискотеке."
            $ gl_gain("humint", 10)
        "Уйти":
            return
    return

label pav_park_long:
    "[IMG: pav_park_bg — парк, заглушка]"
    "В парке можно поговорить."
    return
