# One fictional business per zone. Prices, hours and travel times are game balance.
# name, kind, opens, closes, minutes, price, action, local description
define -10 nightlife25 = (
    ("Бар «Платформа»","bar",17,24,30,120,"Заказать лимонад","Из окон видны огни электричек. По вечерам здесь играют в настольные игры."),
    ("Спа «Тихая вода»","spa",9,22,90,480,"Сходить на спа-процедуры","Мягкий свет, тёплый бассейн и тихая комната отдыха."),
    ("Бельё «Муар»","shop",10,22,0,0,"Открыть каталог бутика","На витрине бельё и чулки. Покупки появятся в гардеробе."),
    ("Клуб «Орбита»","club",18,24,90,320,"Пойти танцевать","Под куполом медленно вращается световой шар. У сцены собираются танцоры."),
    ("Бар «После восьми»","bar",18,24,30,180,"Заказать безалкогольный коктейль","За стойкой спорят о кино, за дальним столом кто-то рисует портреты гостей."),
    ("Ресторан «Высота»","dinner",17,24,90,1250,"Выбрать дегустационное меню","С верхнего этажа видна река. На столиках уже горят свечи."),
    ("Отель «Аллея»","hotel",16,24,0,850,"Снять номер до утра","Небольшой отель у парка. Утром можно продолжить путь отсюда."),
    ("Ресторан «Своды»","dinner",13,23,60,890,"Заказать ужин","В старых палатах подают сезонное меню и горячий чай."),
    ("Вечеринка «Пирс»","private",19,24,90,550,"Пройти по приглашению","Закрытый вечер у реки. Приглашение дают в одном из двух клубов."),
    ("Клуб «Ритм»","club",19,24,90,420,"Танцевать под живую музыку","За стеклянной стеной мерцают прожекторы стадиона."),
    ("Бутик «Линия»","shop",10,21,0,0,"Открыть каталог бутика","Небольшая коллекция кружевного белья и чулок. Действуют скидки гардероба."),
    ("Отель «Фонари»","hotel",15,24,0,1100,"Снять номер до утра","Из номера видны крыши Таганки. В стоимость входит завтрак."))
# name, zone, daily rate, move cost, sleep mood
define -10 rentals25 = (
    ("Квартира",0,0,0,0),
    ("Студия у парка",6,700,1400,2),
    ("Лофт на Чистых",4,950,2600,4),
    ("Апартаменты в Сити",5,1400,4900,6),
    ("Дача у леса",1,0,0,0),
    ("Загородная усадьба",3,0,0,0))
define -9 extras25 = tuple(v[0] for v in nightlife25)+tuple(v[0] for v in rentals25[1:])
define -9 areas25 = tuple(range(12))+tuple(v[1] for v in rentals25[1:])
define -9 blurbs25 = tuple(v[7] for v in nightlife25)+("Тихая студия с окнами в парк.","Светлый лофт рядом с бульваром.","За панорамными окнами горят огни города.","За садами начинается сосновый лес.","Подъездная дорога выходит к воротам участка.")
default lease25 = 0
default extra_paid25 = 0
default premium25 = 0
default moved25 = 0
default ticket25 = 0
default visits25 = {}
default swipes25 = {}
default mutual25 = []
default chats25 = {}
default phone_note25 = ""

init python:
    def home25():
        return rentals25[lease25][0]

    def forecast25():
        return 3500+premium25+(7-(day-1)%7)*(rent26(lease25)-500)

    def settle25(nightly=None):
        global money,paid,extra_paid25,premium25,note
        premium25+=(rent26(lease25) if nightly is None else nightly)-500
        if (day-1)%7==0:
            bill=3500+premium25
            extra_paid25+=premium25
            premium25=0
            amount=min(funds26(),bill)
            debit26(amount)
            record26("Аренда · оплачено %d из %d ₽."%(amount,bill))
            paid+=amount
            note+=" Аренда · %d из %d ₽."%(amount,bill)

    def move_lock25(i):
        if home_reason39(i): return home_reason39(i)
        if i in tenants37: return "Сдано до "+u_date(tenants37[i]).strftime("%d.%m")
        if i==lease25: return "Здесь живу"
        if moved25==day: return "Завтра"
        if clock+60>=1440: return "Поздно"
        if open_date20(): return "Сначала заверши встречу"
        if not can_afford26(movefee26(i)): return "Мало денег"
        return ""

    def move25(i):
        global lease25,money,clock,moved25,place,tab,note,nearby24,water,fullness,homeroom
        was=lease25
        if i not in range(len(rentals25)) or move_lock25(i): return
        before=snap10()
        spend_any26(movefee26(i))
        clear_listing37(i)
        transfer35(was,i)
        lease25=i
        moved25=day
        clock+=60
        water=clamp(water-8)
        fullness=clamp(fullness-6)
        place=home25()
        room35()
        tab=0
        if i==0:
            homeroom="hall"
        nearby24=-1
        gl_tick("move25",60,before)
        if i==0:
            note="Мама открывает дверь. «Комната на месте». Аренды нет."
        else:
            note="Переехала · %s. Следующая аренда при этой ставке — %d ₽."%(place,forecast25())
            if was==0:
                note+=" Мама суёт контейнер с едой. «Звони. Комната тебя ждёт»."
        h_note=sync_housing_milestones28()
        if h_note: note+=" "+h_note
        journal18(note)

    def zone_places25(z):
        return zones24[z][3]+tuple(24+i for i,v in enumerate(areas25) if v==z)

    def venue25():
        idx=places.index(place)
        return nightlife25[idx-24] if 24<=idx<36 else None

    def open25(v):
        return v[2]*60<=clock and clock<v[3]*60 and clock+v[4]<=v[3]*60

    def guest25():
        v=venue25()
        if not v or v[1] not in ("bar","club","private") or clock<v[2]*60 or clock+20>=1440: return -1
        if v[1] in ("club","private") and visits25.get(place)!=day: return -1
        # A guest cannot be on shift at the same time.
        pool=[i for i in range(1,len(people11)) if not kin11(i) and people11[i][1]>=18 and people11[i][6]*60<=clock and i not in fights11 and i!=today11]
        return pool[(day+places.index(place))%len(pool)] if pool else -1

    def nearby25(i):
        global note
        old=rel11[i]
        if met11[i]:
            change11(i,1)
            update23(i,"chat")
            line="Успели поболтать после работы."
        else:
            met11[i]=True
            rel11[i]=20
            line="Обменялись контактами. "+people11[i][11]
        last11[i]=day
        visits25[("guest",place)]=day
        report11(i,"Знакомство в городе",line,old)
        log24(place+" · "+people11[i][0]+". "+line)

    def rows25():
        v=venue25()
        if not v: return [("sit","Передохнуть во дворе","30 мин · +10 сил","")]
        name,kind,start,end,minutes,cost,title,_=v
        reason="Открыто %02d–%02d"%(start,end) if not open25(v) else ""
        lock=reason or ("Мало денег" if not can_afford26(cost) else "")
        if kind=="private" and ticket25<day: lock="Нужно приглашение из клуба"
        if kind in ("club","private") and gl_last<10: lock="Нужно 10 сил"
        if kind=="hotel" and open_date20(): lock="Сначала заверши встречу"
        if visits25.get(name)==day: lock="Уже сегодня"
        key="shop25" if kind=="shop" else "stay25" if kind=="hotel" else "enjoy25"
        info=("До 08:00" if kind=="hotel" else "%d мин"%minutes)+" · %d ₽"%cost if cost else "Бельё и чулки"
        rows=[(key,title,info,lock)]
        if kind=="bar": rows.append(("wine25","Бокал вина","45 мин · 350 ₽",reason or habitlock12(1)))
        if kind=="dinner" and partner11>0:
            rows.append(("table25","Ужин вдвоём · "+people11[partner11][0],"1 ч · %d ₽"%(2*cost),reason or dateblock11(partner11) or ("Мало денег" if not can_afford26(2*cost) else "")))
        guest=guest25()
        if guest>0:
            rows.append(("guest25",("Поговорить" if met11[guest] else "Познакомиться")+" · "+people11[guest][0],"20 мин","Уже общались" if visits25.get(("guest",place))==day else ""))
        return rows

    def enjoy25():
        global money,gl_last,sweat,mood,strain,fullness,water,ticket25,note,party
        name,kind,start,end,minutes,cost,title,desc=venue25()
        spend_any26(cost)
        visits25[name]=day
        if kind in ("club","private"):
            gl_last-=10
            gl_gain("danc",70)
            mood=clamp(mood+14)
            party=day
            if kind=="club":
                ticket25=day+3
                note="После танцев получила приглашение на «Пирс» до дня %d включительно. Парк Горького, с 19:00."%ticket25
            else:
                ticket25=0
                circle11(3,4,3)
                note="Вечер на «Пирсе» · творчество +4, известность +3. Приглашение использовано."
        elif kind=="spa":
            sweat=0
            gl_last=min(stam_limit(),gl_last+35)
            strain=clamp(strain-18)
            note="После спа стало легче. До +35 сил, напряжение −18."
        elif kind=="bar":
            water=clamp(water+45)
            mood=clamp(mood+8)
            note="Посидела у стойки. Настроение +8, вода +45."
        else:
            fullness=clamp(fullness+80)
            mood=clamp(mood+15)
            note="Ужин в городе. Сытость +80, настроение +15."
        journal18(name+" · "+note)

    def special25(k):
        global mindpage,socialpage,money,fullness,note
        if not any(row[0]==k and not row[3] for row in rows25()): return
        if k=="wine25":
            prev=mindpage
            mindpage=1
            decide10("drink10")
            mindpage=prev
        elif k=="table25":
            socialpage=1
            socialact(partner11,"date")
            if today11==partner11 and open_date20():
                spend_any26(venue25()[5]*2)
                fullness=clamp(fullness+80)
                visits25[place]=day
                note="Ужин вдвоём. Встречу можно завершить в разделе «Психология → Близость»."
                journal18(place+" · "+note)

    def stock25():
        if not venue25() or venue25()[1]!="shop": return []
        premium=places.index(place)==34
        return [i for i,r in enumerate(raw15) if r[1] in (4,5,7) and r[4]>0 and (i>=154)==premium]

    def purchase25(j):
        global money,note
        if j not in stock25() or j in owned15 or item_lock15(j) or not open25(venue25()): return
        price=item_price15(j)
        if not can_afford26(price): return
        spend_any26(price)
        owned15.append(j)
        note="В гардеробе · %s. Потратила %d ₽."%(raw15[j][0],price)


    def candidates25():
        pool=[i for i in range(1,len(people11)) if not kin11(i) and people11[i][1]>=18 and i not in couples24 and i not in fights11 and i not in mutual25 and i!=partner11 and not wounds22.get(i,0)]
        pool.sort(key=lambda i:((i*13+day*7)%31,i))
        return pool

    def spark25(i):
        # Offline profiles have a stable response within the current day.
        return appearance()//5+int(look[6]==people11[i][10])*5+trust20.get(i,0)//10+((day*3+i*11)%16)>=15

    def local_profiles25():
        return [i for i in candidates25() if zone24(people11[i][3])==zone24(place) and people11[i][5]*60<=clock<people11[i][6]*60]

    def swipe25(i,like):
        global phone_note25,clock
        if i not in candidates25() or swipes25.get(i)==day or partner11>0 or open_date20() or clock+5>=1440: return
        clock+=5
        swipes25[i]=day
        gl_tick("swipe25",5)
        name=people11[i][0]
        if not like:
            phone_note25="Пропустила анкету до завтра."
        elif spark25(i):
            mutual25.append(i)
            met11[i]=True
            rel11[i]=max(30,rel11[i])
            last11[i]=day
            phone_note25=name+" · взаимно! Можно написать во вкладке «Совпадения»."
            journal18(phone_note25)
        else:
            phone_note25=name+" · пока нет ответа."

    def chatlock25(i):
        if i not in mutual25 or not met11[i]: return "Нет совпадения"
        if partner11 not in (-1,i) or i in couples24: return "В отношениях"
        if i in fights11: return "Сначала помириться"
        if chats25.get(i)==day: return "Уже писала"
        if clock+15>=1440: return "Поздно"
        return ""

    def message25(i):
        global clock,phone_note25
        if chatlock25(i): return
        clock+=15
        chats25[i]=last11[i]=day
        before=rel11[i]
        rel11[i]=clamp(before+(10 if before<50 else 2))
        update23(i,"reply23")
        gl_tick("talk",15)
        phone_note25=people11[i][0]+" · "+greetings23[i]
        report11(i,"Переписка",phone_note25,before)

screen housing25():
    style_prefix "edit"
    key "game_menu" action Return("back25")
    add Solid("#0d1722")
    frame:
        pos (40,30)
        xysize (1200,655)
        vbox:
            spacing 9
            hbox:
                spacing 45
                text "Жильё" size 30 bold True
                text ("%d ₽   ·   Долг %d ₽"%(money,due())) yalign 0.5 size 20 color "#efd2a8"
                textbutton "К игре" action Return("back25")
            text ("Следующее списание · день %d · %d ₽ при текущей ставке"%(day+7-(day-1)%7,forecast25())) size 20 color "#91e3cc"
            text "Каждая ночь считается по своему тарифу. Переезд занимает час, плата за переезд списывается сразу. Можно вернуться в Бирюлёво бесплатно." size 16 xmaximum 1050
            for n25,h25 in enumerate(rentals25):
                button:
                    xysize (1110,72)
                    padding (12,6)
                    action Confirm("Вернуться к родителям? Переезд бесплатный." if n25==0 else "Переехать? Плата за переезд %d ₽. Аренда %d ₽ за ночь."%(movefee26(n25),rent26(n25)),Return(n25))
                    sensitive (not move_lock25(n25))
                    hbox:
                        spacing 20
                        vbox:
                            xsize 345
                            text ("Дом родителей" if n25==0 else h25[0]) bold True size 21
                            text zones24[h25[1]][0] size 17 color "#bacdda"
                        vbox:
                            xsize 430
                            text ("Живу с родителями · без аренды" if n25==0 else "Только покупка" if n25>=4 and n25 not in deeds26 else "В собственности" if n25 in deeds26 else "%d ₽ за ночь · %d ₽ в неделю"%(rent26(n25),7*rent26(n25))) size 19
                            text ("Настроение после сна дома +%d"%h25[4]) size 16 color "#91e3cc"
                        text (move_lock25(n25) or "Переезд · %d ₽"%movefee26(n25)) size 18 color "#efd2a8" yalign 0.5

screen boutique25():
    style_prefix "edit"
    default part25=0
    key "game_menu" action Return("back25")
    add Solid("#0d1722")
    frame:
        pos (44,32)
        xysize (1192,656)
        vbox:
            spacing 13
            hbox:
                spacing 35
                text place size 27 bold True
                text ("Кошелёк + карта · %d ₽"%funds26()) size 20 yalign 0.5 color "#91e3cc"
                textbutton "К игре" action Return("back25")
            text (note if note.startswith("В гардеробе ·") else "Выбери вещь для покупки. Примерить её можно в разделе «Примерочная».") size 17
            hbox:
                spacing 15
                textbutton "Назад" action SetScreenVariable("part25",part25-1) sensitive part25>0
                textbutton "Далее" action SetScreenVariable("part25",part25+1) sensitive (part25+1)*7<len(stock25())
            for j25 in stock25()[part25*7:part25*7+7]:
                $ price25=item_price15(j25)
                $ lock25=item_lock15(j25)
                button:
                    xysize (1100,49)
                    sensitive (not lock25 and j25 not in owned15 and can_afford26(price25))
                    action Confirm("Купить «%s» за %d ₽?"%(raw15[j25][0],price25),Function(purchase25,j25))
                    fixed:
                        xysize (1040,28)
                        text (cats15[raw15[j25][1]]+"   ·   "+raw15[j25][0]) size 18
                        text ("В гардеробе" if j25 in owned15 else lock25 or ("%d ₽"%price25)) size 18 color "#efd2a8" xalign 1.0

screen dating25():
    style_prefix "edit"
    default mode25=0
    default page25=0
    key "game_menu" action Return("back25")
    add Solid("#0d1722")
    frame:
        pos (40,30)
        xysize (1200,655)
        vbox:
            spacing 13
            hbox:
                spacing 23
                text "Искра" size 29 bold True color "#91e3cc"
                text ("%02d:%02d"%(clock//60,clock%60)) size 19 yalign 0.5
                textbutton "Анкеты" action [SetScreenVariable("mode25",0),SetScreenVariable("page25",0)] selected (mode25==0)
                textbutton "Рядом" action [SetScreenVariable("mode25",2),SetScreenVariable("page25",0)] selected (mode25==2)
                textbutton "Совпадения" action [SetScreenVariable("mode25",1),SetScreenVariable("page25",0)] selected (mode25==1)
                textbutton "К игре" action Return("back25")
            $ ids25=mutual25 if mode25==1 else local_profiles25() if mode25==2 else candidates25()
            $ end25=max(0,(len(ids25)-1)//4)
            $ cursor25=min(page25,end25)
            hbox:
                spacing 14
                textbutton "Назад" action SetScreenVariable("page25",cursor25-1) sensitive cursor25>0 text_size 16
                text ("%d / %d"%(cursor25+1,end25+1)) size 16 yalign 0.5
                textbutton "Далее" action SetScreenVariable("page25",cursor25+1) sensitive cursor25<end25 text_size 16
                text ("В паре · новые знакомства на паузе" if partner11>0 else "Заверши свидание" if open_date20() else "На анкету 5 мин · переписка 15 мин") size 16 color "#efd2a8" yalign 0.5
            text (("Сейчас в районе · "+zones24[zone24(place)][0]) if mode25==2 and not phone_note25 else phone_note25 or "Взаимная симпатия открывает переписку. Для свидания нужна дружба от 50.") size 17 xmaximum 1060
            if not ids25:
                text ("Пока нет совпадений." if mode25==1 else "Рядом никого. Проверь анкеты в другой зоне или в другое время." if mode25==2 else "Свободных анкет пока нет.") size 19
            for i25 in ids25[cursor25*4:cursor25*4+4]:
                $ p25=people11[i25]
                hbox:
                    spacing 18
                    vbox:
                        xysize (605,94)
                        spacing 5
                        text ("%s, %d · %s"%(p25[0],p25[1],p25[2])) size 20 color colors11[p25[4]] bold True
                        text (p25[3]+" · "+tastes21[i25][3]) size 16 xmaximum 595
                    if mode25==1:
                        textbutton (chatlock25(i25) or "Написать") action Function(message25,i25) sensitive (not chatlock25(i25)) text_size 17
                        textbutton ("Контакт · %d"%rel11[i25]) action Return(i25) text_size 17
                    elif swipes25.get(i25)==day:
                        text "Анкета просмотрена" size 17 color "#bacdda"
                    else:
                        textbutton "Нравится" action Function(swipe25,i25,True) sensitive (partner11<0 and not open_date20() and clock+5<1440) text_size 17
                        textbutton "Пропустить" action Function(swipe25,i25,False) sensitive (partner11<0 and not open_date20() and clock+5<1440) text_size 17
