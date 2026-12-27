screen academy():
    style_prefix "edit"
    add Solid("#0d1722")
    key "game_menu" action Return("back")
    $ vis_list28 = visible_skills28(gl_group)
    $ k = gl_pick if gl_pick in vis_list28 else (vis_list28[0] if vis_list28 else "stren")
    $ cost = costxp(k)
    $ progress = gl_points.get(k,0)
    $ time_string = "%02d:%02d" % divmod(clock,60)
    $ locked = academy_limit(k,False)
    $ taken = academy_limit(k,True)
    hbox:
        pos (28,22)
        spacing 24
        text "Развитие" size 30 bold True
        text "[time_string]    /    [money] ₽     •     Сытость [fullness]    •    Вода [water]     •     Силы [gl_last]     •     Решимость [gl_will]" yalign 0.5 size 18
    textbutton "К игре" action Return("back") align (0.975,0.03)
    frame:
        pos (25,81)
        xysize (245,568)
        padding (14,14)
        vbox:
            spacing 4
            text "РАЗДЕЛЫ" size 16 color "#91e3cc"
            for group,keys in gl_groups.items():
                $ gvis28 = visible_skills28(group)
                if gvis28:
                    textbutton group selected (gl_group==group) action Function(gl_choose,group,gvis28[0]) xsize 217 text_size 17 padding (10,5)
            textbutton "Архетипы" action Show("progress_book") xsize 217 text_color "#91e3cc"
            textbutton "Состояние" action Show("condition_panel") xsize 217 text_color "#f9cd9f"
    frame:
        pos (283,81)
        xysize (370,568)
        padding (16,18)
        vbox:
            spacing 12
            text "УРОВЕНЬ   →   ИТОГ" size 16 color "#91e3cc"
            for code in vis_list28:
                button:
                    xysize (336,70)
                    selected (gl_pick==code)
                    action SetVariable("gl_pick",code)
                    padding (10,8)
                    vbox:
                        spacing 4
                        text gl_names[code] size 17
                        text ("%d   →   %d" % (base(code),rating(code))) size 17 color "#91e3cc"
    frame:
        pos (666,81)
        xysize (587,568)
        padding (20,18)
        vbox:
            spacing 11
            hbox:
                spacing 12
                text gl_names[k] size 21 bold True xmaximum 387
                textbutton "Подробнее" action Show("skill_detail26",code26=k) text_size 15 padding (8,4)
            text ("Итог %d    /    Уровень %d" % (rating(k),base(k))) color "#91e3cc"
            text ("Предел уровня" if atcap(k) else "Опыт до следующего уровня    %d / %d"%(progress,cost)) size 17
            bar value progress range cost xsize 540 ysize 6 left_bar Solid("#91e3cc") right_bar Solid("#354959")
            fixed:
                xysize (540,142)
                vbox:
                    spacing 8
                    text gl_notes[k] color "#f9cd9f" size 18 xmaximum 535
                    if k in gl_attr:
                        $ targets = [gl_names[x] for x in gl_skill if k in gl_inputs[x]]
                        text (("Влияет на навыки • " + ", ".join(targets[:6]) + (" и ещё %d" % (len(targets)-6) if len(targets)>6 else "")) if targets else "Тренируется отдельно.") size 17 xmaximum 530
                    else:
                        text gl_formula[k] size 16 xmaximum 530
                    if k=="vball":
                        text "   ".join("%s %d"%(p,v) for p,v in zip(gl_parts,vparts())) size 16 xmaximum 530
            text ("1 час  •  %d сил  •  6 сытости  •  8 воды"%skill_effort26(k)) size 17
            textbutton (locked or "Тренироваться") action Return((k,False)) sensitive (not locked) xsize 535
            text ("Испытание  /  " + gl_tasks[k]) size 18 color "#91e3cc"
            textbutton (taken or exam_title(k)) action Return((k,True)) sensitive (not taken) xsize 535
            text "Испытание расходует 5 решимости. На каждый показатель даётся одна попытка в день." size 16 xmaximum 532
    text gl_message size 16 color "#f9cd9f" pos (30,666) xmaximum 1210

screen condition_panel():
    modal True
    zorder 99
    style_prefix "edit"
    key "game_menu" action Hide("condition_panel")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1160,640)
        vbox:
            spacing 18
            text "Состояние и внешность" size 28 bold True
            hbox:
                spacing 28
                vbox:
                    spacing 19
                    text "Ресурсы" color "#91e3cc" size 22
                    for title,val,lim in (("Здоровье",health*hp_limit()//100,hp_limit()),("Запас сил",gl_last,stam_limit()),("Решимость",gl_will,will_limit())):
                        fixed:
                            xysize (345,26)
                            text title size 18
                            text ("%d / %d"%(val,lim)) xalign 1.0 size 18
                        bar value val range lim xsize 345 ysize 5 left_bar Solid("#91e3cc") right_bar Solid("#354959")
                use meters("Самочувствие",(("Бодрость",gl_sleep),("Боль",gl_pain),("Пот",sweat),("Вода",water),("Сытость",fullness)))
                use meters("Внешность",(("Привлекательность",appearance()),("Кожа",gl_skin),("Волосы",gl_hair),("Зубы",gl_teeth),("Загар",gl_tan)))
            text dimensions() size 19 color "#91e3cc"
            text "Душ освежает волосы и зубы, прогулки дают загар. Отдых восстанавливает силы и решимость. Низкая бодрость и боль замедляют обучение." size 18 xmaximum 1080
            textbutton "Назад" action Hide("condition_panel")

screen skill_detail26(code26):
    modal True
    zorder 120
    style_prefix "edit"
    key "game_menu" action Hide("skill_detail26")
    add Solid("#071322e8")
    frame:
        align (0.5,0.5)
        xysize (960,600)
        padding (32,28)
        vbox:
            spacing 14
            hbox:
                spacing 28
                text gl_names[code26] size 26 color "#91e3cc" bold True
                textbutton "Закрыть" action Hide("skill_detail26") text_size 17
            text ("Уровень %d   ·   До бонусов %d   ·   Поправка %+d   ·   Итог %d"%(base(code26),raw9(code26),mod9(code26),rating(code26))) size 19
            $ remain26=skill_days26(code26)
            text ("Нулевой уровень не снижается." if remain26 is None else "До потери уровня без практики — %d дн. Занятие обновит срок."%remain26) size 17 color "#f9cd9f"
            if code26 in gl_attr:
                $ affect26=[gl_names[x] for x in gl_skill if code26 in gl_inputs[x]]
                text ("Связанные навыки — "+", ".join(affect26) if affect26 else gl_notes[code26]) size 17 xmaximum 874
                text ("До целого очка накоплено %.1f%%."%(skill_carry26.get(code26,0)*100/150.0)) size 16
            else:
                text gl_formula[code26] size 17 xmaximum 875
                if code26!="inhib":
                    text "40% полученного опыта дополнительно делятся поровну между атрибутами. Доли накапливаются до целого очка." size 16 xmaximum 870
                    for a26 in gl_deps[code26]:
                        text ("%s   ·   итог %d   ·   накоплено %.1f%% очка"%(gl_names[a26],rating(a26),skill_carry26.get(a26,0)*100/150.0)) size 16
            text "Последние снижения уровня" color "#91e3cc" size 18 bold True
            if not skill_losses26:
                text "С момента обновления потерь нет." size 16
            for d26,id26,old26 in skill_losses26[:3]:
                text ("День %d   ·   %s   ·   %d → %d"%(d26,gl_names[id26],old26,old26-1)) size 16
