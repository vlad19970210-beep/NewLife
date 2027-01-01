# Display addresses 4 and 5 extend rentals25. Work keys 3..12 match ymanrem.
define titles39 = ("Фундамент и коробка","Сауна","Бассейн","Главный холл","Спальня","Ванная","Кухня","Гостиная","Лаунж","Детская","Библиотека","Спортзал","Кабинет")
define steps39 = (
    (("Фундамент и сети",500000,3),("Коробка дома",1500000,5)),
    (("Построить сауну",800000,2),),
    (("Построить бассейн",500000,2),),
    (("Перегородки",500000,2),("Отделка холла",250000,1),("Мебель холла",150000,1)),
    (("Отделка",250000,2),("Мебель спальни",300000,1)),
    (("Отделка",250000,2),("Сантехника",250000,1)),
    (("Отделка",250000,2),("Гарнитур",250000,1)),
    (("Отделка",250000,2),("Мебель гостиной",250000,1)),
    (("Отделка",250000,2),("Мебель лаунжа",250000,1)),
    (("Отделка",250000,2),("Мебель детской",250000,1)),
    (("Отделка",250000,2),("Книжные шкафы",250000,1)),
    (("Отделка",250000,2),("Тренажёры",250000,1)),
    (("Отделка",250000,2),("Мебель кабинета",250000,1)))
default levels39 = [0]*13
default queue39 = {}
default improved39 = False
default invested39 = 0
default sauna_day39 = -1

init python:
    def first_flat39():
        return next((i for i in deeds26 if 1<=i<=3),0)

    def sale_ok39(i):
        return vacant37(i) and (i!=5 or (not levels39[0] and not queue39))

    def site39():
        return rentals25[5][0]

    def ready_day39(start,n):
        n=max(1,n)
        while n:
            start+=1
            if (start-1)%7<5: n-=1
        return start

    def left39(end):
        return sum(1 for d in range(day+1,end+1) if (d-1)%7<5)

    def home_reason39(i):
        if i not in (4,5): return ""
        if i not in deeds26: return "Сначала купи"
        if i==5:
            if levels39[0]<2: return "Идёт стройка" if queue39 or levels39[0] else "Пустой участок"
            if not levels39[3] or min(levels39[4:7])<2: return "Нужны жилые комнаты"
        return ""

    def property_line39(i):
        if i not in deeds26: return "Покупка · %d ₽ · Карьера и банк → За городом"%price37(i)
        if i==4: return "Дача после ремонта" if improved39 else "Дача без ремонта"
        return ("Участок","Готов фундамент","Построен дом")[levels39[0]]+" · заказов в работе %d"%len(queue39)

    def firm39():
        return place=="Магазин" and 480<=clock<1260

    def upgrade_cottage39():
        global bank26,improved39
        if not firm39() or open_date20() or 4 not in deeds26 or improved39 or bank26<200000: return
        bank26-=200000
        improved39=True
        estimates37.pop(4,None)
        effort26(15,"inventory30")
        record26("Дача обновлена · со счёта −200 000 ₽. Ремонт войдёт в оценку.")

    def project39(k):
        if k not in range(len(steps39)) or levels39[k]>=len(steps39[k]): return None
        return steps39[k][levels39[k]]

    def work_reason39(k):
        if 5 not in deeds26: return "Нужен участок"
        if k in queue39: return "Уже заказано"
        if not project39(k): return "Готово"
        if k in (1,2) and not levels39[0]: return "Нужен фундамент"
        if k>=3 and levels39[0]<2: return "Нужна коробка дома"
        if open_date20(): return "Заверши встречу"
        if clock+5>=1440: return "Поздно"
        if place!=site39() and not firm39(): return "Приезжай на участок или в фирму"
        fee=project39(k)[1]
        if firm39() and bank26<fee: return "Не хватает на счёте"
        if not can_afford26(fee): return "Мало денег"
        return ""

    def order39(k,stage,source):
        global invested39,bank26
        if source!=place or work_reason39(k) or levels39[k]!=stage: return
        title,fee,n=project39(k)
        if firm39():
            bank26-=fee
            levels39[k]+=1
            msg="готово"
        else:
            if not spend_any26(fee): return
            end=ready_day39(day,n)
            queue39[k]=(stage+1,end)
            msg="готовность "+u_date(end).strftime("%d.%m.%Y")
        estimates37.pop(5,None)
        invested39+=fee
        effort26(5,"inventory30")
        record26("%s · %s · −%d ₽ · %s"%(titles39[k],title,fee,msg))

    def complete39():
        for k in sorted(queue39):
            target,end=queue39[k]
            if day<end: continue
            del queue39[k]
            if levels39[k]>=target: continue
            levels39[k]=target
            line=titles39[k]+" · "+steps39[k][target-1][0]+" · готово"
            phone_log36.insert(0,(day,clock,"Подрядчик","СМС",line))
            del phone_log36[30:]
            record26("Подрядчик · "+line)

    def room_ready39(k):
        return 5 in deeds26 and place==site39() and levels39[0]==2 and levels39[3]>=1 and levels39[k]==len(steps39[k])

    def leisure_reason39(k):
        if k not in (1,2,7,8,10,11,12) or not room_ready39(k): return "Комната пока недоступна"
        if open_date20(): return "Сначала заверши встречу"
        if k==11: return problem34(single34(0,2))
        if k==8:
            if ("work" if loom32 else "start") not in sewing_plan32(): return "Нужны навык 80, набор, ткань и время"
            return ""
        if clock+60>=1440: return "Нужен свободный час"
        if k==2 and gl_last<10*(10-attire34()): return "Нужно сил · %d"%(10*(10-attire34()))
        if k==10 and (not cp_book or cp_pages<=0): return "Возьми книгу в кампусе"
        return ""

    def leisure39(k):
        global mood,gl_skin,gl_will,balance31,sauna_day39,madeup,deo30
        global gl_last,clock,fullness,water,sweat
        why=leisure_reason39(k)
        if why: return
        if k==8:
            sew32("work" if loom32 else "start")
            record26(receipt30)
            return
        if k==11:
            perform34(0,2)
            record26("Спортзал · "+receipt30)
            return
        if k==10 and not allow_read38(True):
            record26(receipt30)
            return
        if k==2:
            before=snap10()
            roll=renpy.random.randint
            clock+=60
            balance31-=4
            mood=clamp(mood+5)
            for _ in range(12):
                gl_gain("stren",roll(1,6)//6)
                gl_gain("vital",roll(1,6)//6)
                gl_last=max(0,gl_last-(5*(10-attire34())+roll(0,5))//6)
                fullness=clamp(fullness-roll(1,3)//3)
                water=clamp(water-roll(2,4)//3)
                mood=clamp(mood+roll(1,3)//3)
                balance31-=roll(1,6)//6
                sweat=clamp(sweat+sweat30(1))
            gl_tick("pool39",60,before)
            madeup=False
            deo30=0
            mood=clamp(mood+30)
            if sweat>10: sweat=10+roll(0,4)
        else:
            effort26(60,"inventory30")
            if k==1:
                mood=clamp(mood+20)
                if sauna_day39!=day:
                    sauna_day39=day
                    mood=clamp(mood+10)
                    balance31-=5
                    gl_skin=clamp(gl_skin+renpy.random.randint(4,8))
                    gl_will=min(will_limit(),gl_will+6)
            elif k==10:
                record26("Библиотека · "+pages_read37())
                return
            elif k==12: gl_gain("compskl",12)
            elif k==7: gl_last=min(stam_limit(),gl_last+25)
        record26(titles39[k]+" · прошёл час. Настроение %d · силы %d."%(mood,gl_last))

screen estate39(view39):
    vbox:
        spacing 10
        hbox:
            spacing 12
            for index39,name39 in enumerate(("Объекты","Стройка","Комнаты","Отдых")):
                textbutton name39 selected (view39==index39) action SetScreenVariable("view39",index39) text_size 17 padding (10,6)
            text ("Вложено в дом · %d ₽   |   В работе · %d"%(invested39,len(queue39))) size 16 color "#91e3cc" yalign 0.5
        if view39==0:
            for a39 in (4,5):
                frame:
                    xysize (1080,110)
                    padding (12,9)
                    vbox:
                        spacing 6
                        text (rentals25[a39][0]+"   ·   "+property_line39(a39)) size 18 color "#91e3cc"
                        hbox:
                            spacing 10
                            if a39 not in deeds26:
                                textbutton (buy_reason37(a39) or "Купить со счёта") sensitive (not buy_reason37(a39)) action Confirm("Купить за %d ₽? Оформление займёт 30 минут."%price37(a39),Function(purchase_home26,a39)) text_size 17
                            else:
                                textbutton "Переезд" action Return("rent") text_size 17
                                if a39==4 and not improved39:
                                    textbutton "Улучшить · 200 000 ₽" sensitive (firm39() and bank26>=200000 and not open_date20()) action Confirm("Списать со счёта 200 000 ₽? Потребуется 15 минут.",Function(upgrade_cottage39)) text_size 17
                                if sale_ok39(a39):
                                    if a39 in estimates37:
                                        $ offer39=estimates37[a39]*95//100
                                        textbutton ("Продать · %d ₽"%offer39) action Confirm("Продать после комиссии за %d ₽?"%offer39,Function(sell37,a39,estimates37[a39])) sensitive available37() text_size 17
                                    else:
                                        textbutton "Оценить" action Function(estimate37,a39) sensitive available37() text_size 17
                                elif a39==5 and (queue39 or levels39[0]):
                                    text "После начала стройки продажа закрыта" size 16 yalign 0.5
                            if place!=rentals25[a39][0]:
                                textbutton ("Поехать · %d мин"%trip24(rentals25[a39][0])) action Function(route29,rentals25[a39][0]) sensitive (clock+trip24(rentals25[a39][0])<1440 and not open_date20()) text_size 17
            text "Улучшение дачи заказывают в магазине. Для переезда в усадьбу нужны перегородки, готовые спальня, ванная и кухня." size 16 xmaximum 1060
        elif view39 in (1,2):
            text ("На участке · расчёт из кошелька и со счёта, срок в рабочих днях. Выходные не учитываются." if place==site39() else "Фирма в магазине · с 08:00 до 21:00, оплата со счёта, готовность сразу." if place=="Магазин" else "Выбери участок для заказа у подрядчика или магазин для немедленной оплаты с карты.") size 16 color "#efd2a8"
            $ keys39=range(4) if view39==1 else range(4,13)
            for k39 in keys39:
                $ step39=project39(k39)
                $ why39=work_reason39(k39)
                hbox:
                    spacing 12
                    text ("%s   %d/%d"%(titles39[k39],levels39[k39],len(steps39[k39]))) size 16 xsize 218 yalign 0.5
                    if k39 in queue39:
                        $ finish39=queue39[k39][1]
                        text ("%s · до %s · осталось рабочих дней %d"%(step39[0],u_date(finish39).strftime("%d.%m.%Y"),left39(finish39))) color "#efd2a8" size 16
                    elif not step39:
                        text "Готово" color "#91e3cc" size 16
                    else:
                        textbutton ("%s · %d ₽"%(step39[0],step39[1])) xsize 340 padding (8,2) text_size 16 sensitive (not why39) action Confirm("Оплатить заказ на %d ₽? Оформление займёт 5 минут."%step39[1],Function(order39,k39,levels39[k39],place))
                        text (why39 or ("Сразу · 5 мин" if firm39() else "К "+u_date(ready_day39(day,step39[2])).strftime("%d.%m.%Y"))) size 15 yalign 0.5
        else:
            if place!=site39() or 5 not in deeds26 or not levels39[3]:
                text "Приезжай в усадьбу после возведения стен и перегородок. Для каждого занятия нужно обустроить соответствующее помещение." size 18 xmaximum 1020
            else:
                for key39,act39 in ((1,"Сауна · 60 мин"),(2,"Плавание · 60 мин"),(7,"Отдых на диване · 60 мин"),(8,"Вышивка · %d мин"%(60 if loom32 else 15)),(10,"Читать · 60 мин"),(11,"Отжимания · 10 мин"),(12,"Работа за ПК · 60 мин")):
                    $ lock39=leisure_reason39(key39)
                    hbox:
                        spacing 16
                        textbutton act39 xsize 318 padding (9,4) sensitive (not lock39) action Function(leisure39,key39) text_size 17
                        text (lock39 or titles39[key39]) size 16 yalign 0.5 xmaximum 730
        hbox:
            spacing 14
            text ("Сейчас · "+place) size 16 yalign 0.5
            for target39,caption39 in ((site39(),"На участок"),("Магазин","В строительную фирму")):
                if place!=target39:
                    textbutton (caption39+" · %d мин"%trip24(target39)) action Function(route29,target39) sensitive (clock+trip24(target39)<1440 and not open_date20()) text_size 16 padding (10,5)
