# Grok 4539982 · адаптация к гардеробу 0.47. Без состояния примерочной.
screen active_hud():
    modal True
    zorder 100
    style_prefix "life"
    key "game_menu" action Hide("active_hud")
    add Solid("#071322df")
    frame:
        align (0.5, 0.5)
        xysize (680, 612)
        padding (24, 24)
        background "#132232"
        fixed:
            fixed:
                xysize (256, 558)
                if worn46:
                    vbox:
                        align (0.5, 0.5)
                        spacing 12
                        text "Надето" size 18 color "#91e3cc"
                        text garment46(worn46) size 21 xmaximum 240
                        text "Для этого наряда пока нет изображения." size 16 color "#adc6d0" xmaximum 230
                else:
                    $ _layers = active_layers46()
                    for image_hud, x_hud, y_hud in hero_layers16(look16(_layers), x=0, y=0, wear=_layers, lingerie=underwear_render171(_layers), stockings=pick_stockings16(_layers)):
                        add image_hud pos (x_hud, y_hud)
            vbox:
                pos (300, 36)
                spacing 16
                text "Текущий образ" size 28 bold True
                text ("День %d · %02d:%02d" % (day, clock//60, clock%60)) size 18 color "#adc6d0"
                null height 8
                for title_hud, val_hud, cap_hud, tint_hud in (("Сытость", fullness, 100, "#efd2a8"), ("Вода", water, 100, "#91e3cc"), ("Запас сил", gl_last, stam_limit(), "#abeedd"), ("Пот", sweat, 100, "#c9b6e8")):
                    fixed:
                        xysize (292, 25)
                        text title_hud size 18
                        text str(val_hud) size 18 xalign 1.0 color tint_hud
                    bar value val_hud range cap_hud xsize 292 ysize 7 left_bar Solid(tint_hud) right_bar Solid("#354959")
                null height 18
                textbutton "Закрыть образ" action Hide("active_hud") text_size 18
