default persona = 3
default inclinations = [0,0,100000,0,0,0,0,0,0,0]
default profile_traits = {}
define arch_keys = ("Bimbo","Prep","Prude","Punk","Goth","Slut","Sport","Career","Domina","Alt")
define arch_names = ("Бимбо","Выпендрёжница","Скромница","Панк","Готка","Шлюха","Спортсменка","Карьеристка","Роковая","Альт")
define arch_colors = ("#ffb5ce","#a9d8ff","#91e3cc","#ffcb87","#c5b3ff","#ff5c8a","#6ee7b7","#7dd3fc","#f43f5e","#c084fc")
define source_scores = (
    (100000,0,0,0,0,0,0,0,0,0),
    (0,0,0,0,100000,0,0,0,0,0),
    (0,0,0,0,0,0,0,0,0,100000),
    (0,0,100000,0,0,0,0,0,0,0),
    (0,0,0,0,0,100000,0,0,0,0),
    (0,0,0,0,0,0,100000,0,0,0),
    (0,0,0,0,0,0,0,100000,0,0),
    (0,0,0,0,0,0,0,0,100000,0),
)
define source_traits = (
    {},
    {"academic_exp":-50},
    {"addictive_personality_exp":2,"addictive_personality":1,"exhibitionist_exp":30,"exhibitionist":1},
    {"academic_exp":500,"academic":3,"nerd_learn_home":5},
    {"exhibitionist_exp":80,"exhibitionist":2},
    {"sport_drive":1},
    {"academic_exp":350,"academic":2,"career_focus":1},
    {"exhibitionist_exp":50,"exhibitionist":1,"domina_aura":1},
)
define path_hints = (
    "Бимбо   +400",
    "Готка   +400",
    "Альт   +400",
    "Скромница   +400",
    "Шлюха   +400",
    "Спортсменка   +400",
    "Карьеристка   +400",
    "Роковая   +400",
)
define types_ru = ("Бимбо","Готка","Альт-девушка","Хорошая девушка","Шлюха","Спортсменка","Карьеристка","Роковая")
define types_accent = ("#ffb5ce","#c5b3ff","#c084fc","#91e3cc","#ff5c8a","#6ee7b7","#7dd3fc","#f43f5e")
define start_focus = (
    ("makupskl","danc","heels","persuas"),
    ("makupskl","heels","artskls","sewng"),
    ("artskls","musicprod","humint","compskl"),
    ("chess","compskl","inhib","danc"),
    ("dancero","dancpol","persuas","heels"),
    ("run","danc","vball","stren"),
    ("compskl","persuas","humint","intel"),
    ("persuas","heels","chrsm","inhib"),
)
init python:
    def select_template(i):
        global persona,inclinations
        persona=i
        inclinations=list(source_scores[i])

    def edit_arch(i,step):
        while len(inclinations)<len(arch_names):
            inclinations.append(0)
        inclinations[i]=min(500000,max(0,inclinations[i]+25000*step))

    def path_label(amount):
        amount=min(500000,amount)
        for limit,title in ((0,"Нет"),(25000,"След"),(50000,"Активный"),(75000,"Слабый"),(100000,"Умеренный"),(125000,"Сильный"),(150000,"Очень сильный"),(200000,"Доминирующий"),(300000,"Интенсивный"),(400000,"Экстремальный"),(500000,"Полный")):
            if amount<=limit: return title


screen score_editor():
    modal True
    zorder 101
    style_prefix "edit"
    key "game_menu" action Hide("score_editor")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1020,665)
        vbox:
            spacing 8
            text "Архетипы (10)   /   [types_ru[persona]]" size 24 bold True
            text "Стартовые значения от 0 до 2 000. Шаг изменения — 100. Тиры: T1 ≥15 (150), T2 ≥40 (400), T3 ≥75 (750)." size 15 color "#a6bbc9"
            for i,title in enumerate(arch_names):
                $ val_i = inclinations[i] if i < len(inclinations) else 0
                fixed:
                    xysize (960,44)
                    text title size 19 color arch_colors[i] ypos 6
                    textbutton "−100" xpos 235 action Function(edit_arch,i,-1) sensitive (val_i>0) text_size 16
                    text str(val_i//250) xpos 365 ypos 6 size 19
                    textbutton "+100" xpos 465 action Function(edit_arch,i,1) sensitive (val_i<500000) text_size 16
                    text ("Тир %d  ·  %s"%(archetype_tier(i),path_label(val_i))) xpos 585 ypos 6 size 16 color "#d4e3ee"
            hbox:
                spacing 30
                textbutton "Сбросить к шаблону" action Function(select_template,persona)
                textbutton "Готово" action Hide("score_editor")

screen progress_book():
    modal True
    zorder 99
    style_prefix "edit"
    default part = 0
    default logpage = 0
    default sub = 0
    key "game_menu" action Hide("progress_book")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1190,668)
        vbox:
            spacing 10
            hbox:
                spacing 12
                textbutton "Архетипы" action SetScreenVariable("part",0)
                textbutton "Все умения" action SetScreenVariable("part",1)
                textbutton "Эффекты и тиры" action SetScreenVariable("part",2)
                textbutton "История" action SetScreenVariable("part",3)
                textbutton "Образ" action Show("clothes9")
                textbutton "События" action Show("scenes9")
                textbutton "Закрыть" action Hide("progress_book")
            if part==0:
                $ ainfo = active_archetype_info()
                $ fset = check_full_set_bonus()
                hbox:
                    spacing 20
                    text ("Активный архетип — %s (Тир %d · %s)"%(ainfo["name"],ainfo["tier"],ainfo["tier_name"])) size 22 bold True color ainfo["color"]
                    if fset["active"]:
                        text ("★ " + fset["label"]) size 17 color "#ffe08a" yalign 0.5
                grid 2 5:
                    spacing 10
                    for i,title in enumerate(arch_names):
                        $ val_i = inclinations[i] if i < len(inclinations) else 0
                        fixed:
                            xysize (545,48)
                            text title color arch_colors[i] size 18 bold True
                            text ("%.1f (очки %d)"%(val_i/250.,val_i//2500)) xpos 185 size 15 color "#d6e4ef"
                            text ("Тир %d · %s"%(archetype_tier(i),path_label(val_i))) xpos 355 size 15 color arch_colors[i]
                            bar value min(val_i,200000) range 200000 xsize 530 ysize 6 ypos 30 left_bar Solid(arch_colors[i]) right_bar Solid("#354959")
                text ("Пороги тиров: T1 ≥15 (37.5k) · T2 ≥40 (100k) · T3 ≥75 (187.5k)   /   Откат %d%%"%withdrawal9()) size 15 color "#a6bbc9"
                hbox:
                    spacing 12
                    text "Сложность" size 16 yalign 0.5
                    for d in range(-2,3):
                        textbutton ("%+d"%d) action SetVariable("difficulty9",d) sensitive difficulty9!=d text_size 15
            elif part==2:
                $ ainfo = active_archetype_info()
                $ fset = check_full_set_bonus()
                $ dcheck = location_dresscode_check(place)
                text ("%s   ·   Тир %d (%s)"%(ainfo["name"],ainfo["tier"],ainfo["tier_name"])) size 24 bold True color ainfo["color"]
                text ("Привлекательность %+d    /    Предрасположенность %+d    /    Возбуждение %d    /    Скидка в бутике −%d%%"%(effect9("appearance"),effect9("disposition"),arousal9,ainfo["discount"])) size 17
                if ainfo["perks"]:
                    text "Активные бонусы тиров:" size 17 bold True color "#91e3cc"
                    for pk in ainfo["perks"]:
                        text ("• " + pk) size 16 color "#efebe8"
                if ainfo["next_perk"]:
                    text ("Следующий тир: " + ainfo["next_perk"]) size 15 color "#a6bbc9"
                if fset["active"]:
                    text ("Цельный сет: " + fset["label"]) size 16 color "#ffe08a"
                text ("Дресс-код (%s): %s — %s"%(dcheck["loc_name"],dcheck["status_ru"],dcheck["reaction"])) size 15 color dcheck["color"] xmaximum 1100
                $ changed=[k for k in gl_names if mod9(k)]
                if not changed:
                    text "До порога активации прямых поправок навыков нет." size 16
                hbox:
                    spacing 35
                    for column in range(2):
                        vbox:
                            xsize 520
                            spacing 4
                            for k in changed[column::2]:
                                text ("%s   %+d"%(gl_names[k],mod9(k))) size 16 color ("#91e3cc" if mod9(k)>0 else "#ffb5ce")
            elif part==3:
                text "Средние значения за семь дней" size 21
                grid 2 5:
                    spacing 6
                    for j,name in enumerate(arch_names):
                        text ("%s    %.2f"%(name,average9(j)/250.)) size 16 xsize 480
                text "Журнал начислений до ограничения шкал" size 19
                hbox:
                    spacing 12
                    textbutton "Новее" action SetScreenVariable("logpage",logpage-1) sensitive logpage>0
                    text ("Страница %d из %d"%(logpage+1,max(1,(len(log9)+5)//6))) size 16 yalign 0.5
                    textbutton "Старее" action SetScreenVariable("logpage",logpage+1) sensitive ((logpage+1)*6<len(log9))
                for d,t,why,vec in list(reversed(log9))[logpage*6:logpage*6+6]:
                    text ("День %d, %02d:%02d   ·   %s   ·   %s"%(d,t//60,t%60,why,score_text9(vec))) size 14 xmaximum 1120
                if not log9:
                    text "Начисления появятся после действий, смены образа и течения времени." size 16
            else:
                hbox:
                    spacing 8
                    for i,(g,_) in enumerate(gl_groups):
                        textbutton g action SetScreenVariable("sub",i) sensitive sub!=i
                $ items=gl_groups[sub][1]
                hbox:
                    spacing 30
                    for column in range(2):
                        vbox:
                            xsize 540
                            spacing 6
                            for k in items[column::2]:
                                $ d=mod9(k)
                                text ("%s   —   %d (база %d%s)"%(gl_names[k],rating(k),base(k),", %+d"%d if d else "")) size 16

screen profile_picker():
    modal True
    zorder 99
    style_prefix "edit"
    key "game_menu" action Hide("profile_picker")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1080,655)
        $ card=city_profiles[persona]
        vbox:
            spacing 14
            text "Шаблон героини   /   выбор архетипа" size 26 bold True
            hbox:
                spacing 24
                vbox:
                    spacing 8
                    xsize 430
                    for i,title in enumerate(types_ru):
                        button:
                            xsize 420
                            action Function(select_template,i)
                            hbox:
                                spacing 12
                                text title bold (persona==i) size 18 color types_accent[i]
                                text path_hints[i] size 14 yalign 0.5
                vbox:
                    spacing 10
                    xsize 540
                    text types_ru[persona] bold True size 26 color types_accent[persona]
                    text ("Настроение %d    /    Макс. воля %d"%(card["mood"],card["willpowermax"])) size 19
                    hbox:
                        spacing 12
                        textbutton "Изменить очки архетипов" action Show("score_editor")
                        textbutton "Характер" action Show("personality10")
                    text "Базовые характеристики и стартовые акценты:" size 18 color "#91e3cc"
                    hbox:
                        spacing 28
                        for group in (("intel","sprt","chrsm","stren"),start_focus[persona]):
                            vbox:
                                spacing 6
                                for k in group:
                                    text ("%s  %d"%(gl_names[k],card[k])) size 17
                    text "После старта игры умения растут через практику, а архетипы открывают тиры (T1/T2/T3), бонусы дохода, скидки и реакции NPC." size 15 xmaximum 520 color "#a6bbc9"
            textbutton "Готово" action Hide("profile_picker")
