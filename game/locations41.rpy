define crowd41 = ('Вагон почти пуст, кроме тебя здесь всего один-два пассажира. Так непривычно видеть метро таким безлюдным — даже немного жутковато. Поскольку места много, ты выбираешь самый чистый уголок и устраиваешься поудобнее.', 'В вагоне довольно свободно, и ты без труда находишь свободное место. Здесь достаточно места, чтобы устроиться поудобнее. Немногочисленные пассажиры погружены в свои мысли и не обращают на тебя внимания.', 'Вагон заполнен людьми. Все сидячие места заняты, но стоящих пассажиров пока немного. Ты находишь свободное место у стены и устраиваешься поудобнее.', 'Вагон битком набит людьми, большинство вынуждено стоять — свободных мест нет. Здесь так тесно, что люди буквально прижаты друг к другу. Ты с трудом протискиваешься внутрь и чувствуешь, как чужие тела плотно прижимаются к тебе, делая поездку крайне некомфортной.')
define voice41 = ('Когда ты заходишь в кабинет, ты видишь мужчину средних лет с длинными волосами, собранными в хвост. Он оценивающе смотрит на тебя. "Ты здесь, чтобы научиться петь?" — спрашивает он хорошо поставленным голосом. Ты киваешь и протягиваешь ему 500 ₽. Он кладёт деньги в карман и представляется. "Я Алексей, а тебя как зовут?" Ты называешь своё имя, он кивает и сразу переходит к занятию. Ты даже не замечаешь, как пролетает час. Ты выходишь, а мужчина вежливо прощается.', 'Ты заходишь в небольшой кабинет, полная ожидания. Алексей сидит за пианино и указывает тебе на стул рядом. Он просит тебя пропеть гаммы, пока он играет каждую ноту. Ты быстро набираешься уверенности, и он касается твоего колена, когда у тебя получается хорошо. Через час ты чувствуешь усталость, но понимаешь, что узнала больше о пении. "У тебя хороший голос," — говорит Алексей, — "но нужно поработать над дыханием и контролем," — он касается твоей груди и горла, произнося эти слова.', 'Ты заходишь в кабинет, готовая к новому уроку. Алексей, как обычно, сидит за пианино и жестом приглашает тебя занять место. Он просит тебя пропеть разогревочные гаммы, пока он играет. Ты уже довольно опытна и быстро справляешься. В середине урока Алексей даёт тебе новый нотный лист и начинает играть, предлагая тебе подхватить. После занятия ты чувствуешь усталость, но желание продолжать.')
default node41 = ("city_residential","")
default until41 = 0
default massage41 = -1
default attended41 = -1
default voice_day41 = -1
default alexey41 = 0
default chips41 = 0
default stake41 = 0
default note41 = ""
default pending41 = ""
default payout41 = 0

init python:
    # Each edge is local to ($loc, $loc_arg). No transitive travel.
    stations41 = {
        "suburbs": ("Пригород",0,0,"start",20),
        "industrial": ("Промышленный район",5,3,"",5),
        "residential": ("Спальный район",10,11,"",5),
        "center": ("Центр города",20,20,"",5),
        "island": ("Васильевский остров",25,25,"",5)}
    rooms41 = {"drivingschool":"201 · Автошкола","masseuse":"203 · Курсы массажа",
               "secretarialschool":"204 · Секретарское дело","singingtutor":"213 · Уроки вокала"}
    hall41 = "city_commcenter"
    rail41 = "city_industrial_train"
    ind41 = ("city_industrial","")
    park41 = ("city_park","start")
    lake41 = ("city_lake","start")
    bus41 = ("bus","suburbs")
    walks41 = (
        (("city_residential",""),park41,20,20),
        (("city_residential",""),lake41,40,40),
        (("city_center",""),park41,35,35),
        (ind41,park41,60,60),
        (ind41,(rail41,"outside"),15,15),
        (lake41,(rail41,"outside"),60,60),
        ((rail41,"outside"),(rail41,"inside"),2,2),
        ((rail41,"inside"),(rail41,"toilet"),1,1),
        (("city_suburbs","start"),bus41,5,5),
        (("city_island",""),("uni_grounds",""),1,5))
    names41 = {park41:"Городской парк",lake41:"Озеро",bus41:"Автовокзал",
        ("uni_grounds",""):"Территория университета",(rail41,"outside"):"Площадь у вокзала",
        (rail41,"inside"):"Здание вокзала",(rail41,"toilet"):"Туалет вокзала",
        (hall41,"start"):"Дом культуры",(hall41,"lessons"):"Дом культуры · занятия"}
    casino41 = {"outside":"Казино","foyer":"Фойе","cashier":"Касса","roulette":"Рулетка",
        "roulette_bet1":"Ставка","roulette_bet2":"Поле рулетки","roulette_result":"Результат"}
    fields41 = ("Красное","Чёрное","Чётное","Нечётное","1–18","19–36","1–12","13–24","25–36",
                "Колонка 1","Колонка 2","Колонка 3","Конкретное число")

    def name41(pair):
        if pair[0]=="city_marketwork": return "Лоток Артура"
        if pair[0]=="city_market" and pair not in titles45:
            return {"hello":"Ателье","ask":"Ателье","tailor":"Ателье","resize":"Выбери вещи для перешива","clo":"Одежда","sell":"Продажа вещей"}.get(pair[1],"Городской рынок")
        if pair in titles45: return titles45[pair]
        if pair[0] in titles44: return titles44[pair[0]]
        if pair not in names41:
            extra=title42(pair)
            if extra: return extra
        if pair in titles43: return titles43[pair]
        loc,arg=pair
        if loc=="metro":
            return ("Билетный автомат · " if arg.endswith("_tickets") else "Метро · ")+stations41[arg.split("_")[0]][0]
        if loc=="casino": return casino41[arg]
        if pair in names41: return names41[pair]
        if loc==hall41: return rooms41[arg]
        return stations41[loc[5:]][0]

    def wait41(pos,forward):
        t=clock-(pos if forward else 25-pos)
        first,last=(241,1426) if forward else (244,1429)
        return (1440+first-t)%(1440 if t<=first or t>last else 5)

    def trip41(src,dst):
        a,b=stations41[src],stations41[dst]
        forward=b[2]>a[2]
        wait=wait41(a[2],forward)
        distance=abs(a[2]-b[2])
        # metro calls set_metro_wait_time without origin when boarding.
        actual=(8 if (src,dst)==("suburbs","residential") else distance)+wait41(0,forward)
        return wait,distance+wait,actual,abs(a[1]-b[1])+5

    def choices41():
        loc,arg=node41
        rows={}
        def add(key,title,target=None,minutes=0,price=0,allowed=True,shown=None):
            caption=title
            if minutes or shown: caption+=" · %d мин"%(minutes if shown is None else shown)
            if price: caption+=" · %d ₽"%price
            rows[key]=(caption,target or node41,minutes,price,allowed and clock+minutes<1440 and can_afford26(price) and not open_date20())
        if pending41:
            add("continue",pending41,("casino","roulette_bet1") if loc=="casino" and arg=="roulette_result" else None,1 if node41==work43 or (loc=="casino" and arg in ("roulette_result","cashier")) else 0)
            return rows
        options42(add)
        options43(add)
        options44(add)
        options45(add)
        work_options46(add)
        cloth_options46(add)
        for a,b,out,back in walks41:
            if node41==a: add(b,name41(b),b,out)
            if node41==b: add(a,name41(a),a,back)
        for sid,station in stations41.items():
            city=("city_"+sid,station[3])
            if node41==city:
                if sid=="island": add("quick","Пойти к метро",("metro",sid))
                add("metro","Станция метро",("metro",sid),station[4])
            if node41==("metro",sid):
                add("walk","Пешком · "+station[0],city,station[4])
        if 240<=clock<1380:
            if node41==bus41: add("busmetro","Станция метро",("metro","suburbs"),15)
            if node41==("metro","suburbs"): add("bus","Автовокзал",bus41,15)
        if loc=="metro":
            src=arg.split("_")[0]
            machine=arg.endswith("_tickets")
            active=day<until41
            available=any(trip41(src,d)[0]<=60 for d in stations41 if d!=src)
            if machine: add("back","Выйти из кассы",("metro",src))
            add("schedule","Посмотреть расписание метро")
            if available and not active and not machine:
                add("machine","Подойти к билетному автомату",("metro",src+"_tickets"))
            if machine or active:
                for dst in stations41:
                    if src==dst: continue
                    wait,shown,actual,fare=trip41(src,dst)
                    if wait<=60 or machine:
                        add("ride_"+dst,("Доехать · " if active else "Билет · ")+stations41[dst][0],
                            ("metro",dst),actual,0 if active else fare,wait<=60,shown)
            if not active and (machine or (src in ("industrial","suburbs") and available)):
                for days,price in ((1,50),(7,250),(30,750),(365,6500)):
                    add("pass_"+str(days),"Проездной · %d дн."%days,("metro",src),0,price)
        if node41==ind41:
            if u_weekday()<5 and 540<=clock<1020: add("hall","Дом культуры",(hall41,"start"),5)
            if years>=18: add("casino","Казино",("casino","outside"),10)
        if loc==hall41:
            if arg in ("start","lessons"): add("leave","Выйти из Дома культуры",ind41,5)
            if arg=="start": add("enter","Войти в здание",(hall41,"lessons"))
            if arg=="lessons":
                for room in rooms41: add(room,rooms41[room],(hall41,room))
            if arg in rooms41: add("back","Вернуться",(hall41,"lessons"))
            if arg=="drivingschool" and not course_reason40(True):
                title="Оплатить курс" if lessons40<0 else "Занятие по вождению" if lessons40<11 else "Теоретическое занятие" if lessons40==11 else "Экзамен по вождению"
                add("drive",title,minutes=0 if lessons40<0 else 120,price=30000 if lessons40<0 else 0)
            if arg=="secretarialschool" and course29<11 and lesson29!=day:
                add("secretary","Оплатить курс" if course29<0 else "Получить диплом" if course29==10 else "Занятие по секретарскому делу",
                    minutes=0 if course29<0 else 15 if course29==10 else 120,price=15000 if course29<0 else 0)
            if arg=="masseuse" and massage41<10 and attended41!=day:
                add("massage","Оплатить курс" if massage41<0 else "Занятие по массажу",minutes=0 if massage41<0 else 120,price=10000 if massage41<0 else 0)
            if arg=="singingtutor" and voice_day41!=day:
                add("voice","Урок вокала",minutes=60,price=500,allowed=money>=500)
        if loc=="casino":
            def table(key,title,room,n): add(key,title,("casino",room),n)
            if arg=="outside":
                add("street","Промышленный район",ind41,10)
                if years>=18: table("foyer","Зайти в казино","foyer",1)
            if arg=="foyer":
                table("exit","Выйти на улицу","outside",0)
                table("cashier","Подойти к кассе","cashier",5)
                table("roulette","Подойти к рулетке","roulette",1)
            if arg in ("cashier","roulette"): table("foyer","Вернуться в фойе","foyer",1)
            if arg=="cashier":
                if chips41: add("sell","Обменять фишки на деньги")
                if chips41<1000 and funds26()>0: add("buy","Обменять деньги на фишки")
            if arg=="roulette": table("play","Играть в рулетку","roulette_bet1",1)
            if arg=="roulette_bet1":
                table("leave","Отойти от стола","roulette",1)
                if chips41: table("bet","Сделать ставку","roulette_bet2",1)
            if arg=="roulette_bet2":
                table("refund","Передумать","roulette_bet1",1)
                for i,title in enumerate(fields41): table("spin_"+str(i),title,"roulette_result",5)
        return rows

    def multiplier41(field,num,pick):
        red=(1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36)
        # Literal casino/roulette_result predicates, including zero and column overlaps.
        hits=(num in red,num>0 and num not in red,num%2==0,num%2==1,
              1<=num<=18,19<=num<=36,1<=num<=12,13<=num<=24,25<=num<=36,
              num in range(1,37,3),num in (2,3) or num in range(8,36,3),
              num in (3,4) or num in range(9,37,3),num==pick)
        return (2 if field<6 else 3 if field<12 else 37) if hits[field] else 0

    def go41(origin,key,value=None):
        global node41,until41,massage41,attended41,voice_day41,alexey41,money
        global chips41,stake41,payout41,note41,pending41
        if origin!=node41: return
        row=choices41().get(key)
        if not row or not row[4]: return
        caption,target,n,price,enabled=row
        if key in ("buy","sell","bet","spin_12"):
            limit={"buy":min(funds26(),1000-chips41),"sell":chips41,"bet":chips41,"spin_12":36}[key]
            if value is None or not (0 if key=="spin_12" else 1)<=value<=limit:
                note41="Допустимый диапазон · %d–%d"%(0 if key=="spin_12" else 1,limit)
                return
        if key=="continue" and exit_chance42 and exit42(): return
        note41=pending41=""
        if str(key).startswith("a46_"):
            work_action46(key[4:],target,n,value)
            return
        if str(key).startswith("c46_"):
            cloth_action46(key[4:],target,n,price)
            return
        if str(key).startswith("p45_"):
            perform45(key,target,n,price)
            return
        if str(key).startswith("p44_"):
            perform44(key[4:],target,n,price)
            return
        if str(key).startswith("p43_"):
            perform43(key[4:],target,n,price,value)
            return
        if key in ("drive","secretary"):
            if key=="drive": course40(lessons40,True)
            else: train29(True)
            note41=result26
            return
        if key=="voice": money-=price
        elif not spend_any26(price): return
        if n: effort26(n,"inventory30")
        node41=target
        if key=="times42" or str(key).startswith(("card42_","trip42_")):
            process42(origin,key,caption,price)
        elif key=="schedule":
            src=origin[1].split("_")[0]
            note41="\n".join(stations41[s][0]+" · %02d:%02d – %02d:%02d · каждые 5 мин"%(first//60,first%60,(first+1185)//60%24,(first+1185)%60) for s,first in (("island",241+stations41[src][2]),("suburbs",244+25-stations41[src][2])) if src!=s)
            pending41="Перестать смотреть расписание"
        elif str(key).startswith("pass_"):
            until41=day+int(key[5:])
            note41=caption
            record26(caption)
        elif str(key).startswith("ride_"):
            if price: record26(caption)
            chance=9 if origin[1].split("_")[0]=="island" and target[1]=="center" else 25
            if renpy.random.randint(1,100)<=chance:
                h=clock//60
                lo=0 if h>=22 or h<7 else 1 if 9<=h<16 or 18<=h<22 else 2
                note41=crowd41[renpy.random.randint(lo,lo+1)]
            pending41="Выйти на станции"
        elif key=="voice":
            alexey41+=1
            voice_day41=day
            gl_gain("vokal",renpy.random.randint(5,10))
            note41=voice41[min(2,alexey41-1)]
            record26(caption)
        elif key=="massage":
            massage41+=1
            if price: record26(caption)
            else: attended41=day
            note41="Сертификат массажистки получен." if massage41==10 else "Курсы массажа · %d из 10"%massage41
        elif key in ("buy","sell"):
            if key=="buy":
                if not spend_any26(value): return
                chips41+=value
            else:
                chips41-=value
                money+=value
            note41=caption+" · %d ₽"%value
            record26(note41)
            pending41="Продолжить"
        elif key=="bet":
            chips41-=value
            stake41=value
        elif key=="refund":
            chips41+=stake41
            stake41=0
        elif str(key).startswith("spin_"):
            num=renpy.random.randint(0,36)
            payout41=stake41*multiplier41(int(key[5:]),num,value)
            stake41=0
            note41="Выпало %d"%num
            pending41="Ты выигрываешь %d"%payout41 if payout41 else "Ты проигрываешь"
        elif key=="continue" and origin==("casino","roulette_result"):
            chips41+=payout41
            payout41=0

screen routes41():
    style_prefix "edit"
    if not shift46():
        key "game_menu" action Return("leave42")
    add Solid("#0d1722")
    text "Санкт-Петербург" pos (54,32) color "#91e3cc" size 23
    text ("День %d   ·   %02d:%02d   ·   наличные %d ₽   ·   банк %d ₽"%(day,clock//60,clock%60,money,bank26)) pos (360,35) size 19
    if not shift46():
        textbutton "К игре" pos (1100,22) action Return("leave42")
    text name41(node41) pos (54,88) size 34 bold True
    vbox:
        pos (54,155)
        xsize 1170
        spacing 12
        if node41[0]=="casino":
            text ("Фишки · %d     Ставка · %d"%(chips41,stake41)) size 21 color "#f5cf94"
        if node41[0]=="metro" and day<until41:
            text ("Проездной действует ещё %d дн."%(until41-day)) size 20 color "#91e3cc"
        if stop42(node41):
            $ left42=(train_until42 if stop42(node41)[0]=="train" else bus_until42)-day
            if left42>0:
                text ("Проездной действует ещё %d дн."%left42) size 20 color "#91e3cc"
        if note41:
            text note41 size 20 color "#c5d6e7" xmaximum 1070
        if open_date20():
            text "Сначала заверши встречу." size 20
        $ rows41=list(choices41().items())
        hbox:
            spacing 20
            for column41 in (rows41[:7],rows41[7:]):
                vbox:
                    spacing 7
                    for key41,row41 in column41:
                        textbutton (row41[0]) action Return((node41,key41)) sensitive (row41[4]) xsize 558 padding (12,8) text_size 19

label travel41:
    if node41 in carts44:
        call screen cart_view44
    else:
        call screen routes41
    if _return=="leave42":
        return
    $ origin41,action41=_return
    $ value41=None
    if action41=="a46_price":
        $ raw41=renpy.input("Введи стоимость",allow="0123456789",length=9)
        $ value41=int(raw41 or "0")
    if action41 in ("p43_normal","p43_better"):
        $ raw41=renpy.input("На сколько дней ты хочешь остановиться?",allow="0123456789",length=9)
        $ value41=int(raw41 or "0")
    if action41=="exit" and chips41:
        menu:
            "У тебя остались фишки."
            "Выйти на улицу":
                pass
            "Остаться":
                jump travel41
    if action41 in ("buy","sell","bet","spin_12"):
        $ raw41=renpy.input("Выбери число от 0 до 36" if action41=="spin_12" else "Количество фишек",allow="0123456789",length=12)
        if not raw41:
            jump travel41
        $ value41=int(raw41)
    $ go41(origin41,action41,value41)
    jump travel41
