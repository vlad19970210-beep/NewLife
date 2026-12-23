style edit_button is life_button:
    padding (14,7)
    selected_background "#22534e"
style edit_button_text is life_button_text:
    size 19
    selected_color "#adffe1"
style edit_frame is life_frame
style edit_text is life_text
style edit_input is input:
    color "#91e3cc"
    size 24

screen editor():
    use creator_ui(in_game=False)

init python:
    def dossier_wear284():
        # Never include an uncommitted shop preview or the hide-coat toggle.
        result = list(wear13)
        if not madeup:
            result[11] = -1
        return result

screen dossier():
    modal True
    zorder 50
    default section = 0
    style_prefix "edit"
    add Solid("#071322ef")
    key "game_menu" action Hide("dossier")
    frame:
        align (0.5,0.5)
        xysize (1170,626)
        vbox:
            spacing 12
            hbox:
                spacing 26
                text ("%s, %d   /   %s" % (hero,years,"Москва" if neutral22 else origins[city_id][0])) size 27 bold True
                if sandbox22:
                    textbutton "Песочница" action [Function(begin22,True),Show("workshop22",live=True)] text_size 16 text_color "#91e3cc"
            hbox:
                spacing 15
                textbutton "Характеристики" action SetScreenVariable("section",0)
                textbutton "Внешность и альбом" action SetScreenVariable("section",1)
                textbutton "Состояние" action Show("condition_panel")
                textbutton "Архетипы" action Show("progress_book")
                textbutton "Закрыть анкету" action Hide("dossier")
            if section==0:
                hbox:
                    spacing 35
                    use meters("Основа",[(gl_names[k],base(k)) for k in gl_attr[:5]])
                    use meters("Другие характеристики",[(gl_names[k],base(k)) for k in gl_attr[5:]])
                    use meters("Самочувствие",(("Здоровье",health),("Бодрость",gl_sleep),("Сытость",fullness),("Вода",water),("Настроение",mood)))
                text dimensions() size 18 color "#91e3cc"
                text "Здесь показаны базовые уровни. В разделе «Развитие» доступны итоговые значения, опыт, тренировки и все 40 навыков." size 18 xmaximum 1100
            else:
                $ worn284 = dossier_wear284()
                hbox:
                    spacing 24
                    fixed:
                        xysize (205,452)
                        add Solid("#fffefe") xysize (205,452)
                        for pic, xx, yy in hero_layers16(look16(worn284), hair_id, 192, 424, 6, 27, lingerie=underwear_render171(worn284), stockings=pick_stockings16(worn284), wear=worn284):
                            add pic pos (xx, yy)
                    vbox:
                        xsize 423
                        spacing 10
                        text "Внешность" color "#91e3cc" size 23
                        for label_t, val_t in (
                            ("Рост", height_label16()),
                            ("Телосложение", build_label16()),
                            ("Форма тела", shape_label16()),
                            ("Тон кожи", skin_label16()),
                            ("Цвет глаз", eye_label16()),
                            ("Форма губ", lip_label16()),
                            ("Цвет волос", hair_label16()),
                            ("Причёска", hairstyle_label16(V18_ITEMS.get(worn284[10],{}).get("code"))),
                            ("Любимый образ", traits[6][1][look[6]]),
                        ):
                            fixed:
                                xysize (420,23)
                                text label_t size 18 color "#a6bbc9"
                                text val_t size 18 xalign 1.0
                        text (("На мне — " if use13 else "В примерочной — ") + (" + ".join(pieces13[j][0] for j in worn284[:4] if j>=0) or "База")) size 18 color "#91e3cc" xmaximum 420
                        if not use13:
                            text ("Активный образ — " + summary13()) size 16 color "#efd2a8" xmaximum 420
                    vbox:
                        xsize 440
                        spacing 10
                        hbox:
                            spacing 8
                            textbutton "Примерочная" action Show("closet13") text_size 17
                            textbutton "Редактор персонажа" action Show("creator_modal") text_size 17
                        text "Заказы по Москве" color "#91e3cc" size 23
                        text ("Выполнено — %d. Базовая ставка — %d ₽." % (gigs,gig_pay())) size 18
                        text ("На сегодня всё" if last_job == day else "Один заказ в любой локации вне дома с 08:00 до 20:00.") size 18 color "#f9cd9f" xmaximum 435
                        text "Альбом   /   Моя Москва" color "#91e3cc" size 23
                        text "Собери три снимка для журнала и получи от 750 ₽." size 17 xmaximum 435
                        for i,p in enumerate(("Парк","Арбат","ВДНХ")):
                            text (("✓   " if p in album else "○   ") + captions[i]) size 19 color ("#91e3cc" if p in album else "#a6bbc9")

screen meters(heading, pairs):
    vbox:
        spacing 11
        text heading size 21 color "#91e3cc" bold True
        for caption,v in pairs:
            fixed:
                xysize (345,23)
                text caption size 18
                text str(v) size 18 xalign 1.0
            bar value v range 100 xsize 345 ysize 5 left_bar Solid("#f0af80" if caption in ("Пот","Боль") else "#91e3cc") right_bar Solid("#354959")
