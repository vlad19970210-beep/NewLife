default hidecoat15 = False
default owned15 = []
default preview15 = -1
default category15 = 0
default filter15 = -1
default underwear15 = False
default store15 = 0
define labels15 = ("Все","Бимбо","Преппи","Скромн.","Панк","Готка","Шлюха","Роковая","Альт")
define marks15 = ("Bimbo","Prep","Prude","Punk","Goth","Slut","Domina","Alt")
init python:
    def browse15(k):
        global category15,preview15,underwear15
        category15=k
        preview15=-1
        underwear15=k in (4,5)

    def filter_by15(i):
        global filter15,preview15
        filter15=i
        preview15=-1

    def item_lock15(j):
        if j in owned15: return ""
        req = vip_items15.get(j)
        if not req: return ""
        key, min_tier = req
        if archetype_tier(key) < min_tier:
            return "Нужен Тир %d (%s)" % (min_tier, tags13.get(key, key))
        return ""

    def item_price15(j):
        if j in owned15: return 0
        base_p = raw15[j][4]
        if base_p <= 0: return 0
        info = active_archetype_info()
        if info["discount"] > 0 and raw15[j][3] == info["key"]:
            return max(1, int(round(base_p * (100 - info["discount"]) / 100.0)))
        return base_p

    def cards15():
        return [j for j,r in enumerate(raw15) if r[1]==category15 and (filter15<0 or r[3]==marks15[filter15]) and (store15==0 or (store15==1 and j in owned15) or (store15==2 and j not in owned15 and r[4]<500) or (store15==3 and j not in owned15 and r[4]>=500))]

    def fit15(j):
        global preview15,memo13
        global underwear15
        underwear15=category15 in (4,5)
        global hidecoat15
        if category15 in (1,3): hidecoat15=True
        preview15=j
        memo13=""

    def market_preview46():
        return bool(worn46 and (preview15<0 or pieces13[preview15][1] not in (1,2,3)))

    def wearing15():
        r=list(wear13)
        if hidecoat15 and category15!=0: r[0]=-1
        if not madeup: r[11]=-1
        if preview15>=0:
            slot=pieces13[preview15][1]
            if slot==3: r[1]=r[2]=-1
            if slot in (1,2) and r[3]>=0:
                r[3]=-1
                r[1:3]=sets13[city_id][1:3]
            if slot in (6,7): r[13-slot]=-1
            r[slot]=preview15
        return r

    def commit15():
        global preview15,money,memo13
        j=preview15
        if j<0: return
        if item_lock15(j): return
        cost=item_price15(j)
        if not can_afford26(cost): return
        if j not in owned15:
            spend_any26(cost)
            owned15.append(j)
        choose13(j)
        if cost: memo13="Куплено за %d ₽. "%cost+memo13
        preview15=-1

    def change15(i):
        global hidecoat15
        hidecoat15=False
        global preview15,wear13,underwear15
        preview15=-1
        underwear15=False
        if i<0: restore13(-1)
        else:
            request_set171(presets15[i], styles15[i])
    def off15():
        global preview15
        preview15=-1
        remove13(order15[category15])

    def exit15():
        global preview15,underwear15,memo13
        preview15=-1
        underwear15=False
        memo13=""

style studio_button is edit_button:
    padding (8,5)
    background Frame("art/ui/btn_dark_idle.webp", 12, 12)
    hover_background Frame("art/ui/btn_dark_hover.webp", 12, 12)
    selected_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_idle_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_hover_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    insensitive_background Frame("art/ui/btn_dark_idle.webp", 12, 12)
style studio_button_text is edit_button_text:
    size 14
    color "#f6f3ef"
    insensitive_color "#aab8c5"
    hover_color "#ffe0ae"
screen closet13():
    zorder 130
    modal True
    style_prefix "studio"
    default piercing_mode13 = False
    default catpage171 = 0
    on "show" action [SetScreenVariable("piercing_mode13", False), Function(browse15,0),Function(filter_by15,-1),SetVariable("store15",0)]
    on "hide" action [SetVariable("hidecoat15",False),Function(exit15)]
    key "game_menu" action Hide("closet13")
    add "art/ui/studio_bg_1280.webp"
    $ ainfo = active_archetype_info()
    $ equipped46 = active_layers46()
    $ w_now = active_layers46(wearing15()) if market_preview46() else wearing15()
    $ fset = check_full_set_bonus(w_now,market_preview46())
    text "Примерочная" pos (26,16) size 24 bold True color "#f6f3ef"
    hbox:
        pos (235,18)
        spacing 6
        for i,n in enumerate(("Каталог","Мой шкаф","Маркет · до 499 ₽","Бутик · от 500 ₽")):
            textbutton n action [SetScreenVariable("catpage171",0),SetVariable("store15",i),SetVariable("preview15",-1)] selected (i==store15)
    text ("%s (T%d)%s   ·   %d ₽"%(ainfo["name"],ainfo["tier"],(" · −%d%%"%ainfo["discount"] if ainfo["discount"] else ""),money)) pos (740,22) color "#a6f1d4" size 15
    textbutton "Редактор" pos (1058,18) action Show("creator_modal")
    textbutton "К игре" pos (1168,18) action Hide("closet13")
    add "art/ui/pedestal_atelier.webp" pos (26,68)
    if category15!=0 and not underwear15 and wear13[0]>=0:
        textbutton ("Показать куртку" if hidecoat15 else "Скрыть куртку") pos (1110,68) action ToggleVariable("hidecoat15") text_size 13
    for item16,ix16,iy16 in studio16():
        add item16 pos (ix16,iy16-8)
    if underwear15:
        text "Комплект белья" xpos 157 xanchor 0.5 ypos 612 color "#362c32" size 15
    elif category15 in (11,12):
        text "Образец из салона" xpos 157 xanchor 0.5 ypos 94 color "#362c32" size 20
        text "Образец на модели" xpos 157 xanchor 0.5 ypos 558 color "#504550" size 16
    textbutton "Увеличить образ" xpos 157 xanchor 0.5 ypos 642 text_color "#a8ddcf" action Show("zoom16")
    button:
        pos (26,68)
        xysize (262,566)
        background None
        hover_background None
        action Show("zoom16")
    vbox:
        pos (300,68)
        spacing 3
        for k,n in enumerate(cats15):
            textbutton n xsize 179 ysize 33 selected ((not piercing_mode13) and category15==k) action [SetScreenVariable("piercing_mode13", False), SetScreenVariable("catpage171",0), Function(browse15,k)]
        textbutton "Пирсинг" xsize 179 ysize 33 selected piercing_mode13 action [SetScreenVariable("piercing_mode13", True), SetVariable("preview15",-1)]
        textbutton ("Весь образ" if underwear15 else "Показать бельё") xsize 179 ysize 33 action ToggleVariable("underwear15")
        textbutton "Стартовый образ" action Function(change15,-1) xsize 179 ysize 33
    if piercing_mode13:
        frame:
            pos (492, 66)
            xysize (760, 446)
            padding (18, 16)
            background Frame("art/ui/panel_dark.webp", 22, 22)
            vbox:
                spacing 14
                hbox:
                    spacing 12
                    text "Пирсинг (бесплатная смена)" size 20 bold True color "#f6f3ef" yalign 0.5
                    textbutton "Увеличить образ" action Show("zoom16") text_size 14
                    textbutton ("Показать бельё" if not underwear15 else "Весь образ") action ToggleVariable("underwear15") text_size 14
                text ("Пирсинг лица (8):  " + mv3_face_piercing_label()) size 15 bold True color "#91e3cc"
                grid 3 3:
                    spacing 8
                    textbutton "Нет" xsize 232 ysize 40 selected (mv3_face_piercing == "") action SetVariable("mv3_face_piercing", "")
                    for pk, plbl, _pp in MV3_FACE_PIERCINGS:
                        textbutton plbl xsize 232 ysize 40 selected (mv3_face_piercing == pk) action SetVariable("mv3_face_piercing", pk)
                text ("Пирсинг пупка (4):  " + mv3_navel_piercing_label()) size 15 bold True color "#91e3cc"
                grid 3 2:
                    spacing 8
                    textbutton "Нет" xsize 232 ysize 40 selected (mv3_navel_piercing == "") action SetVariable("mv3_navel_piercing", "")
                    for pk, plbl, _pp in MV3_NAVEL_PIERCINGS:
                        textbutton plbl xsize 232 ysize 40 selected (mv3_navel_piercing == pk) action SetVariable("mv3_navel_piercing", pk)
                    null
                text "Подсказка: пирсинг пупка надет под верхнюю одежду — его видно в белье и кроп-топах." size 13 color "#efd2a8"
    else:
        vbox:
            pos (492,66)
            spacing 4
            hbox:
                spacing 5
                for i in range(5):
                    textbutton labels15[i] selected (filter15==i-1) action [SetScreenVariable("catpage171",0),Function(filter_by15,i-1)]
            hbox:
                spacing 5
                for i in range(5, len(labels15)):
                    textbutton labels15[i] selected (filter15==i-1) action [SetScreenVariable("catpage171",0),Function(filter_by15,i-1)]
        $ available=cards15()
        if not available:
            text "Здесь нет вещей с такими фильтрами." pos (504,185) color "#e8dbc9" size 18
            textbutton "Показать все" pos (504,229) action [SetVariable("store15",0),Function(filter_by15,-1)]
        $ last171 = max(0,(len(available)-1)//15)
        $ current171 = min(catpage171,last171)
        if last171:
            hbox:
                xpos 1248
                xanchor 1.0
                ypos 100
                spacing 8
                textbutton "← Назад" text_size 13 sensitive (current171>0) action SetScreenVariable("catpage171",current171-1)
                text ("%d / %d"%(current171+1,last171+1)) size 14 yalign 0.5
                textbutton "Ещё →" text_size 13 sensitive (current171<last171) action SetScreenVariable("catpage171",current171+1)
        for i,j in enumerate(available[current171*15:current171*15+15]):
            $ p_j = item_price15(j)
            $ lock_j = item_lock15(j)
            $ b_txt, b_col = item_arch_badge171(j)
            button:
                pos (492+i%5*153,134+i//5*118)
                xysize (146,112)
                padding (0,0)
                background ("art/ui/card_preview.webp" if preview15==j else "art/ui/card_idle.webp" if j not in equipped46 else "art/ui/card_worn.webp")
                hover_background "art/ui/card_hover.webp"
                action Function(fit15,j)
                fixed:
                    add cloth16(j,128,68,True) xpos 9 ypos 2
                    if b_txt:
                        frame:
                            xpos 143
                            xanchor 1.0
                            ypos 3
                            padding (5,1)
                            background Solid("#101b29dc")
                            text b_txt size 10 bold True color b_col
                    text raw15[j][0] xalign 0.5 ycenter 79 xmaximum 142 text_align 0.5 size (10 if len(raw15[j][0])>16 else 12) color "#172839" bold True
                    text ("Надето" if j in equipped46 and (use13 or worn46) else "В шкафу" if j in owned15 else ("VIP · Тир 2" if lock_j else "%d ₽"%p_j)) xalign 0.5 ypos 90 size (10 if lock_j else 12) color ("#a3412a" if lock_j else "#396059")
        $ cur=order15[category15]
        $ price=item_price15(preview15) if preview15>=0 else 0
        $ p_lock=item_lock15(preview15) if preview15>=0 else ""
        $ pb_txt, pb_col = item_arch_badge171(preview15) if preview15>=0 else ("", "")
        hbox:
            pos (492,490)
            spacing 8
            if preview15>=0:
                text (raw15[preview15][0]+(" · "+pb_txt if pb_txt else "")) size 14 color (pb_col or "#91e3cc") yalign 0.5
                textbutton ("Купить и надеть · %d ₽"%price if price else "Надеть") sensitive (not p_lock and can_afford26(price)) action Function(commit15)
                textbutton "Отменить" action SetVariable("preview15",-1)
                if p_lock:
                    text p_lock size 14 color "#ffb998" yalign 0.5
                elif not can_afford26(price):
                    text "Мало ₽" size 14 color "#ffb998" yalign 0.5
            else:
                text (garment46(worn46) if worn46 and cur in (1,2,3) else raw15[wear13[cur]][0] if wear13[cur]>=0 else "Не надето") size 15 color "#91e3cc" yalign 0.5
                if cur in (0,6,7,8,9,11) and wear13[cur]>=0:
                    textbutton "Снять" action Function(off15)
                text (memo13 or ("Бельё показано отдельно." if underwear15 else "Выбери карточку для примерки.")) size 14 yalign 0.5 color "#efd2a8" xmaximum 420
    # Active outfit archetype stat bonuses + Full-set bonus + Live Location Dress-Code reactions strip
    $ ob_txt = outfit_arch_bonus_text171(w_now)
    text ("Бонус образа: " + ob_txt if ob_txt else "Бонус образа: нет бонусов архетипа") pos (492,523) size 14 bold bool(ob_txt) color ("#a6f1d4" if ob_txt else "#9fb3c3") xmaximum 760
    if fset["active"]:
        text ("★ " + fset["label"]) pos (492,544) size 13 bold True color "#ffe08a"
    else:
        text "Совет: подбери одежду, бельё и чулки в одном стиле архетипа для бонуса цельного сета." pos (492,544) size 13 color "#bdcad5"
    hbox:
        pos (492,564)
        spacing 12
        for loc_k, loc_short in (("club","Клуб"),("office","Офис"),("university","Универ"),("cafe","Кафе")):
            $ dc = location_dresscode_check(loc_k, w_now,market_preview46())
            text ("%s: %s"%(loc_short, dc["status_ru"])) size 13 color dc["color"]
    text ("Сейчас надето: %s. На модели показан образ примерочной."%garment46(worn46) if worn46 else "Готовые образы (8 архетипов):") pos (492,585) size 13 color "#a4bfce"
    hbox:
        pos (492,605)
        spacing 5
        for i in range(len(styles15)):
            textbutton styles15[i] action Function(change15,i) text_size 13
    hbox:
        pos (492,646)
        spacing 6
        for i in range(3):
            textbutton ("Сохранить %d"%(i+1)) action Function(save13,i) sensitive (preview15<0 and use13 and not worn46) text_size 13
            textbutton ("Надеть %d"%(i+1)) action [SetVariable("preview15",-1),SetVariable("underwear15",False),Function(restore13,i)] sensitive (favorites13[i]!=None) text_size 13
