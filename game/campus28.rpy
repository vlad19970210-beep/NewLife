# State is local to the campus. Old saves get defaults without resetting grades.
default cp_room = "square"
default cp_message = ""
default cp_friends = {}
default cp_met = {}
default cp_lunch = (0,"")
default cp_stock = {}
default cp_book = ""
default cp_pages = 0
default cp_due = 0
default cp_fine = 0

init python:
    cp_names = dict(first="Первый этаж",laundry="Прачечная",square="Университетская площадь", library="Библиотека", cafe="Столовая",
        shop="Магазин у кампуса", lobby="Вестибюль общежития", lift="Лифт", hall="Десятый этаж",
        room="Комната с Викой", lounge="Гостиная", kitchen="Общая кухня", shower="Душевая")
    cp_routes = dict(square=(("lobby",8),("room",7),("library",7),("cafe",2),("shop",3)),
        library=(("square",5),), cafe=(("square",0),), shop=(("square",2),),
        lobby=(("lift",2),("square",1)), lift=(("hall",1),("first",1),("square",1)),
        first=(("lift",2),("laundry",0),("square",1)), laundry=(("first",1),),
        hall=(("room",1),("lounge",1),("kitchen",1),("shower",1),("lift",2),("square",6)),
        room=(("hall",1),), lounge=(("hall",1),), kitchen=(("hall",1),), shower=(("hall",1),))
    cp_staff = {"edu":("Ковалёв","Пастернак","Ковальчук"),"med":("Куделина","Маринова","Борисов")}
    cp_titles = ("Приключения","Фэнтези","Роман","Естествознание","Научная фантастика")
    # food_menu, food and beverage: price, time, satiety, water, health, mood.
    cp_menu = (
        ("Пирожки с овощами",100,15,40,-10,10,2),("Блины с селёдкой",190,15,50,-10,10,1),
        ("Голубцы",210,20,60,20,10,2),("Пожарские котлеты",290,20,70,-10,15,1),
        ("Сэндвич Рубен",340,25,110,-10,20,2),("Вода",0,1,0,50,0,0),
        ("Квас",60,10,0,60,0,0),("Сок",80,10,0,80,0,0),("Чай со специями",120,10,0,50,0,0),
        ("Чёрный кофе",130,10,0,40,0,0),("Молочный коктейль",200,10,5,100,0,0))
    cp_goods = (("Продукты",1,80),("Печенье",10,400),("Вода",1,100),("Бутерброд",1,100),
                ("Тампоны",20,400),("Прокладки",20,100),("Шампунь",30,250))

    def cp_student():
        return u_term>0 and u_status in ("active","passed","limit")

    def cp_open(dest,t):
        w=u_weekday()
        if dest=="library": return 480<=t<1440 if w<5 else 540<=t<1380
        if dest=="cafe": return w<5 and 600<=t<1020
        if dest=="shop": return 480<=t<1380
        if dest in ("room","lift","hall"): return cp_student()
        return True

    def cp_debt():
        return max(0,day-cp_due)*50 if cp_book else cp_fine

    def cp_people():
        if cp_room=="room" and 900<=clock<1200: return ["Вика"]
        if cp_room=="library" and 900<=clock<1020:
            return (["Кендра"] if u_weekday()<4 else [])+(["Артём из университета"] if u_date().year>2023 and u_weekday()<5 else [])
        if u_weekday()>3: return []
        if cp_room=="cafe" and 750<=clock<795:
            return ["Катя"]+([cp_lunch[1]] if clock<780 and cp_lunch[0]==day and cp_lunch[1] else [])
        return []

    def cp_roll():
        global cp_lunch
        if cp_room=="cafe" and u_weekday()<4 and 750<=clock<780 and cp_lunch[0]!=day:
            names={5:"Кендра",6:"Джибрил"}
            if u_date().year>2023: names.update({1:"Лазарь",2:"Димка",3:"Маркус"})
            cp_lunch=(day,names.get(renpy.random.randint(1,10),""))

    def cp_options():
        if place!="Кампус": return {}
        rows={}
        def add(key,title,n=0,price=0):
            if clock+n>=1440: return
            caption=title+(" · %d ₽"%price if price else "")+(" · %d мин"%n if n else "")
            rows[key]=(caption,n,price,can_afford26(price))
        for dest,n in cp_routes[cp_room]:
            if cp_open(dest,clock): add("go:"+dest,cp_names[dest],n)
        if cp_room!="square" and (not rows or (cp_room=="hall" and "go:square" not in rows)): add("go:square","Выйти до полуночи",1439-clock)
        if not cp_open(cp_room,clock): return rows
        for person in cp_people():
            minutes=15 if person=="Вика" else 5
            if person=="Артём из университета":
                score=cp_friends.get(person,0)+1
                minutes+=10 if score>=50 else 5 if score>=20 else 0
            add("talk:"+person,person+" · поговорить",minutes)
            if person=="Вика": add("joint","Вместе за учебники",60)
        if cp_room=="library":
            for key,title in u_options():
                if key.startswith("lib"): add(key,u_title(u_courses()[int(key[-1])]),30)
            add("walk","Пройтись между стеллажами",15)
            if cp_book: add("return","Вернуть книгу")
            elif cp_fine: add("fine","Оплатить долг",0,cp_fine)
            else:
                for title in cp_titles: add("loan:"+title,"Взять · "+title)
        elif cp_room=="cafe":
            for i,(name,price,n,*_) in enumerate(cp_menu): add("meal:"+str(i),name,n,price)
        elif cp_room=="shop":
            for name,qty,price in cp_goods:
                if name in ("Вода","Бутерброд") and cp_stock.get(name): continue
                add("buy:"+name,name+" × %d"%qty,0,price)
            if bank26>=1000: add("cash","Снять 1 000 ₽",5)
            if money>=1100: add("deposit","Внести 1 000 ₽ · комиссия 100 ₽",5)
        elif cp_room=="room":
            add("sleep","Спать до 08:00")
        elif cp_room=="lounge":
            add("tv","Смотреть телевизор",30)
            add("rest","Отдохнуть",15)
            if money>=80:
                add("snack","Автомат · снек за наличные",2,80)
                add("energy","Автомат · энергетик за наличные",2,80)
        elif cp_room=="kitchen" and food: add("eat","Поесть · 1 порция",20)
        elif cp_room=="shower": add("wash","Принять душ",15)
        if cp_room=="laundry" and dirty_count301():
            add("wash_all","Постирать все вещи",dorm_time301())
        if cp_room=="shower":
            for k in care301:
                if not reason301(k): add(k,"Использовать · "+kit30[k],2)
            if active301(): add("discard301","Выбросить использованное средство")
        if cp_room in ("room","library") and cp_pages:
            add("read","Читать · "+cp_book,60)
        if cp_stock.get("Вода"): add("water","Выпить воду из бутылки",1)
        if cp_stock.get("Бутерброд"): add("sandwich","Съесть бутерброд",5)
        if cp_stock.get("Печенье"): add("cookie","Съесть печенье",5)
        return rows

    def cp_act(key):
        global cp_room,cp_message,cp_book,cp_pages,cp_due,cp_fine,bank26,money
        global food,water,fullness,health,mood,madeup,sweat,gl_hair
        row=cp_options().get(key)
        if not row or not row[3]: return
        title,n,price,_=row
        if key in care301 or key=="discard301":
            care_action301("remove" if key=="discard301" else key)
            cp_message=receipt30
            return
        if key.startswith("lib"):
            u_act(key)
            cp_message=u_msg
            return
        if key=="sleep":
            act("dorm_sleep")
            cp_message="Утро в общежитии. "+u_head()
            if not cp_student(): cp_room="square"
            return
        if not spend_any26(price): return
        if n: effort26(n,"campus")
        kind,_,arg=key.partition(":")
        cp_message=title
        if kind=="go":
            cp_room=arg
            cp_message=""
        elif kind=="talk" or key=="joint":
            who=arg or "Вика"
            first=cp_met.get(who)!=day
            gain=3 if who=="Вика" and first else 0 if who=="Вика" else 1
            cp_friends[who]=min(100,cp_friends.get(who,0)+gain)
            cp_met[who]=day
            if key=="joint":
                gl_gain("intel",1)
                cp_message="Мы с Викой разобрали задания из учебника."
            elif who=="Вика": cp_message="Вика рассказывает о вечеринках. Потом мы обсуждаем косметику."
            elif cp_room=="library":
                gl_gain("chrsm",renpy.random.randint(1,2))
                cp_message="Поговорили с Кендрой между занятиями." if who=="Кендра" else ("Артём занят учёбой." if n==5 else "Обсудили занятия и жизнь в общежитии." if n==15 else "Артём предложил поговорить позже в кафе.")
            else: cp_message=who+" · поговорили за обедом."
        elif kind=="meal":
            _,_,_,f,w,h,m=cp_menu[int(arg)]
            fullness,water,health,mood=clamp(fullness+f),clamp(water+w),clamp(health+h),clamp(mood+m)
        elif kind=="buy":
            qty=next(q for name,q,p in cp_goods if name==arg)
            if arg=="Продукты": food+=qty
            else: cp_stock[arg]=cp_stock.get(arg,0)+qty
        elif key=="cash":
            bank26-=1000
            money+=1000
        elif key=="deposit":
            money-=1100
            bank26+=1000
        elif kind=="loan":
            cp_book,cp_pages,cp_due=arg,renpy.random.randint(400,600),day+14
            cp_message="Книга выдана на две недели. Просрочка стоит 50 ₽ в день."
        elif key=="return":
            cp_fine=cp_debt()
            cp_book,cp_pages,cp_due="",0,0
        elif key=="fine": cp_fine=0
        elif key=="read":
            science=cp_book=="Естествознание"
            cp_pages=max(0,cp_pages-(70 if science else 80)-renpy.random.randint(0,40))
            if not cp_pages:
                if science: gl_gain("intel",renpy.random.randint(3,6))
                cp_message="Книга прочитана."
            mood=clamp(mood+(1 if cp_pages else 2))
        elif key=="walk": cp_message="За стеллажом студентка устроилась с книгой прямо на полу."
        elif key in ("tv","rest"): mood=clamp(mood+(2 if key=="tv" else 1))
        elif key=="snack":
            fullness,health,mood=clamp(fullness+20),clamp(health+10),clamp(mood+1)
        elif key=="energy":
            fullness,water=clamp(fullness+10),clamp(water+50)
        elif key=="eat":
            food-=1
            fullness=clamp(fullness+50)
        elif key=="wash_all":
            clean301()
            cp_message="Все вещи постираны."
        elif key=="wash":
            madeup=False
            wear13[11]=-1
            sweat=0
            shower30()
        elif key in ("water","sandwich","cookie"):
            cp_stock[dict(water="Вода",sandwich="Бутерброд",cookie="Печенье")[key]]-=1
            meal30(dict(water="food_water",sandwich="food_sandwich",cookie="food_biscuits")[key])
        cp_roll()

label campus28:
    call screen campus_panel28
    if _return=="exit":
        jump university27
    $ cp_act(_return)
    jump campus28

screen campus_panel28():
    style_prefix "edit"
    add Solid("#0d1722")
    $ back28=("go:square" if "go:square" in cp_options() else next(iter(cp_options()),"exit")) if cp_room!="square" else "exit"
    key "game_menu" action Return(back28)
    text cp_names[cp_room] pos (42,28) size 25 bold True
    text ("%s   %s   %02d:%02d    ·    %d ₽    /    карта %d ₽"%(weekdays[u_weekday()],u_date().strftime("%d.%m"),clock//60,clock%60,money,bank26)) pos (479,34) size 17
    textbutton ("К занятиям" if cp_room=="square" else "Назад") action Return(back28) pos (1070,24)
    frame:
        pos (36,86)
        xysize (616,558)
        padding (22,20)
        vbox:
            spacing 11
            text u_head() color "#91e3cc" size 19 xmaximum 565
            text ("Сытость %d   ·   Вода %d   ·   Настроение %d"%(fullness,water,mood)) size 18
            if cp_room=="square":
                text "Библиотека    пн–пт 08–24   сб–вс 09–23\nСтоловая        пн–пт 10–17\nМагазин         ежедневно 08–23" size 18 line_spacing 5
                if u_term:
                    for idx28,course28 in enumerate(u_courses()):
                        text (u_title(course28)+"  ·  "+cp_staff[u_major][idx28]) size 17 xmaximum 562
                else:
                    text "Для прохода к лифту нужен студенческий билет." size 17
            elif not cp_open(cp_room,clock):
                text "Закрыто" size 21
            elif cp_room=="cafe" and u_weekday()<4 and clock<795:
                text "Третья пара начинается в 13:15." size 18
            elif cp_room=="laundry":
                text ("Вещей для стирки · %d"%dirty_count301()) size 18
            elif cp_room=="shower":
                text care_status301() size 17 xmaximum 540
            elif cp_room=="room":
                text ("Вика спит." if 240<=clock<480 else "Вика в комнате." if cp_people() else "Вики сейчас нет.") size 18
            if cp_book:
                text ("%s · осталось %d стр. · вернуть до %s включительно"%(cp_book,cp_pages,u_date(cp_due).strftime("%d.%m"))) size 17 xmaximum 563
            if cp_debt():
                text ("Долг библиотеке · %d ₽"%cp_debt()) size 18 color "#efc388"
            text ("Продукты × %d"%food+"".join("   ·   %s × %d"%(k,v) for k,v in cp_stock.items() if v)) size 16 xmaximum 561 color "#b9d1df"
            if cp_friends:
                text ("Знакомые    "+"    ".join("%s %d"%(k,v) for k,v in cp_friends.items())) size 17 xmaximum 562
    frame:
        pos (670,86)
        xysize (575,558)
        padding (18,16)
        hbox:
            viewport id "campActions":
                xysize (523,525)
                draggable True
                mousewheel True
                vbox:
                    spacing 6
                    for k28,row28 in cp_options().items():
                        textbutton row28[0] action Return(k28) sensitive row28[3] xsize 515 padding (10,8) text_size 17
            vbar value YScrollValue("campActions") xsize 10 ysize 525 unscrollable "hide" base_bar Solid("#354959") thumb Solid("#91e3cc")
    text cp_message pos (40,659) xmaximum 1190 size 17 color "#efd2a8"
