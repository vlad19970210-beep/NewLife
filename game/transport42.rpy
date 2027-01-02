default exit_chance42 = 0
default train_until42 = 0
default bus_until42 = 0

init python:
    # Title, price coordinate, running time coordinate, arrival and ticket addresses.
    train42={
        "pavlovsk":("Павловск",0,0,("pav_train_hall",""),("pav_train_hall","ticket")),
        "gadukino":("Гадюкино",50,15,("train","gadukino"),("train","gadukino_tickets")),
        "communal":("Дачный кооператив",75,25,("train","communal"),("train","communal_tickets")),
        "industrial":("Промышленный район",100,35,("city_industrial_train","inside"),("city_industrial_train","ticket")),
        "center":("Центр города",125,40,("train","center"),("train","center_tickets"))}
    buses42={
        "community":("Дом культуры Павловска",0,0),
        "pavstation":("Вокзал Павловска",5,2),
        "pushkin":("Пушкин",15,10),
        "construction":("Стройка",25,25),
        "gadukino":("Гадюкино",35,50),
        "communal":("Дачный кооператив",45,70),
        "graveyard":("Кладбище",55,80),
        "suburbs":("Пригород",65,90)}
    lines42=(("community","pavstation","pushkin","construction","gadukino"),
             ("gadukino","communal","graveyard","suburbs"))
    platform42=("pav_train_hall","platform")
    hall42=("pav_train_hall","")
    market42=("pav_market","")
    res42=("pav_residential","")
    com42=("pav_commercial","")
    ind42=("pav_industrial","")
    flats42=("pav_complex","start")
    push42=("pushkin","")
    names42={platform42:"Павловск · платформа",market42:"Рынок Павловска",
        res42:"Жилой район Павловска",com42:"Коммерческий район Павловска",
        ind42:"Промышленный район Павловска",flats42:"ЖК «Восемь Пятиэтажек»",
        push42:"Пушкин",("pav_commcenter",""):"Дом культуры Павловска",
        ("gad_road","start"):"Лесная дорога",("gadukino",""):"Гадюкино · центр деревни",
        ("dachi",""):"Дачный кооператив",("graveyard",""):"Кладбище"}
    # A missing fourth entry means equal walking time in each direction.
    paths42=(
        (("city_center",""),("train","center"),5),
        (("city_industrial",""),("road","0"),15),
        (("city_suburbs","start"),("road","1"),15),
        (("road","3"),("bus","graveyard"),1),
        (("road","3"),("graveyard",""),15),
        (("road","5"),("train","communal"),0,15),
        (("road","5"),("dachi",""),15),
        (("road","10"),("gadukino",""),15),
        (("road","10"),("train","gadukino"),15),
        (("road","16"),("bus","construction"),5),
        (("road","19"),push42,5),
        (("road","20"),hall42,15),
        (("road","20"),com42,15),
        (("road","20"),ind42,25,15),
        (("road","20"),market42,15),
        (("bus","graveyard"),("graveyard",""),15),
        (("bus","communal"),("dachi",""),3),
        (("bus","gadukino"),("gad_road","start"),1),
        (("gad_road","start"),("gadukino",""),10),
        (("bus","pushkin"),push42,2),
        (("bus","community"),("pav_commcenter",""),1),
        (("bus","community"),res42,1),
        (("pav_commcenter",""),res42,2),
        (("bus","pavstation"),hall42,2),
        (("bus","pavstation"),market42,4),
        (hall42,market42,3),(hall42,com42,10),(hall42,res42,15),(hall42,ind42,15),
        (hall42,flats42,15),(hall42,push42,15),
        (res42,flats42,2),(res42,com42,5),(res42,ind42,5),(res42,market42,15),(res42,push42,30),
        (com42,ind42,5),(com42,flats42,5),(com42,market42,10),(com42,push42,25),
        (ind42,flats42,5),(ind42,market42,15),(ind42,push42,30),
        (flats42,market42,15),(flats42,push42,30),(market42,push42,20))

    def stop42(pair):
        if pair==platform42: return ("train","pavlovsk",False)
        if pair[0]=="bus": return ("bus",pair[1].split("_")[0],pair[1].endswith("_tickets"))
        for code,data in train42.items():
            if pair in data[3:]: return ("train",code,pair==data[4])
        return None

    def title42(pair):
        if pair in names42: return names42[pair]
        if pair[0]=="road": return "Шоссе · "+pair[1]
        info=stop42(pair)
        if info:
            kind,src,desk=info
            return ("Касса · " if desk else "Вокзал · " if kind=="train" else "Остановка · ")+(train42 if kind=="train" else buses42)[src][0]

    def routes42(kind,src):
        if kind=="train": return [x for x in train42 if x!=src]
        return [x for line in lines42 if src in line for x in line if x!=src]

    def quote42(kind,src,dst,minute):
        rail=kind=="train"
        data=train42 if rail else buses42
        _,p,a=data[src][:3]
        _,q,b=data[dst][:3]
        if rail:
            t=minute-(a if b>a else 40-a)
            interval=30 if t>=1320 or t<60 else 60 if t<240 else 15
            wait=((1447 if b>a else 1442)-t)%interval
        elif max(a,b)<=50:
            # set_bus_wait_time uses communal (70), not community (0).
            t=minute-abs((70 if b>a else 50)-a)
            wait=(1753-t)%(1440 if 13<t<313 else 20)
        else:
            t=minute-(a-50 if b>a else 90-a)
            first,last=(315,1435) if b>a else (305,1425)
            wait=(1440+first-t)%(1440 if t<first or t>last else 20)
        return wait,wait+abs(b-a),abs(p-q)+(25 if rail else 10)

    def options42(add):
        for edge in paths42:
            a,b,n=edge[:3]
            if node41==a: add(b,name41(b),b,n)
            if node41==b: add(a,name41(a),a,edge[-1])
        if node41[0]=="road":
            km=int(node41[1])
            if km<20: add("east42","Идти в сторону Павловска",("road",str(km+1)),20)
            if km>0: add("west42","Идти в сторону Санкт-Петербурга",("road",str(km-1)),20)
            if km==10: add("link42","Железнодорожная платформа",("train","gadukino"))
        if node41==platform42:
            add("hall42","Зайти в здание вокзала",hall42)
            add("stop42","Идти на остановку",("bus","pavstation"),2)
        if day<train_until42 and node41 in (market42,("bus","pavstation"),hall42):
            add("platform42","Выйти к платформам",platform42,2 if node41[0]=="bus" else 0)
        info=stop42(node41)
        if not info: return
        kind,src,desk=info
        rail=kind=="train"
        active=day<(train_until42 if rail else bus_until42)
        stop=train42[src][3] if rail else ("bus",src)
        cash=train42[src][4] if rail else ("bus",src+"_tickets")
        if desk: add("back42","Выйти из кассы",stop,int(rail and src in ("pavlovsk","industrial","center")))
        if node41!=hall42: add("times42","Посмотреть расписание поездов" if rail else "Посмотреть расписание автобусов")
        dests=routes42(kind,src)
        if not desk and not rail and all(quote42(kind,src,d,clock)[0]>60 for d in dests): return
        if not desk and not active:
            if node41!=platform42:
                add("desk42","Подойти к кассе" if rail else "Подойти к билетному автомату",cash)
            return
        if node41==hall42: return
        for dst in dests:
            wait,total,price=quote42(kind,src,dst,clock)
            name=(train42 if rail else buses42)[dst][0]
            target=train42[dst][3] if rail else ("bus",dst)
            add("trip42_"+dst,("Билет · " if desk else "Доехать · ")+name,target,total,price if desk else 0,not desk or wait<=60)
        if desk and src in (("center","industrial","pavlovsk") if rail else ("community","pavstation","pushkin","gadukino","suburbs")):
            for days,cost in zip((1,7,30,365),(250,1250,3750,32500) if rail else (100,500,1500,13000)):
                add("card42_"+str(days),"Проездной · %d дн."%days,stop,0,cost)

    def process42(origin,key,caption,price):
        global train_until42,bus_until42,note41,pending41,exit_chance42
        kind,src,desk=stop42(origin)
        rail=kind=="train"
        if key=="times42":
            rows=[]
            for dst in routes42(kind,src):
                wait,total,fare=quote42(kind,src,dst,clock)
                name=(train42 if rail else buses42)[dst][0]
                rows.append("%s   ·   %02d:%02d → %02d:%02d   ·   %d ₽"%(name,(clock+wait)//60%24,(clock+wait)%60,(clock+total)//60%24,(clock+total)%60,fare))
            note41="\n".join(rows)
            pending41="Закрыть расписание"
        elif key.startswith("card42_"):
            expiry=day+int(key.split("_")[1])
            if rail: train_until42=expiry
            else: bus_until42=expiry
            record26(caption)
            note41=caption
            pending41="Вернуться"
        else:
            if price: record26(caption)
            pending41="Выйти из поезда" if rail else "Выйти на остановке"
            exit_chance42=0
            if renpy.random.randint(0,99)<25:
                if rail:
                    event=renpy.random.randint(1,27)
                    if event==7 and clock+20<1440: effort26(20,"inventory30")
                    note41=incidents42[event]
                    pending41="Завершить поездку"
                else:
                    note41="Это второстепенное событие-заглушка!!\nКлассные вещи будут добавлены сюда!"
                    pending41="Продолжить"
            elif rail:
                exit_chance42=6 if src=="center" and key=="trip42_gadukino" else 5

    def exit42():
        global exit_chance42,note41,pending41
        chance=exit_chance42
        exit_chance42=0
        if renpy.random.randint(0,99)<chance:
            note41=end42
            pending41="Продолжить"
            return True
        return False
