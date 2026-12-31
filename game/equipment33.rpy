# Household equipment, portable camera and exercise. Save only player state.
default cable33 = False
default billed33 = -1
default cable_note33 = ""
default photos33 = {}
default yoga_day33 = -1
default yoga_blocks33 = 0

define spots33 = (("Парк","Аллеи парка",15),("Стадион","Трибуны",15),("Библиотека","Читальный зал",15),("Кампус","Университет",25),("Набережная","У воды",15))
define sports33 = ("skipping_rope","hula_hoop","book_yoga")
define shortcuts33 = {"tech_tv":"tv","plasma_tv":"tv","tech_computer":"practice","tech_camera":"photo","desk":"desk","tech_webcam":"video","tech_game_ds":"game"}
define devices33 = ("tech_tv","plasma_tv","tech_computer","tech_camera","tech_game_ds","tech_webcam","desk")
define media33 = (
    ("cards","Солитёр",20),("study","Учёба онлайн",30),("practice","Практика за ПК",30),
    ("game","Dead Sunset",30),("video","Записать видео",30),("desk","За письменным столом",30),
    ("jobsearch","Искать работу",30),("tv","Смотреть телевизор",60),("connect","Подключить кабельное ТВ",15),("cancel","Отключить ТВ за 300 ₽",5))

init python:
    def bill33():
        global cable33,billed33,bank26,cable_note33
        if not cable33 or billed33==day or u_date().day!=25: return
        billed33=day
        fee=300*max(1,len(homes35()))
        if bank26>=fee:
            bank26-=fee
            cable_note33="Кабельное ТВ · со счёта списано %d ₽."%fee
        else:
            cable_note33="Платёж за кабельное ТВ отклонён. На счёте недостаточно денег."
        record26(cable_note33)

    def spot33():
        return next((row for row in spots33 if row[0]==place),None)

    def block33(action):
        if action=="photo":
            if not stock30("tech_camera"): return "Нужен фотоаппарат."
            if not spot33(): return "Выбери место из маршрута."
            if place in photos33: return "Снимок уже в портфолио."
            if clock+spot33()[2]>=1440: return "До полуночи не успеть."
            return ""
        if place!=home25(): return "Доступно дома."
        n=next((x[2] for x in media33 if x[0]==action),None)
        if not n: return "Неизвестное действие."
        if clock+n>=1440: return "До полуночи не успеть."
        if action=="tv":
            return "" if stock30("tech_tv") or stock30("plasma_tv") else "Нужен телевизор."
        if action=="desk":
            return "" if stock30("desk") else "Нужен стол."
        if not stock30("tech_computer"): return "Нужен компьютер."
        if action=="jobsearch":
            if not 480<=clock<1200: return "С 08:00 до 20:00."
            if hidden13: return "Нужно одеться."
        if action in ("study","connect","cancel","jobsearch") and not access35(): return "Нужен интернет."
        if action=="study" and u_status!="active": return "Для студентов."
        if action=="game" and not stock30("tech_game_ds"): return "Нужна игра."
        if action=="video" and not stock30("tech_webcam"): return "Нужна веб-камера."
        if action=="connect":
            if cable33: return "Уже подключено."
            if not stock30("plasma_tv"): return "Нужна плазма."
        if action=="cancel":
            if not cable33: return "Нет подписки."
            if bank26<300: return "Нужно 300 ₽ на счёте."
        return ""

    def media_action33(action,panel=False):
        global receipt30,mood,cable33,cable_note33,bank26
        reason=block33(action)
        if reason:
            receipt30=reason
            return
        if action=="photo":
            location,title,n=spot33()
            photos33[location]=day
            effort26(n,"inventory30")
            gl_gain("photoskl",renpy.random.randint(5,7) if n==25 else renpy.random.randint(3,5))
            receipt30="Снимок «%s» добавлен в портфолио · %d из %d."%(title,len(photos33),len(spots33))
            return
        _,title,n=next(row for row in media33 if row[0]==action)
        device="tv" if action=="tv" else "" if action=="desk" else "pc"
        continued=panel and renpy.get_screen_variable("active_device35")==device
        equipment_use35(action,n,continued)
        if panel: renpy.set_screen_variable("active_device35",device)
        effort26(n,"inventory30")
        receipt30="%s · %d мин"%(title,n)
        if action in ("connect","cancel"):
            cable33=action=="connect"
            if cable33:
                cable_note33="ТВ подключено. 25-го числа спишут по 300 ₽ за адрес."
            else:
                bank26-=300
                cable_note33="ТВ отключено. Со счёта списано 300 ₽ за отключение."
            receipt30=cable_note33
            record26(receipt30)
        elif action=="jobsearch":
            vacancy_result36(renpy.random.randint(0,13))
        elif action=="study":
            gl_gain("compskl",1)
            gl_gain("intel",1)
            receipt30+=" · Интеллект и компьютерные навыки."
        elif action in ("practice","desk","video"):
            gl_gain({"practice":"compskl","desk":"intel","video":"perform"}[action],4)
        else:
            if action=="tv":
                receipt30="Кабельные каналы · 60 мин" if cable33 and stock30("plasma_tv") else "Эфирные новости · 60 мин"
            mood=clamp(mood+(10 if action=="cards" else 5))

    def quick33(k):
        if not stock30(k): return []
        if k in sports33:
            return [("Тренировка",5,0,"")] if exercise_options33(k) else []
        action=shortcuts33[k]
        if block33(action): return []
        if action=="photo": return [("Снять",spot33()[2],0,"")]
        return [(title,n,0,"") for key,title,n in media33 if key==action]

screen equipment33(page33,slot_index34,queue34,active_device35):
    vbox:
        spacing 12
        hbox:
            spacing 18
            for key33,title33 in (("media","Дома"),("camera","Фотомаршрут"),("sport","Тренировки"),("plans","Программы"),("services","Связь и счета"),("phone","Телефон")):
                textbutton title33 action [SetScreenVariable("page33",key33),SetScreenVariable("active_device35",""),SetScreenVariable("queue34",())] selected (page33==key33) text_size 19 padding (14,6)
        if page33=="media":
            hbox:
                spacing 38
                for group33,heading33 in ((media33[:7],"Компьютер и учёба"),(media33[7:],"Телевидение")):
                    vbox:
                        xsize 550
                        spacing 6
                        text heading33 size 22 color "#91e3cc" bold True
                        for act33,label33,n33 in group33:
                            if not ((act33=="cancel" and not cable33) or (act33=="connect" and cable33)):
                                $ why33=block33(act33)
                                hbox:
                                    spacing 10
                                    textbutton ("%s · %d мин"%(label33,n33)) action Function(media_action33,act33,True) sensitive (not why33) text_size 17 padding (6,5)
                                    if why33:
                                        text why33 size 15 color "#efc388" yalign 0.5 xmaximum 215
                        if heading33=="Телевидение":
                            text ("Кабельное ТВ подключено" if cable33 else "Кабельное ТВ отключено") size 18 color "#91e3cc"
                            text "Плазма и ПК нужны для подключения. 300 ₽ за адрес каждое 25-е число. При нехватке средств банк отклонит платёж. Отключение вручную стоит 300 ₽." size 17 color "#bacdda" xmaximum 510
                            if cable_note33:
                                text cable_note33 size 16 color "#efc388" xmaximum 510
        elif page33=="phone":
            use phone36
        elif page33=="services":
            use services35
        elif page33=="camera":
            hbox:
                spacing 48
                vbox:
                    xsize 590
                    spacing 12
                    text ("Портфолио · %d из %d"%(len(photos33),len(spots33))) size 23 color "#91e3cc"
                    for loc33,subject33,duration33 in spots33:
                        fixed:
                            xysize (585,32)
                            text loc33 size 19 bold (place==loc33)
                            text subject33 xpos 175 size 18 color "#bacdda"
                            text ("День %d"%photos33[loc33] if loc33 in photos33 else "%d мин"%duration33) xpos 450 size 18 color ("#91e3cc" if loc33 in photos33 else "#efc388")
                vbox:
                    xsize 475
                    spacing 14
                    text ("Сейчас · %s"%place) size 22 color "#91e3cc"
                    text "Возьми фотоаппарат и зайди в одну из локаций слева. Первый кадр в каждом месте развивает навык фотографии." size 18 xmaximum 450
                    textbutton "Сделать снимок" action Function(media_action33,"photo") sensitive (not block33("photo")) text_size 19
                    text ("Маршрут завершён!" if len(photos33)==len(spots33) else block33("photo")) size 17 color "#efc388"
        else:
            use training34(page33,slot_index34,queue34)
