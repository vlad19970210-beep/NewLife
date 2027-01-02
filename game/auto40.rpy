# The car stays at its last destination, independently of the player's address.
default licence40 = False
default lessons40 = -1
default attended40 = -1
default car40 = 0
default parked40 = ""
default fuel40 = 0
default cans40 = 0
default hp40 = 0
default maxhp40 = 0
default wreck40 = False
default offers40 = {}
default appraisal40 = 0
default trips40 = 0
default patrol40 = False
default auto_note40 = "Начни с автошколы. Уже есть права? Выбери машину в салоне или на рынке."

init python:
    def receipt40(msg):
        global auto_note40
        auto_note40=msg
        record26(msg)

    def course_reason40(source41=False):
        if licence40: return "Права получены"
        if years<18: return "Приём с 18 лет"
        if source41:
            if node41!=("city_commcenter","drivingschool"): return "Кабинет 201"
            if lessons40>=0 and (u_weekday()>=5 or not 540<=clock<1080): return "Занятия с 09 до 18"
        elif place!="Коворкинг": return "Автошкола в коворкинге"
        if open_date20(): return "Сначала заверши встречу"
        if not source41 and (u_weekday()>=5 or not 540<=clock<1020): return "Будни · с 09:00 до 17:00"
        if attended40==day: return "Следующее занятие в другой будний день"
        if lessons40<0 and not can_afford26(30000): return "На курс нужно 30 000 ₽"
        return ""

    def course40(expected,source41=False):
        global attended40,licence40,lessons40
        if lessons40!=expected or course_reason40(source41): return
        if lessons40<0:
            if not spend_any26(30000): return
            lessons40=0
            receipt40("Автошкола · курс оплачен −30 000 ₽. Можно начать сегодня.")
            return
        attended40=day
        effort26(120,"inventory30")
        if lessons40==12:
            licence40=True
            lessons40=-1
            receipt40("Экзамен сдан. Теперь можно купить машину и ездить по Москве.")
        else:
            lessons40+=1
            receipt40("Автошкола · "+("теория пройдена. Впереди экзамен." if lessons40==12 else "практика %d из 11."%lessons40))

    def market40():
        return place=="Бизнес-центр" and u_weekday()>0 and 540<=clock<1080 and not open_date20()

    def garage40():
        return place=="Бизнес-центр" and u_weekday()<6 and 540<=clock<1260 and not open_date20()

    def here40():
        return bool(car40 and place==parked40)

    def grade40(hp,maximum):
        return 1+sum(hp>=maximum*n//100 for n in (25,50,75))

    def inspect40(k):
        global auto_note40
        if not market40() or k not in secondhand40 or k in offers40 or car40: return
        roll=renpy.random.randint
        if k==-1:
            hp=roll(cars40[1][2]//20,cars40[1][2])
            price=roll(cars40[1][1]//1000,cars40[1][1]//200)*100
        else:
            # car_funcs.avt uses 200 if potential_new_condition is absent.
            hp=roll(10,200)
            bands=((150,500),(350,650),(600,1300),(1000,1800)) if k<=5 else ((150,400),(300,600),(500,900),(800,1000))
            price=100*roll(*bands[grade40(hp,200)-1])
        offers40[k]=(hp,price)
        auto_note40="Предложение сохранено до понедельника. Состояние указано относительно заводского ресурса."

    def deal40(k):
        if k in showroom40: return cars40[k][2],cars40[k][1]
        if k in secondhand40: return offers40.get(k)
        return None

    def buy_reason40(k):
        if car40: return "Сначала продай свою машину"
        if not licence40: return "Нужны права"
        if not market40(): return "Рынок закрыт или ты не на месте"
        deal=deal40(k)
        if not deal: return "Сначала осмотри машину"
        if deal[1]<0: return "Уже продано"
        if k in showroom40 and bank26<deal[1]: return "На счёте недостаточно денег"
        if not can_afford26(deal[1]): return "Не хватает денег"
        return ""

    def buy_car40(k,expected):
        global car40,parked40,fuel40,hp40,maxhp40,wreck40,bank26,appraisal40
        if buy_reason40(k) or expected!=deal40(k): return
        hp,price=expected
        if k in showroom40: bank26-=price
        else:
            if not spend_any26(price): return
            offers40[k]=(-1,-1)
        car40=abs(k)
        parked40=place
        hp40=hp
        maxhp40=cars40[car40][2]
        wreck40=k==-1
        fuel40=5 if k in (11,12) else 3
        appraisal40=0
        receipt40("Покупка · %s · −%d ₽ · в баке %d л."%(cars40[car40][0],price,fuel40))

    def quote_car40():
        global appraisal40
        if not market40() or not here40() or appraisal40: return
        category=next(key for key in sorted(rates40) if car40<=key)
        band=0 if wreck40 else grade40(hp40,maxhp40)
        appraisal40=100*renpy.random.randint(*rates40[category][band])
        receipt40("Оценка · за машину предлагают %d ₽."%appraisal40)

    def sell_car40(expected):
        global car40,parked40,hp40,maxhp40,wreck40,fuel40,appraisal40,money
        if not market40() or not here40() or not appraisal40 or expected!=appraisal40: return
        money+=expected
        name=cars40[car40][0]
        car40=hp40=maxhp40=fuel40=appraisal40=0
        wreck40=False
        parked40=""
        effort26(60,"inventory30")
        receipt40("Продажа · %s · наличными +%d ₽."%(name,expected))

    def repair_cost40():
        rate=20 if car40<=8 else 18 if car40==10 else 15 if car40<=12 else 50
        return (maxhp40-hp40)*rate*(8 if wreck40 else 1)

    def services40():
        if not car40 or open_date20(): return {}
        rows={}
        if place=="Магазин":
            if cans40<5: rows["can"]=("Канистра 5 л",150,0)
            if here40() and fuel40<cars40[car40][3]:
                rows["fill"]=("Полный бак",30*(cars40[car40][3]-fuel40),0)
        if here40() and cans40 and fuel40+5<=cars40[car40][3]:
            rows["pour"]=("Залить 5 л из канистры",0,0)
        if garage40():
            if wreck40 and not here40(): rows["tow"]=("Эвакуатор в сервис",2500,60)
            if here40() and (wreck40 or hp40<maxhp40*75//100):
                rows["repair"]=("Восстановить после поломки" if wreck40 else "Починить",repair_cost40(),60)
        if market40() and not here40(): rows["haul"]=("Доставка на авторынок",3000,60)
        return rows

    def service40(key,expected):
        global fuel40,cans40,parked40,hp40,maxhp40,wreck40,appraisal40
        row=services40().get(key)
        if not row or expected!=row: return
        title,fee,n=row
        if clock+n>=1440 or not spend_any26(fee): return
        if key=="can": cans40+=1
        elif key=="fill": fuel40=cars40[car40][3]
        elif key=="pour":
            cans40-=1
            fuel40+=5
        elif key in ("tow","haul"): parked40=place
        elif key=="repair":
            if wreck40: maxhp40=max(1,maxhp40//2)
            wreck40=False
            hp40=maxhp40
            appraisal40=0
        if n: effort26(n,"inventory30")
        receipt40("%s · −%d ₽ · в баке %d л."%(title,fee,fuel40))

    def drive_time40(dest):
        if dest==place: return 0
        t=trip24(dest)
        return 5 if t<=15 else 10 if t<=35 else 15

    def drive_block40(dest):
        if not car40: return "Нет машины"
        if not licence40: return "Нужны права"
        if not here40(): return "Парковка · "+parked40
        if wreck40 or hp40<=0: return "Нужен ремонт"
        if not fuel40: return "Бак пуст"
        if patrol40: return "Заверши разговор с инспектором"
        if open_date20(): return "Заверши встречу"
        if dest not in places or dest==place: return "Выбери другую точку"
        if clock+drive_time40(dest)>=1440: return "Слишком поздно"
        return ""

    def failure40():
        return (600,200,10,1)[grade40(hp40,maxhp40)-1]

    def alcohol_level40():
        return max(0,(alcohol10+59)//60)

    def settle_patrol40(pay):
        global money,licence40,patrol40,note
        if not patrol40 or (pay and money<50000): return
        patrol40=False
        if pay:
            money-=50000
            note="Инспектор забрал 50 000 ₽ наличными. Поездка прервана, машина осталась на месте."
        else:
            licence40=False
            note="Инспектор составил протокол. Права отобрали. Чтобы снова сесть за руль, пройди автошколу."
        receipt40(note)

    def depart40(dest,roll=None):
        global patrol40
        global parked40,hp40,fuel40,wreck40,trips40,appraisal40,note
        if drive_block40(dest): return False
        appraisal40=0
        if roll is None: roll=renpy.random.randint
        if roll(0,999)<failure40():
            wreck40=True
            note="Машина не завелась. Вызови эвакуатор в бизнес-центре."
            receipt40(note)
            return False
        # carF 129–158. Only test for a crash if the police check did not trigger.
        level=alcohol_level40()
        if level and roll(0,99)<level:
            patrol40=True
            return False
        if level>=10 and roll(0,99)<level*5:
            hp40//=2
            wreck40=True
            note="Авария. Машина разбита, ресурс уменьшился вдвое. Эвакуатор можно вызвать из бизнес-центра."
            receipt40(note)
            return False
        hp40=max(0,hp40-roll(1,3))
        wreck40=hp40==0
        fuel40-=1
        parked40=dest
        trips40+=1
        return True

screen patrol_choice40():
    modal True
    style_prefix "edit"
    add Solid("#0d1722")
    frame:
        align (0.5,0.5)
        xsize 820
        padding (32,30)
        vbox:
            spacing 18
            text "Проверка на дороге" size 28 color "#91e3cc"
            text "Инспектор заметил признаки опьянения и остановил машину. Он предлагает решить вопрос за 50 000 ₽ наличными." size 20 xmaximum 735
            text ("В кошельке %d ₽"%money) size 18 color "#efd2a8"
            textbutton "Дать взятку · 50 000 ₽" sensitive (money>=50000) action Return(True) text_size 19
            textbutton "Подписать протокол · лишиться прав" action Return(False) text_size 19

screen transport40():
    style_prefix "edit"
    default tab40=3 if car40 else 1 if licence40 else 0
    default page40=0
    key "game_menu" action Return("back")
    add Solid("#0d1722")
    frame:
        pos (36,25)
        xysize (1208,670)
        padding (24,17)
        vbox:
            spacing 12
            hbox:
                spacing 18
                text "Автомобили" size 27 bold True color "#91e3cc"
                text ("%s · %02d:%02d · %s    Кошелёк %d ₽    Счёт %d ₽"%(weekdays[u_weekday()],clock//60,clock%60,place,money,bank26)) size 17 yalign 0.5 xsize 710
                textbutton "Карта" action Return("map40") text_size 17
                textbutton "К игре" action Return("back") text_size 17
            hbox:
                spacing 12
                for i40,title40 in enumerate(("Автошкола","Автосалон","С пробегом","Моя машина","АЗС и сервис")):
                    textbutton title40 action [SetScreenVariable("tab40",i40),SetScreenVariable("page40",0)] selected (tab40==i40) text_size 18
            text auto_note40 size 17 color "#efd2a8" xmaximum 1110
            fixed:
                xysize (1120,382)
                if tab40==0:
                    vbox:
                        spacing 16
                        text "Водительские права · коворкинг" size 23 color "#91e3cc"
                        text "Курс с 18 лет · 30 000 ₽. Приём в будни с 09:00 до 17:00. Одно занятие в день, по два часа." size 18
                        text ("Практика %d/11    Теория %s    Экзамен %s"%(11 if licence40 else max(0,lessons40),"✓" if licence40 or lessons40==12 else "—","✓" if licence40 else "—")) size 19
                        bar value StaticValue(13 if licence40 else max(0,lessons40),13) xsize 720 ysize 14
                        if course_reason40():
                            text course_reason40() size 19 color "#efd2a8"
                        elif lessons40<0:
                            textbutton "Оплатить курс · 30 000 ₽" action Confirm("Записаться в автошколу за 30 000 ₽?",Function(course40,-1)) text_size 18
                        else:
                            textbutton ("Практика · 120 мин" if lessons40<11 else "Теория · 120 мин" if lessons40==11 else "Сдать экзамен · 120 мин") action Function(course40,lessons40) text_size 18
                elif tab40 in (1,2):
                    vbox:
                        spacing 6
                        hbox:
                            spacing 18
                            text ("Бизнес-центр · вт–вс 09:00–18:00 · "+("новые · оплата со счёта" if tab40==1 else "авторынок · обновление по понедельникам")) size 17 color "#91e3cc" xsize 775
                            if tab40==1:
                                textbutton "Назад" action SetScreenVariable("page40",page40-1) sensitive (page40>0) text_size 16 padding (9,3)
                                text ("%d / 3"%(page40+1)) size 16
                                textbutton "Далее" action SetScreenVariable("page40",page40+1) sensitive (page40<2) text_size 16 padding (9,3)
                        for id40 in (showroom40[page40*8:page40*8+8] if tab40==1 else secondhand40):
                            $ model40=cars40[abs(id40)]
                            $ deal_row40=deal40(id40)
                            hbox:
                                spacing 15
                                text (model40[0]+(" · аварийная" if id40==-1 else "")) xsize 240 size 17 yalign 0.5
                                if not deal_row40:
                                    textbutton "Осмотреть" action Function(inspect40,id40) sensitive (market40() and not car40) text_size 16 padding (10,4)
                                elif deal_row40[1]<0:
                                    text "Продано" size 16
                                else:
                                    text ("Ресурс %d/%d · %d л"%(deal_row40[0],model40[2],model40[3])) size 16 xsize 215 yalign 0.5
                                    text ("%d ₽"%deal_row40[1]) size 17 color "#efd2a8" xsize 155 yalign 0.5
                                    textbutton (buy_reason40(id40) or "Купить") sensitive (not buy_reason40(id40)) action Confirm("Купить %s за %d ₽?"%(model40[0],deal_row40[1]),Function(buy_car40,id40,deal_row40)) text_size 16 padding (9,4)
                elif not car40:
                    text "Машины пока нет. Для покупки понадобятся права." size 19
                else:
                    vbox:
                        spacing 10
                        text ("%s    ·    Парковка — %s    ·    Поездок за игру %d"%(cars40[car40][0],parked40,trips40)) size 21 color "#91e3cc"
                        text ("Бак %d/%d л    ·    Канистр %d/5    ·    Ресурс %d/%d    ·    "%(fuel40,cars40[car40][3],cans40,hp40,maxhp40)+("Поломка" if wreck40 else "Риск поломки %.1f%%"%(failure40()/10.0))) size 18
                        bar value StaticValue(hp40,maxhp40) xsize 700 ysize 10
                        if tab40==3:
                            text "Выбери пункт на карте и нажми «За рулём». На одну поездку нужен литр топлива." size 17
                            if not here40():
                                textbutton ("К машине обычным маршрутом · %d мин"%trip24(parked40)) sensitive (not open_date20() and clock+trip24(parked40)<1440) action Function(route29,parked40) text_size 17
                            if "pour" in services40():
                                textbutton "Залить 5 л из канистры" action Function(service40,"pour",services40()["pour"]) text_size 17
                            text "Продажа в бизнес-центре · вт–вс 09:00–18:00. Машина нужна на месте." size 17
                            textbutton "Оценить машину" sensitive (market40() and here40()) action Return("appraise42") text_size 17
                        else:
                            text "АЗС у магазина · круглосуточно · 30 ₽/л. Сервис в бизнес-центре · пн–сб 09:00–21:00." size 17
                            text ("После аварийного ремонта максимальный ресурс снизится до %d."%max(1,maxhp40//2) if wreck40 else "Плановый ремонт доступен при ресурсе ниже 75%.") size 16 color "#efd2a8"
                            for op40,item40 in services40().items():
                                textbutton ("%s · %d ₽ · %d мин"%item40) sensitive can_afford26(item40[1]) action (Confirm("Оплатить услугу за %d ₽?"%item40[1],Function(service40,op40,item40)) if item40[2] else Function(service40,op40,item40)) text_size 17 padding (10,4)
            hbox:
                spacing 13
                text "Без машины" size 16 yalign 0.5
                for dest40,caption40 in (("Коворкинг","Автошкола"),("Бизнес-центр","Рынок и сервис"),("Магазин","Заправка")):
                    textbutton (caption40+(" · здесь" if dest40==place else " · %d мин"%trip24(dest40))) sensitive (place!=dest40 and clock+trip24(dest40)<1440 and not open_date20()) action Function(route29,dest40) text_size 17
                textbutton "Открыть карту" action Return("map40") text_size 17

screen dealer42():
    style_prefix "edit"
    key "game_menu" action Return("leave42")
    add Solid("#0d1722")
    vbox:
        align (0.5,0.5)
        spacing 20
        text "Авторынок" size 32 color "#91e3cc"
        text auto_note40 size 21
        if appraisal40:
            textbutton ("Продать · %d ₽ · 60 мин"%appraisal40) action Confirm("Продать машину за %d ₽?"%appraisal40,Return(appraisal40))
        textbutton "Вернуться · 5 мин" action Return("leave42")

label garage_loop40:
    $ appraisal40=0
    call screen transport40
    if _return=="appraise42":
        $ quote_car40()
        if appraisal40:
            call screen dealer42
            if _return==appraisal40 and appraisal40:
                $ sell_car40(_return)
                call screen dealer42
            else:
                $ auto_note40="Предложение снято."
            $ appraisal40=0
            $ effort26(5,"inventory30")
        jump garage_loop40
    if _return=="map40":
        jump route_map40
    jump daily

label route_map40:
    call screen map24
    if _return=="qsp41":
        call travel41
        jump daily
    if _return=="garage40":
        jump garage_loop40
    if isinstance(_return, tuple) and _return[0]=="drive40":
        $ act(_return[1],True)
        if patrol40:
            call screen patrol_choice40
            $ settle_patrol40(_return)
        jump daily
    if isinstance(_return, tuple):
        $ selected11=_return[1]
        $ socialpage=0
        jump social_loop
    if _return:
        $ act(_return)
    jump daily
