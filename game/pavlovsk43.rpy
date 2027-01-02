default GermanQW = 0
default room43 = ""
default checkout43 = 0
default quote43 = ("",0)
default phase43 = ""
default event43 = 0
default found43 = {}
default goods43 = {}
default purchases43 = 0
default wallet43 = 0

init python:
    station43="pav_train_cleaner"
    manager43=("pav_train_hall_events","manager")
    work43=("pav_train_hall","work")
    wc43=("pav_train_hall","toilet")
    lobby43=("pav_hotel","skip_resepevent")
    admin43=("pav_hotelAdmin","")
    desk43=("pav_hotelReception","")
    offer43=("pav_hotelReception","pay_the_room")
    poster43=("pav_hotel","poster")
    fair43=("pav_train_market","start")
    walk43=("pav_train_market","events")
    titles43={admin43:"Администрация отеля",manager43:"Кабинет начальника станции",work43:"Уборка вокзала",wc43:"Туалеты вокзала",
        ("pav_train_hall","female"):"Женский туалет",("pav_train_hall","male"):"Мужской туалет",
        lobby43:"Отель Павловска · лобби",desk43:"Стойка регистрации",offer43:"Оплата номера",poster43:"Вакансия горничной",
        ("HotelRoom","normal"):"Обычный номер",("HotelRoom","better"):"Люкс",
        fair43:"Привокзальный рынок",walk43:"Торговые ряды"}
    rates43={"normal":500,"better":1500}

    def occupied43():
        return bool(room43) and (day<checkout43 or (day==checkout43 and clock<720))

    def options43(add):
        def link(k,title,target=None,n=0,fee=0,ok=True):
            add("p43_"+k,title,target,n,fee,ok)
        if node41==hall42:
            link("manager","Кабинет начальника станции",manager43)
            link("wc","Туалеты",wc43,1)
            if station43 in hired29 and days29.get(station43)!=day:
                link("work","Работать",work43)
        elif node41==manager43:
            link("hall","Вернуться в зал вокзала",hall42,1)
            if phase43=="office":
                if station43 not in hired29: link("hire","Устроиться уборщицей",manager43,15)
            elif phase43!="hired" and 480<=clock<1020:
                link("office","Зайти в кабинет")
        elif node41==wc43:
            link("hall","Вернуться в зал вокзала",hall42,1)
            for k in ("female","male"):
                pair=("pav_train_hall",k)
                link(k,titles43[pair],pair,1)
        elif node41 in (("pav_train_hall","female"),("pav_train_hall","male")):
            link("wc","Выйти",wc43,1)
        elif node41==work43:
            done=all(zones29.get(i)==day for i in range(3)) and station43 in hired29 and days29.get(station43)!=day
            link("pay" if done else "hall","Вернуться в зал вокзала",hall42,5 if done else 0)
            if station43 in hired29 and days29.get(station43)!=day:
                for i,title in enumerate(("Мыть пол в зале ожидания","Убраться в мужском туалете","Убраться в женском туалете")):
                    if zones29.get(i)!=day: link("clean"+str(i),title,work43,(60,30,30)[i],ok=clock+(61,31,31)[i]<1440)
        elif node41==market42:
            shift=maid36 in hired29 and 960<=clock<1020
            link("hotel","Начать работу горничной" if shift else "Идти к отелю",lobby43,0 if shift else 1)
            link("fair","Привокзальный рынок",fair43,1)
        elif node41==lobby43:
            link("square","Выйти на рыночную площадь",market42,3)
            link("desk","Стойка регистрации",desk43,1)
            if GermanQW>0 and 720<=clock<840: link("admin","Администрация",admin43,1)
            if hotel_step36<=1: link("poster","Объявление о вакансии",poster43,2)
            if occupied43(): link("room","Идти в свою комнату",("HotelRoom",room43))
            if not hotel_lock36("wait",True): link("wait","Ждать начала смены")
            if not hotel_lock36("work",True): link("maid","Работать горничной")
            if wages29.get(maid36,0)>0: link("salary","Получить зарплату",desk43)
        elif node41==admin43:
            link("hotel","Вернуться в холл",lobby43)
            if maid36 not in hired29:
                if phase43=="interview":
                    link("accept","Вполне" if hotel_step36>=3 else "Звучит отлично!",admin43,5 if hotel_step36>=3 else 10)
                else: link("interview","Спросить о работе горничной",admin43,5)
        elif node41==poster43:
            link("hotel","Назад",lobby43)
            link("desk","Подойти к стойке регистрации",desk43,1)
        elif node41==desk43:
            link("hotel","Отойти от стойки",lobby43)
            if phase43=="cancel":
                link("cancelled","Да, отменить бронь",lobby43)
            elif phase43=="select":
                for k,fee in rates43.items():
                    link(k,titles43[("HotelRoom",k)]+" · %d ₽ за ночь"%fee,offer43)
            elif phase43!="asked":
                if hotel_step36==1: link("asked","Спросить про работу горничной")
                if wages29.get(maid36,0)>0: link("collect","Получить деньги")
                if occupied43(): link("cancel","Отменить бронь")
                else: link("select","Снять номер")
        elif node41==offer43:
            kind,nights=quote43
            if kind in rates43 and nights>0 and not occupied43():
                link("paid","Оплатить",lobby43,0,nights*rates43[kind])
            link("decline","Передумать",lobby43)
        elif node41[0]=="HotelRoom":
            link("hotel","Выйти в холл гостиницы",lobby43)
            if occupied43() and room43==node41[1]:
                link("sleep","Лечь спать")
                link("meal","Заказать обслуживание в номер (0:30)",None,25,100,money>=100)
                if room43=="better": link("coffee","Выпить кофе (0:05)",None,10)
        elif node41 in (fair43,walk43): fair_options43(link)

    def perform43(k,target,n,fee,value):
        global node41,note41,pending41,phase43,room43,checkout43,quote43,hotel_step36,money,mood,alcohol10
        if k in ("wait","maid","collect"):
            hotel36_action("work" if k=="maid" else k,True)
            note41=result26
            return
        if k=="sleep":
            act("pav_sleep43")
            note41=note
            return
        if node41 in (fair43,walk43):
            fair_action43(k,target,n,fee)
            return
        if k=="meal":
            if money<fee: return
            money-=fee
        elif not spend_any26(fee): return
        if n: effort26(n,"job29" if k.startswith("clean") else "inventory30")
        node41=target
        phase43=""
        if k in ("office","cancel","select","asked"): phase43=k
        if k=="hire":
            hired29[station43]=day
            misses29[station43]=0
            phase43="hired"
            note41="Ты принята на работу. Нужно убрать зал ожидания и оба туалета."
            record26(note41)
        elif k.startswith("clean"):
            i=int(k[-1])
            zones29[i]=day
            gl_gain("cleaning",renpy.random.randint(0,2))
            mood=clamp(mood-(6 if i==0 else 10))
            note41=station29[i]+" · уборка завершена."
            pending41="Продолжить" if i==0 else "Выйти из туалета"
        elif k=="pay":
            days29[station43]=day
            count29[station43]=count29.get(station43,0)+1
            pay=j29[station43][6]
            money+=pay
            mood=clamp(mood+5)
            note41="Уборка вокзала · +%d ₽"%pay
            record26(note41)
        elif k=="interview":
            phase43=k
            note41="Смена с 16:00 до 19:00. Оплата за смену — 375 ₽."
        elif k=="accept":
            hired29[maid36]=day
            hotel_step36=3
            note41="Ты принята на работу горничной."
            record26(note41)
        elif k=="poster":
            hotel_step36=1
            note41="В отель требуется горничная. Обращаться на стойку регистрации."
        elif k=="asked":
            hotel_step36=2
            note41="Управляющий Герман Леонидович обычно в кабинете с 12:00 до 14:00."
        elif k in rates43:
            if not value or value<1:
                node41=lobby43
                quote43=("",0)
                return
            quote43=(k,value)
            note41="%s · %d ночей · %d ₽"%(titles43[("HotelRoom",k)],value,value*rates43[k])
            if not can_afford26(value*rates43[k]): note41+=" · недостаточно денег"
        elif k=="paid":
            room43,nights=quote43
            checkout43=day+nights
            quote43=("",0)
            note41="Ключ получен · выезд в день %d до 12:00 · −%d ₽"%(checkout43,fee)
            record26(note41)
        elif k=="decline": quote43=("",0)
        elif k=="cancelled":
            room43,checkout43="",0
            note41="Бронь отменена."
        elif k=="room": note41="Оплачено ночей · %d"%(checkout43-day)
        elif k=="meal":
            restore31("Обслуживание в номере",60,30 if water>=100 else 60,10,0,7)
            record26("Обслуживание в номере · −100 ₽")
            note41=result26
        elif k=="coffee":
            alcohol10=max(0,alcohol10-60)
            restore31("Кофе",0,20 if water>=100 else 40,5,10,1,False)
        if node41==lobby43 and not occupied43(): room43,checkout43="",0
