style default:
    font "DejaVuSans.ttf"
    size 21
    color "#f5f2ea"
style life_button:
    background "#253749"
    hover_background "#36546a"
    insensitive_background "#182633"
    padding (17,12)
style life_button_text:
    color "#f3eee6"
    hover_color "#91e3cc"
    insensitive_color "#8795a4"
style life_frame:
    background "#172532"
    padding (25,23)
style life_text:
    size 20

screen main_menu():
    style_prefix "life"
    add Solid("#0d1722")
    vbox:
        align (0.5,0.5)
        spacing 18
        text "Н О В А Я   Ж И З Н Ь" size 52 bold True
        text "Москва     /     Симулятор жизни     /     [config.version]" color "#91e3cc"
        null height 20
        textbutton "Начать игру" action Start() xfill True
        textbutton "Загрузить" action Show("slots",writing=False) xfill True
        textbutton "Выход" action Quit(confirm=False) xfill True

screen slots(writing=False):
    default legacy171 = False
    modal True
    zorder 100
    style_prefix "life"
    add Solid("#071322ed")
    key "game_menu" action Hide("slots")
    frame:
        align (0.5,0.5)
        xsize 550
        vbox:
            spacing 14
            text ("Сохранить игру" if writing else "Загрузить игру") size 32
            if writing:
                text "Выбранная ячейка будет перезаписана." color "#f1be89"
            if not writing:
                textbutton ("← Текущие сохранения" if legacy171 else "Архив 0.16") action ToggleScreenVariable("legacy171")
                if legacy171:
                    text "Копии из 0.16. Оригиналы останутся на месте." size 16
                    textbutton "Импортировать свободные ячейки" action Function(import171)
            $ page171 = 16 if legacy171 and not writing else 1
            for i in range(1,5):
                $ stamp = FileTime(i,format="%d.%m.%Y   %H:%M",empty="Свободно",page=page171)
                textbutton "Ячейка [i]      [stamp]" xfill True action ([FileSave(i,page=1,confirm=False),Hide("slots")] if writing else FileLoad(i,page=page171,confirm=False))
            textbutton "Назад" action Hide("slots")

screen city():
    style_prefix "life"
    $ _room_bg = parents_home_bg()
    if _room_bg:
        add _room_bg
        add Solid("#09131f52")
        add Solid("#09131fb8") pos (0, 0) xysize (1280, 88)
    else:
        add Solid("#0d1722")
    key "game_menu" action Show("slots",writing=True)
    $ now = "%02d:%02d" % divmod(clock,60)
    $ wd = weekdays[(day-1)%7]
    $ debt = due()
    $ rentday = day + 7 - (day-1)%7
    hbox:
        pos (36,28)
        spacing 11
        hbox:
            xsize 235
            spacing 6
            yalign 0.5
            text "День [day] · [wd]  [now]" size 16 bold True yalign 0.5
            textbutton "Образ" action Show("active_hud") text_size 16 text_color "#91e3cc" padding (7,10)
        text "[money] ₽" size 20 color "#91e3cc" xsize 120 yalign 0.5
        textbutton "Развитие" padding (9,12) action Return("academy") text_color "#91e3cc"
        textbutton ("Люди"+(" · "+str(len(promises11)) if promises11 else "")) action Return("social") text_color "#f7cf9f" padding (9,12)
        textbutton "Цели" padding (9,12) action Show("quests28") text_color "#ffe08a"
        textbutton "Анкета" padding (9,12) action Show("dossier")
        textbutton "Сохранить" action Show("slots",writing=True)
        textbutton "Загрузить" action Show("slots",writing=False)
        textbutton "В меню" action MainMenu(confirm=True)
        textbutton "Выход" action Quit(confirm=True)
    frame:
        pos (36,105)
        xysize (340,580)
        background ("#13202ecc" if _room_bg else "#172532")
        vbox:
            spacing 9
            $ _hud_ai = active_archetype_info()
            $ _hud_fs = check_full_set_bonus()
            textbutton ("Архетип · %s (T%d)%s"%(_hud_ai["name"], _hud_ai["tier"], (" ★" if _hud_fs["active"] else ""))) action Show("progress_book") text_size 16 text_color _hud_ai["color"] padding (8,3)
            for title,val in (("Запас сил",gl_last),("Вода",water),("Сытость",fullness),("Бодрость",gl_sleep),("Настроение",mood)):
                fixed:
                    xysize (288,25)
                    text title
                    text str(val) xalign 1.0 color ("#f1be89" if val < 30 else "#91e3cc")
                bar value val range (stam_limit() if title=="Запас сил" else 100) xsize 288 ysize 6 left_bar Solid("#91e3cc") right_bar Solid("#354959")
            textbutton "Выпить воды" action Return("drink") text_size 18 padding (14,6)
            hbox:
                spacing 12
                textbutton "Организм" action Return("body12") text_size 18 text_color "#91e3cc" padding (10,6)
                text ("Еда · %d порц."%food) size 16 yalign 0.5
            hbox:
                spacing 6
                textbutton "Карьера и банк" action Return("economy26") text_color "#91e3cc" text_size 17 padding (8,6)
                textbutton "Инвентарь" action Return("bag30") text_color "#91e3cc" text_size 17 padding (8,6)
            text ("Счёт %d ₽ · смен %d"%(bank26,attendance26) if employer26>=0 else "Счёт %d ₽ · смен в кафе %d"%(bank26,shifts)) size 16
            if lease25==0:
                text "Дом родителей · без аренды" size 16 color "#b5cad6"
            else:
                text ("Аренда (день %d) · ≈ %d ₽"%(rentday,forecast25())) size 16 bold True
            if debt>0:
                text "Долг · [debt] ₽" size 16 color "#f1be89"
            $ _hud_goal = active_goal28()
            button:
                xsize 288
                padding (10, 7)
                background Frame("art/ui/btn_dark_idle.webp", 10, 10)
                hover_background Frame("art/ui/btn_dark_hover.webp", 10, 10)
                action Show("quests28")
                vbox:
                    spacing 2
                    text ("Цель · " + _hud_goal["status"]) size 13 color "#ffe08a" bold True
                    text _hud_goal["title"] size 14 color "#edf3f7" xmaximum 268
    frame:
        pos (397,105)
        xysize (847,580)
        background ("#13202ecc" if _room_bg else "#172532")
        vbox:
            spacing 9
            hbox:
                spacing 6
                textbutton "Карта Москвы" action Return("map24") text_color "#91e3cc" text_size 18 padding (12,11)
                textbutton "Новости" action Return("news24") text_size 17 padding (10,12)
                textbutton "Жильё" action Return("housing25") text_size 17 padding (10,12)
                textbutton "Знакомства" action Return("dating25") text_color "#edaabd" text_size 17 padding (10,12)
                if place!=home25():
                    textbutton "Домой" action Return(home25()) sensitive (clock+trip24(home25())<1440) text_size 17 padding (10,12)
                if nearby24>0 and together11(nearby24):
                    textbutton ("Рядом · "+people11[nearby24][0]) action Return("near24") text_size 17 padding (10,12)
                textbutton "Ждать" action Return("wait") text_size 17 padding (10,12)
            hbox:
                spacing 8
                for i,t in enumerate(pages):
                    textbutton t action SetVariable("tab",i) selected (min(tab,len(pages)-1)==i) selected_background "#22534e" text_size 17 padding (10,8)
                textbutton "Примерочная" action Show("closet13") text_size 17 padding (10,8) text_color "#91e3cc"
                textbutton "Психология" action Return("mind") text_size 17 padding (10,8) text_color "#91e3cc"
                text ("Пот %d" % sweat) size 16 color "#a6bbc9" yalign 0.5
            fixed:
                xsize 790
                ysize 94
                text note size 18 yalign 0.5 xmaximum 785
            text (here_title() if tab==0 else ("Занятия  /  опыт за практику","Уход за собой","Общение")[min(tab,3)-1]) size 22 bold True color "#91e3cc"
            hbox:
                viewport id "actions27":
                    xysize (788, 290)
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 9
                        for k,title,info,reason in options_here():
                            button:
                                xsize 788
                                ysize 49
                                action Return(k)
                                sensitive (not reason)
                                fixed:
                                    xysize (750,25)
                                    text title size 19
                                    text (reason or info) xalign 1.0 size 18 color ("#d5a77f" if reason else "#adcbdb") yalign 0.5
                vbar value YScrollValue("actions27") xsize 10 ysize 290 unscrollable "hide" base_bar Solid("#354959") thumb Solid("#91e3cc")

label main_menu:
    call screen main_menu
    return

# Keep the engine's save signature prompts and normal menu confirmations.
screen confirm(message, yes_action, no_action):
    modal True
    zorder 300
    key "game_menu" action no_action
    add Solid("#071322e8")
    frame:
        style "life_frame"
        align (0.5,0.5)
        xsize 760
        vbox:
            spacing 20
            text message size 20 xmaximum 700
            hbox:
                spacing 24
                textbutton "Нет" style "life_button" text_style "life_button_text" action no_action
                textbutton "Да" style "life_button" text_style "life_button_text" action yes_action

screen yesno_prompt(message, yes_action, no_action):
    use confirm(message,yes_action,no_action)

init 999 python:
    if not hasattr(layout, "yesno_prompt"):
        layout.screen_yesno_prompt()
