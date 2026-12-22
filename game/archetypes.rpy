default persona = 3
default inclinations = [0,0,100000,0,0]
default profile_traits = {}
define arch_names = ("Бимбо","Выпендрёжница","Скромница","Панк","Готка")
define arch_colors = ("#ffb5ce","#a9d8ff","#91e3cc","#ffcb87","#c5b3ff")
define source_scores = ((100000,0,0,0,0),(0,0,0,0,100000),(0,0,0,0,0),(0,0,100000,0,0))
define source_traits = ({},{"academic_exp":-50},{"addictive_personality_exp":2,"addictive_personality":1,"exhibitionist_exp":30,"exhibitionist":1},{"academic_exp":500,"academic":3,"nerd_learn_home":5})
define path_hints = ("Бимбо   +400","Готка   +400","Без начальных очков архетипов","Скромница   +400")
define types_ru = ("Бимбо","Готка","Альт-девушка","Хорошая девушка")
define types_accent = ("#ffb5ce","#c5b3ff","#ffcb87","#91e3cc")
define start_focus = (("makupskl","danc","heels","persuas"),("makupskl","heels","artskls","sewng"),("run","humint","persuas","danc"),("chess","compskl","inhib","danc"))
init python:
    def select_template(i):
        global persona,inclinations
        persona=i
        inclinations=list(source_scores[i])

    def edit_arch(i,step):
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
        xysize (960,600)
        vbox:
            spacing 18
            text "Архетипы   /   [types_ru[persona]]" size 27 bold True
            text "Стартовые значения от 0 до 2 000. Шаг изменения — 100." size 18
            for i,title in enumerate(arch_names):
                fixed:
                    xysize (900,58)
                    text title size 22 color arch_colors[i] ypos 8
                    textbutton "−100" xpos 260 action Function(edit_arch,i,-1) sensitive inclinations[i]>0
                    text str(inclinations[i]//250) xpos 415 ypos 8 size 21
                    textbutton "+100" xpos 530 action Function(edit_arch,i,1) sensitive inclinations[i]<500000
                    text path_label(inclinations[i]) xpos 665 ypos 8 size 18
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
        xysize (1190,662)
        vbox:
            spacing 14
            hbox:
                spacing 12
                textbutton "Архетипы" action SetScreenVariable("part",0)
                textbutton "Все умения" action SetScreenVariable("part",1)
                textbutton "Эффекты" action SetScreenVariable("part",2)
                textbutton "История" action SetScreenVariable("part",3)
                textbutton "Образ" action Show("clothes9")
                textbutton "События" action Show("scenes9")
                textbutton "Закрыть" action Hide("progress_book")
            if part==0:
                text ("Активный архетип — "+title9()) size 25 bold True color types_accent[persona]
                for i,title in enumerate(arch_names):
                    fixed:
                        xysize (1120,60)
                        text title color arch_colors[i] size 22 bold True
                        text ("%.3f"%(inclinations[i]/250.)) xpos 365 size 20
                        text ("Уровень %d   ·   %s"%(level9(i),path_label(inclinations[i]))) xpos 700 size 20
                        bar value min(inclinations[i],threshold9()*10) range (threshold9()*10) xsize 1100 ysize 6 ypos 38 left_bar Solid(arch_colors[i]) right_bar Solid("#354959")
                text ("Активация от %d   /   Полная сила при %d   /   Откат %d%%"%(threshold9()//250,threshold9()//25,withdrawal9())) size 18
                text "Шкала показывает рост до полной силы. Сверх неё очки продолжают накапливаться." size 17 color "#a6bbc9"
                hbox:
                    spacing 12
                    text "Сложность" size 18 yalign 0.5
                    for d in range(-2,3):
                        textbutton ("%+d"%d) action SetVariable("difficulty9",d) sensitive difficulty9!=d
            elif part==2:
                text title9() size 25 bold True
                text ("Привлекательность %+d    /    Предрасположенность %+d    /    Возбуждение %d"%(effect9("appearance"),effect9("disposition"),arousal9)) size 19
                $ changed=[k for k in gl_names if mod9(k)]
                if not changed:
                    text "До порога активации поправок нет."
                hbox:
                    spacing 35
                    for column in range(2):
                        vbox:
                            xsize 520
                            spacing 6
                            for k in changed[column::2]:
                                text ("%s   %+d"%(gl_names[k],mod9(k))) size 18 color ("#91e3cc" if mod9(k)>0 else "#ffb5ce")
                text "Показаны прямые поправки. Изменения базовых характеристик также влияют на зависимые навыки." size 17 xmaximum 1050
            elif part==3:
                text "Средние значения за семь дней" size 23
                for j,name in enumerate(arch_names):
                    text ("%s    %.3f"%(name,average9(j)/250.)) size 17
                text "Журнал начислений до ограничения шкал" size 21
                hbox:
                    spacing 12
                    textbutton "Новее" action SetScreenVariable("logpage",logpage-1) sensitive logpage>0
                    text ("Страница %d из %d"%(logpage+1,max(1,(len(log9)+5)//6))) size 16 yalign 0.5
                    textbutton "Раньше" action SetScreenVariable("logpage",logpage+1) sensitive (logpage+1)*6<len(log9)
                if not log9:
                    text "Изменений ещё нет."
                for dy,tm,reason,vec in list(reversed(log9))[logpage*6:logpage*6+6]:
                    text ("День %d   %02d:%02d   %s   ·   %s"%(dy,tm//60,tm%60,reason,score_text9(vec))) size 16 xmaximum 1090
            elif part==1:
                hbox:
                    spacing 18
                    textbutton "Умения 1–20" action SetScreenVariable("sub",0)
                    textbutton "Умения 21–40" action SetScreenVariable("sub",1)
                    text "Базовый уровень → итог с учётом характеристик" size 17 yalign 0.5
                hbox:
                    spacing 50
                    for column in range(2):
                        vbox:
                            spacing 8
                            $ first = sub*20+column*10
                            for code in gl_skill[first:first+10]:
                                fixed:
                                    xysize (530,36)
                                    text gl_names[code] size 18
                                    text ("%d → %d"%(base(code),rating(code))) size 18 xalign 1.0 color "#91e3cc"
                                    bar value base(code) range 100 ypos 27 xsize 530 ysize 4 left_bar Solid("#91e3cc") right_bar Solid("#354959")
                text "Формулы и тренировки доступны в разделе «Развитие»." size 17 color "#a6bbc9"
screen choose_path():
    style_prefix "edit"
    $ card=city_profiles[persona]
    frame:
        pos (40,124)
        xysize (530,477)
        vbox:
            spacing 13
            text "Какой я вижу себя?" bold True size 24
            for i,title in enumerate(types_ru):
                button:
                    xysize (478,80)
                    action Function(select_template,i)
                    vbox:
                        spacing 4
                        text title bold True size 21 color types_accent[i]
                        text path_hints[i] size 16
    frame:
        pos (588,124)
        xysize (652,477)
        vbox:
            spacing 13
            text types_ru[persona] bold True size 26 color types_accent[persona]
            hbox:
                spacing 12
                textbutton "Настроить архетипы" action Show("score_editor")
                textbutton "Характер" action Show("personality10")
            text "Уровни на старте" size 19 bold True
            hbox:
                spacing 30
                for group in (("intel","sprt","chrsm","stren"),start_focus[persona]):
                    vbox:
                        spacing 10
                        for k in group:
                            fixed:
                                xysize (280,30)
                                text gl_names[k] size 16 xmaximum 244
                                text str(card[k]) xalign 1.0 color "#91e3cc" size 18
            text ("Настроение %d    /    Решимость %d"%(card["mood"],max(50,card["willpowermax"]))) size 18 color "#f9cd9f"
            text "При выборе шаблона стартовые очки сбрасываются к его исходным значениям." size 17 xmaximum 590 color "#a6bbc9"
    textbutton "←  К предыстории" action SetScreenVariable("page",1) pos (40,636)
    text (chosen_name()+"   /   "+origins[city_id][0]) pos (290,638) size 18
    textbutton "Начать игру в Москве" align (0.966,0.93) action Return(True) background "#256258" hover_background "#358677" padding (24,14)
