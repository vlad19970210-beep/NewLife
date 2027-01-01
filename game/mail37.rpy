define postal37 = "pav_mailgirl"
default stage37 = 0
default pause37 = 0
default late37 = 0
default warned37 = 0
default strikes37 = 0

init python:
    def mail_fire37(reason):
        global stage37,pause37
        hired29.pop(postal37,None)
        stage37=-1
        pause37=0
        record26("Почта · увольнение. "+reason)

    def mail_morning37():
        global pause37,strikes37,note
        if postal37 not in hired29: return
        prev=day-1
        if pause37 and pause37<=prev:
            pause37=0
            return
        if (prev-1)%7!=5 or hired29[postal37]>=prev or days29.get(postal37)==prev: return
        strikes37+=1
        misses29[postal37]=misses29.get(postal37,0)+1
        if strikes37>=4: mail_fire37("Четыре пропуска без предупреждения.")
        else: record26("Почта · пропущена смена. Предупреждений %d из 4."%strikes37)
        note+=" "+result26

    def postal_options37():
        if place!="ВДНХ" or open_date20() or clock+5>=1440 or stage37<0: return []
        worked=days29.get(postal37)==day
        window=u_weekday()==5 and 660<=clock<720 and not worked
        if postal37 not in hired29:
            if stage37<2: return [("offer","Записаться на пробную смену · 2 мин"),("refuse","Отказаться · 2 мин")]
            if stage37==2: return [("trial","Пробная доставка до 14:55")] if window else []
            return [("hire","Принять предложение · 2 мин")]
        if misses29.get(postal37,0)>warned37: return [("warn","Обсудить пропуски · 5 мин")]
        options=[]
        if pause37: options.append(("resume","Отменить отгул · 2 мин"))
        elif window: options.append(("work","Выйти на маршрут"))
        elif u_weekday()!=5 or worked: options.append(("pause","Взять отгул на следующую субботу · 2 мин"))
        options.append(("quit","Уволиться · 5 мин"))
        return options

    def postal_do37(action):
        global stage37,pause37,late37,warned37,money,strikes37
        if action not in dict(postal_options37()): return
        n=2
        if action=="offer":
            stage37=2
            msg="Запись подтверждена. Приходи в субботу с 11 до 12."
        elif action=="refuse":
            stage37=1
            msg="Можно вернуться к разговору позже."
        elif action=="hire":
            hired29[postal37]=day
            stage37=4
            msg="Теперь у тебя свой участок."
        elif action=="pause":
            pause37=day+((5-u_weekday())%7 or 7)
            msg="Отгул согласован на "+u_date(pause37).strftime("%d.%m")
        elif action=="resume":
            pause37=0
            msg="Отгул отменён."
        elif action=="warn":
            warned37=misses29[postal37]
            n=5
            msg="Начальник напомнил, что после четвёртого прогула придётся уйти."
        elif action=="quit":
            del hired29[postal37]
            stage37=1
            pause37=strikes37=late37=0
            n=5
            msg="Расчёт получен. Ты покинула отделение."
        elif action=="trial":
            n=895-clock
            days29[postal37]=day
            stage37=3
            money+=500
            msg="Пробная доставка завершена · +500 ₽. Начальник предлагает постоянный маршрут."
        else:
            roll=renpy.random.randint(1,5)
            load=0 if roll==1 else 1 if roll<=3 else 2
            n=720-clock+30+25+10*load+15+50+20*load
            days29[postal37]=day
            count29[postal37]=count29.get(postal37,0)+1
            late37=late37+3 if clock+n>=900 else max(0,late37-1)
            if late37>=15:
                effort26(n,"work")
                mail_fire37("Слишком много поздних возвращений.")
                return
            money+=450
            msg=("Лёгкая сумка","Обычный объём","Много корреспонденции")[load]+" · маршрут завершён · +450 ₽."
        effort26(n,"work" if action in ("trial","work") else "inventory30")
        record26("Почта · "+msg)

screen mail37():
    text "Почтовое отделение · ВДНХ" size 23 color "#91e3cc"
    text "Суббота · явка с 11:00 до 11:59 · выход в полдень" size 18
    text "Пробная смена 500 ₽ · далее по 450 ₽ наличными" size 17
    text ("Смен %d · прогулы %d/4 · опоздания %d/15"%(count29.get(postal37,0),strikes37,late37)) size 17
    if stage37<0:
        text "После увольнения отделение больше не принимает заявки." size 17
    elif pause37:
        text ("Отгул · "+u_date(pause37).strftime("%d.%m")) size 18
    elif stage37==2:
        text "Ты записана на пробный маршрут." size 17
    elif stage37==3:
        text "Тебе предлагают постоянный участок." size 17
    elif postal37 in hired29:
        text "Доставка до 14:00–15:00. За возврат в 15:00 начисляют 3 балла." size 16 xmaximum 650
    if place=="ВДНХ":
        for op37,label37 in postal_options37():
            if op37=="quit":
                textbutton label37 action Confirm("Уйти с почты?",Function(postal_do37,op37)) text_size 17
            else:
                textbutton label37 action Function(postal_do37,op37) text_size 17
