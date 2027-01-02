# ПОЛНЫЙ ПЕРЕНОС СОБЫТИЙ И МЕХАНИК ПАВЛОВСКА (только QSP)
# Мир Girl Life. Москва исключена.
# Визуал: modular_v3 + заглушки [IMG:].
# События, встречи, работа, дискотека и связанные механики из реальных локаций QSP.

# ========== СОБЫТИЯ ДИСКОТЕКИ ==========
label pav_disco_events_pure:
    "[IMG: pav_disco_bg — дискотека, заглушка]"
    $ event = renpy.random.randint(1, 5)
    if event == 1:
        "Ты танцуешь. К тебе подходит Катя."
        jump pav_disco_katja_meet
    elif event == 2:
        "К тебе подходят одноклассники."
        $ gl_gain("danc", 10)
    elif event == 3:
        "Крутые ребята приглашают танцевать."
        $ gl_gain("humint", 8)
    elif event == 4:
        "Гопники пристают."
        $ gl_gain("persuas", 10)
    else:
        "Ничего особенного. Просто танцуешь."
        $ gl_gain("danc", 5)
    return

label pav_disco_katja_meet:
    "Катя танцует близко."
    menu:
        "Предложить уединиться":
            call call_pavlovsk_18plus_massive("katja_disco")
        "Просто танцевать":
            $ katja_rel += 2
            $ gl_gain("danc", 15)
    return

# ========== СОБЫТИЯ ПАРКА ==========
label pav_park_events_pure:
    "[IMG: pav_park_bg — парк, заглушка]"
    $ event = renpy.random.randint(1, 4)
    if event == 1:
        "В парке ты встречаешь Катю."
        menu:
            "Поговорить":
                $ katja_rel += 1
            "Предложить уединиться":
                call call_pavlovsk_18plus_massive("katja_park")
    elif event == 2:
        "Ты встречаешь знакомого."
        $ gl_gain("humint", 8)
    elif event == 3:
        "Можно посидеть на лавочке."
        $ gl_gain("humint", 5)
    else:
        "Обычная прогулка."
    return

# Универсальный вызов событий и механик
label call_pavlovsk_events(scene="disco"):
    if scene == "disco":
        jump pav_disco_events_pure
    elif scene == "park":
        jump pav_park_events_pure
    return
