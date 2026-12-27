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

style dossier_button is edit_button:
    padding (16, 8)
    background Frame("art/ui/btn_dark_idle.webp", 12, 12)
    hover_background Frame("art/ui/btn_dark_hover.webp", 12, 12)
    selected_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_idle_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_hover_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    insensitive_background Frame("art/ui/btn_dark_idle.webp", 12, 12)

style dossier_button_text is edit_button_text:
    size 17
    color "#edf3f7"
    hover_color "#ffffff"
    selected_color "#e0fff3"
    selected_hover_color "#ffffff"
    insensitive_color "#aab8c5"
    xalign 0.5
    text_align 0.5

style dossier_frame is edit_frame:
    background Frame("art/ui/panel_dark.webp", 22, 22)
    padding (16, 14)

style dossier_text is edit_text:
    color "#edf3f7"

screen dossier():
    modal True
    zorder 50
    default section = 0
    style_prefix "dossier"
    add "art/ui/studio_bg_1280.webp"
    add Solid("#09131f99")
    key "game_menu" action Hide("dossier")
    frame:
        align (0.5,0.5)
        xysize (1240,688)
        padding (20, 16)
        background Frame("art/ui/panel_dark.webp", 22, 22)
        vbox:
            spacing 12
            text ("%s, %d   /   %s" % (hero,years,origins[city_id][0])) size 28 bold True color "#f6f3ef"
            hbox:
                spacing 12
                textbutton "Характеристики" action SetScreenVariable("section",0)
                textbutton "Внешность и альбом" action SetScreenVariable("section",1)
                textbutton "Состояние" action Show("condition_panel")
                textbutton "Архетипы" action Show("progress_book")
                textbutton "Закрыть анкету" action Hide("dossier")
            if section==0:
                viewport:
                    id "dossier_scroll_0"
                    xysize (1200, 548)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    spacing 8
                    vscrollbar_xsize 7
                    vscrollbar_unscrollable "hide"
                    vscrollbar_base_bar Solid("#2c3d4e")
                    vscrollbar_thumb Solid("#91b8ae")
                    vscrollbar_hover_thumb Solid("#c2f5e5")
                    vbox:
                        spacing 18
                        hbox:
                            spacing 16
                            frame:
                                xysize (384, 400)
                                padding (19, 20)
                                use dossier_meters("Основа",[(gl_names[k],base(k)) for k in gl_attr[:5]])
                            frame:
                                xysize (384, 400)
                                padding (19, 20)
                                use dossier_meters("Другие характеристики",[(gl_names[k],base(k)) for k in gl_attr[5:]])
                            frame:
                                xysize (384, 400)
                                padding (19, 20)
                                use dossier_meters("Самочувствие",(("Здоровье",health),("Бодрость",gl_sleep),("Сытость",fullness),("Вода",water),("Настроение",mood)))
                        frame:
                            xsize 1184
                            padding (19, 14)
                            vbox:
                                spacing 10
                                text dimensions() size 18 color "#91e3cc" xmaximum 1146
                                text "Здесь показаны базовые уровни. В разделе «Развитие» доступны итоговые значения, опыт, тренировки и все 40 навыков." size 18 color "#edf3f7" xmaximum 1146
            else:
                viewport:
                    id "dossier_scroll_1"
                    xysize (1200, 548)
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    spacing 8
                    vscrollbar_xsize 7
                    vscrollbar_unscrollable "hide"
                    vscrollbar_base_bar Solid("#2c3d4e")
                    vscrollbar_thumb Solid("#91b8ae")
                    vscrollbar_hover_thumb Solid("#c2f5e5")
                    hbox:
                        spacing 16
                        frame:
                            xysize (280, 540)
                            padding (0, 0)
                            background Transform("art/ui/pedestal_dossier_v15.webp", xysize=(280, 540))
                            fixed:
                                xysize (280, 540)
                                for pic, xx, yy in hero_layers16(look16(wear13), hair_id, 238, 524, 21, 4, lingerie=underwear_render171(wear13), stockings=pick_stockings16(wear13), wear=wear13):
                                    add pic pos (xx, yy)
                        vbox:
                            spacing 12
                            frame:
                                xysize (420, 326)
                                padding (18, 14)
                                vbox:
                                    spacing 12
                                    for label_t, val_t in (
                                        ("Рост", height_label16()),
                                        ("Тон кожи", skin_label16()),
                                        ("Цвет глаз", eye_label16()),
                                        ("Форма губ", lip_label16()),
                                        ("Цвет волос", hair_label16()),
                                        ("Причёска", hairstyle_label16()),
                                        ("Любимый образ", traits[6][1][look[6]]),
                                    ):
                                        fixed:
                                            xysize (384,28)
                                            text label_t size 17 color "#c0ced9" yalign 0.5
                                            text val_t size 17 color "#f6f3ef" xalign 1.0 yalign 0.5
                            frame:
                                xysize (420, 202)
                                padding (18, 14)
                                viewport:
                                    xysize (384, 174)
                                    mousewheel True
                                    draggable True
                                    text ("На мне — " + (summary13() or "База")) size 17 color "#91e3cc" xmaximum 384
                        vbox:
                            spacing 12
                            frame:
                                xysize (452, 128)
                                padding (18, 14)
                                vbox:
                                    spacing 12
                                    text chosen_name() size 23 bold True color "#91e3cc"
                                    hbox:
                                        spacing 10
                                        textbutton "Примерочная" action Show("closet13")
                                        textbutton "Редактор персонажа" action Show("creator_modal")
                            frame:
                                xysize (452, 158)
                                padding (18, 14)
                                vbox:
                                    spacing 8
                                    text "Заказы по Москве" color "#91e3cc" size 21 bold True
                                    text ("Выполнено — %d. Базовая ставка — %d ₽." % (gigs,gig_pay())) size 17 color "#edf3f7" xmaximum 416
                                    text ("На сегодня всё" if last_job == day else "Один заказ в базовых локациях вне дома\nс 08:00 до 20:00.") size 16 color "#f9cd9f" xmaximum 416
                            frame:
                                xysize (452, 230)
                                padding (18, 14)
                                vbox:
                                    spacing 7
                                    text "Альбом   /   Моя Москва" color "#91e3cc" size 21 bold True
                                    if len(album) < 3:
                                        text "Глава 1: три снимка для журнала (от 750 ₽)." size 15 color "#edf3f7" xmaximum 416
                                        for i,p in enumerate(("Парк","Арбат","ВДНХ")):
                                            text (("✓   " if p in album else "○   ") + captions[i]) size 17 color ("#91e3cc" if p in album else "#c0ced9")
                                    elif not exhibition28:
                                        text ("Глава 2: выставка с Ильёй (%d/3)." % len(album2_28)) size 15 color "#ffe08a" xmaximum 416
                                        for i,p in enumerate(ALBUM2_SPOTS28):
                                            text (("✓   " if p in album2_28 else "○   ") + ALBUM2_CAPTIONS28[i]) size 15 color ("#91e3cc" if p in album2_28 else "#c0ced9")
                                        if len(album2_28) >= 3:
                                            text "★ Открой выставку на Арбате!" size 15 color "#ffe08a" bold True
                                    else:
                                        text "✓ Обе главы собраны, выставка на Арбате прошла!" size 16 color "#ffe08a" xmaximum 416

screen dossier_meters(heading, pairs):
    vbox:
        spacing 11
        text heading size 21 color "#91e3cc" bold True
        for caption,v in pairs:
            fixed:
                xysize (345,23)
                text caption size 18 color "#edf3f7"
                text str(v) size 18 color "#f6f3ef" xalign 1.0
            bar value v range 100 xsize 345 ysize 5 left_bar Solid("#f0af80" if caption in ("Пот","Боль") else "#91e3cc") right_bar Solid("#354959")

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
