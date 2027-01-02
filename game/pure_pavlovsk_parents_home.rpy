# ПЕРЕНОС ДОМА РОДИТЕЛЕЙ (общий home из QSP, привязан к Павловску)
# Мир Girl Life. Москва исключена.
# Визуал: modular_v3 + заглушки [IMG:].
# Чистый перенос общей домашней логики как дом родителей в Павловске.

# ========== ДОМ РОДИТЕЛЕЙ — ОСНОВНАЯ ЛОКАЦИЯ ==========
label pav_parents_home:
    "[IMG: pav_home_bg — дом родителей, заглушка]"
    "Ты дома у родителей в Павловске."
    menu:
        "Поговорить с мамой":
            $ gl_gain("humint", 6)
            "Мама спрашивает, как дела."
        "Поговорить с папой":
            $ gl_gain("humint", 5)
            "Папа говорит о работе и деньгах."
        "Поесть":
            $ gl_gain("str", 4)
            "Ты ешь дома."
        "Отдохнуть":
            $ gl_gain("humint", 3)
            "Ты отдыхаешь в своей комнате."
        "Пойти в свою комнату":
            jump pav_parents_room
        "Уйти":
            return
    return

# ========== СВОЯ КОМНАТА ==========
label pav_parents_room:
    "[IMG: pav_room_bg — своя комната, заглушка]"
    "Ты в своей комнате."
    menu:
        "Поспать":
            "Ты ложишься спать."
            $ gl_gain("str", 5)
        "Позаниматься":
            $ gl_gain("intel", 8)
        "Переодеться":
            "Визуал одежды подхватывается текущим модульным рендером."
        "Пригласить кого-то":
            menu:
                "Пригласить Катю":
                    if katja_rel >= 25:
                        call call_pavlovsk_18plus_massive("katja_home")
                    else:
                        "Катя пока не придёт."
                "Пригласить Диму":
                    call call_pavlovsk_18plus_massive("dima_home")
                "Отмена":
                    return
        "Выйти":
            jump pav_parents_home
    return

# ========== ДОМАШНИЕ СОБЫТИЯ ==========
label pav_home_events:
    "[IMG: pav_home_bg — дом родителей, заглушка]"
    $ event = renpy.random.randint(1, 4)
    if event == 1:
        "Мама просит помочь по дому."
        menu:
            "Помочь":
                $ gl_gain("servng", 8)
            "Отказаться":
                return
    elif event == 2:
        "Папа говорит о деньгах."
        $ gl_gain("persuas", 5)
    elif event == 3:
        "Можно пригласить кого-то домой."
        jump pav_parents_room
    else:
        "Обычный день дома."
    return

# ========== ИНИЦИАЛИЗАЦИЯ СЕМЬИ ==========
label pav_home_family_init:
    "Семья инициализирована. Ты живёшь с родителями в Павловске."
    $ gl_gain("humint", 2)
    return

# Универсальный вызов
label call_pav_parents_home(scene="main"):
    if scene == "main":
        jump pav_parents_home
    elif scene == "room":
        jump pav_parents_room
    elif scene == "events":
        jump pav_home_events
    elif scene == "init":
        jump pav_home_family_init
    return
