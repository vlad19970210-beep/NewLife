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
        xsize 630
        spacing 18
        text "НОВАЯ ЖИЗНЬ" kerning 5 size 50 bold True xalign 0.5
        text "Москва     /     Симулятор жизни     /     [config.version]" xalign 0.5 color "#91e3cc"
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
    default slice25=0
    style_prefix "life"
    add Solid("#0d1722")
    key "game_menu" action Show("slots",writing=True)
    $ now = "%02d:%02d" % divmod(clock,60)
    $ wd = weekdays[(day-1)%7]
    $ debt = due()
    $ rentday = day + 7 - (day-1)%7
    hbox:
        pos (36,28)
        spacing 10
        text "День [day] · [wd]  [now]" size 18 bold True xsize 257 yalign 0.5
        text "[money] ₽" size 18 color "#91e3cc" xsize 150 yalign 0.5
        textbutton "Развитие" action Return("academy") text_color "#91e3cc" text_size 19 padding (12,12)
        textbutton ("Люди"+(" · "+str(len(promises11)) if promises11 else "")) action Return("social") text_color "#f7cf9f" text_size 19 padding (12,12)
        textbutton "Анкета" action Show("dossier") text_size 19 padding (12,12)
        textbutton "Сохранить" action Show("slots",writing=True) text_size 19 padding (12,12)
        textbutton "Загрузить" action Show("slots",writing=False) text_size 19 padding (12,12)
        textbutton "В меню" action MainMenu(confirm=True) text_size 19 padding (12,12)
        textbutton "Выход" action Quit(confirm=True) text_size 19 padding (12,12)
    frame:
        pos (36,105)
        xysize (340,580)
        vbox:
            spacing 7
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
            textbutton "Карьера и банк" action Return("economy26") text_color "#91e3cc" text_size 18 padding (10,6)
            text ("Счёт · %d ₽"%bank26) size 16 color "#a6bbc9"
            text ("Смен за неделю · %d"%attendance26 if employer26>=0 else "Смен в кафе · %d"%shifts) size 16
            text ("Дом родителей" if lease25==0 else "Аренда   /   день [rentday]") bold True
            text ("К оплате ≈ %d ₽"%forecast25()) size 17
            text "Долг   ·   [debt] ₽" color "#f1be89"
    frame:
        pos (397,105)
        xysize (847,580)
        vbox:
            spacing 7
            hbox:
                spacing 6
                textbutton "Карта Москвы" action Return("map24") text_color "#91e3cc" text_size 18 padding (9,9)
                textbutton "Новости" action Return("news24") text_size 17 padding (8,9)
                textbutton "Жильё" action Return("housing25") text_size 17 padding (8,9)
                textbutton "Знакомства" action Return("dating25") text_color "#edaabd" text_size 17 padding (8,9)
                if place!=home25():
                    textbutton "Домой" action Return(home25()) sensitive (clock+trip24(home25())<1440) text_size 17 padding (8,9)
                if nearby24>0 and together11(nearby24):
                    textbutton ("Рядом · "+people11[nearby24][0]) action Return("near24") text_size 17 padding (8,9)
                textbutton "Ждать" action Return("wait") text_size 17 padding (8,9)
            hbox:
                spacing 8
                for i,t in enumerate(pages):
                    textbutton t action SetVariable("tab",i) selected_background "#22534e" text_size 17 padding (10,8)
                textbutton "Психология" action Return("mind") text_size 17 padding (10,8) text_color "#91e3cc"
                text ("Пот %d" % sweat) size 16 color "#a6bbc9" yalign 0.5
            $ brief = " ".join(note.split())
            fixed:
                xysize (797,74)
                if len(brief)>125:
                    text (brief[:125].rsplit(" ",1)[0]+"…") size 17 yalign 0.5 xmaximum 625 layout "greedy"
                    textbutton "Читать всё" action Show("city_message",body=note) align (1.0,0.5) text_size 17 text_color "#91e3cc"
                else:
                    text brief size 18 yalign 0.5 xmaximum 790
            $ opts25=options_here()
            $ p25=min(slice25,max(0,(len(opts25)-1)//5))
            hbox:
                spacing 8
                if len(opts25)>5:
                    textbutton "‹" action SetScreenVariable("slice25",p25-1) sensitive (p25>0) padding (8,1)
                    text ("%d/%d"%(p25+1,(len(opts25)+4)//5)) size 16 yalign 0.5
                    textbutton "›" action SetScreenVariable("slice25",p25+1) sensitive ((p25+1)*5<len(opts25)) padding (8,1)
                text (here_title() if tab==0 else ("Занятия  /  опыт за практику","Уход за собой","На мне  /  "+summary13(),"Общение")[tab-1]) size 19 xmaximum 797 bold True color "#91e3cc"
            if tab in (2,3):
                hbox:
                    spacing 12
                    textbutton "Мои вещи" action Show("closet13") text_size 17 text_color "#91e3cc"
                    textbutton "Образ из Girl Life" action Show("clothes9") text_size 17
            for k,title,info,reason in opts25[p25*5:p25*5+5]:
                button:
                    xsize 797
                    ysize 44
                    padding (17,9)
                    action Return(k)
                    sensitive (not reason)
                    fixed:
                        xysize (758,25)
                        text title size 18
                        text (reason or info) xalign 1.0 size 17 color ("#d5a77f" if reason else "#adcbdb") yalign 0.5

init python:
    def city_pages283(body):
        import textwrap
        lines = textwrap.wrap(" ".join(body.split()), width=49)
        return ["\n".join(lines[i:i+9]) for i in range(0,len(lines),9)] or [""]

screen city_message(body):
    default current283 = 0
    $ pages283 = city_pages283(body)
    modal True
    zorder 150
    style_prefix "life"
    key "game_menu" action Hide("city_message")
    add Solid("#071322ed")
    frame:
        align (0.5,0.5)
        xsize 880
        vbox:
            spacing 18
            text "Последнее событие" size 26 color "#91e3cc" bold True
            fixed:
                xysize (825,368)
                text pages283[current283] size 20 xmaximum 815 line_spacing 4
            hbox:
                spacing 18
                if len(pages283)>1:
                    textbutton "Назад" action SetScreenVariable("current283",current283-1) sensitive (current283>0)
                    text ("%d / %d"%(current283+1,len(pages283))) yalign 0.5
                    textbutton "Далее" action SetScreenVariable("current283",current283+1) sensitive (current283+1<len(pages283))
                textbutton "К игре" action Hide("city_message")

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

translate None strings:
    old "Are you sure you want to quit?"
    new "Выйти из игры? Несохранённые изменения пропадут."
    old "Are you sure you want to return to the main menu?\nThis will lose unsaved progress."
    new "Вернуться в главное меню?\nНесохранённые изменения пропадут."
    old "Loading will lose unsaved progress.\nAre you sure you want to do this?"
    new "Загрузить сохранение?\nНесохранённые изменения пропадут."
    old "Are you sure you want to overwrite your save?"
    new "Перезаписать сохранение?"
