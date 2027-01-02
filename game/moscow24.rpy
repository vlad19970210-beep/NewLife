# name, map coordinates, venue IDs and approximate city coordinates (km from centre).
define -10 zones24 = (
    ("Бирюлёво Восточное",402,528,(0,2),1,19),
    ("Царицыно",508,449,(1,3),3,15),
    ("Арбат",249,233,(4,7),-2,0),
    ("ВДНХ",433,44,(5,8),1,-8),
    ("Чистые пруды",489,152,(6,9),2,-2),
    ("Москва-Сити",103,155,(10,11),-5,0),
    ("Сокольники",679,82,(12,13),5,-5),
    ("Зарядье",465,243,(14,15),1,0),
    ("Парк Горького",362,334,(16,17),-1,3),
    ("Лужники",164,351,(18,19),-5,5),
    ("Университет",128,466,(20,21),-7,7),
    ("Таганка",660,312,(22,23),4,2))
# Venue, description, activity, skill, price, opening hour, closing hour.
define -10 venues24 = (
    ("Арт-мастерская","На подоконнике сохнут акварели старых дворов.","Написать этюд","artskls",80,10,21),
    ("Павильон звука","Из соседней кабины доносится бас.","Свести пробную дорожку","musicprod",100,11,22),
    ("Книжный клуб","За длинным столом спорят о финале романа.","Обсудить книгу","persuas",0,10,22),
    ("Смотровая","По стеклу ползут отражения облаков.","Снять панораму","photoskl",120,10,22),
    ("Бизнес-центр","Между башнями тянется стеклянная галерея.","Провести презентацию","persuas",0,9,20),
    ("Роллердром","После дождя здесь пахнет хвоей.","Пройти трассу","agil",100,9,21),
    ("Клуб шахмат","В тени деревьев щёлкают часы.","Сыграть партию","chess",0,9,20),
    ("Парящий мост","Внизу разворачивается прогулочный теплоход.","Снять реку","photoskl",0,8,22),
    ("Концертный зал","За закрытыми дверями настраивают инструменты.","Разобрать аранжировку","musicprod",150,12,22),
    ("Танцплощадка","Над деревянным настилом загорелись гирлянды.","Выучить связку","danc",0,10,22),
    ("Набережная","Ветер с реки уносит голоса бегунов.","Пробежать вдоль реки","run",0,8,22),
    ("Стадион","За поворотом дорожки видны трибуны.","Отработать старт","run",60,8,21),
    ("Спортзал","Слышен мерный стук гантелей.","Провести силовую тренировку","stren",120,8,22),
    ("Кампус","На ступенях обсуждают будущий фестиваль.","Выступить на семинаре","persuas",0,9,20),
    ("Библиотека","Сквозь высокие окна падает тёплый свет.","Поработать с архивом","intel",0,9,21),
    ("Театральная студия","На пустой сцене оставили два стула.","Прочитать монолог","persuas",80,11,22),
    ("Джаз-клуб","У стойки музыканты выбирают следующую тему.","Записать импровизацию","musicprod",150,17,23))
# name, age, role, place index, social circle, start, end, skill, errand, opening.
define -10 locals24 = (
    ("Ася",24,"акварелистка",7,3,10,17,"artskls","Закрепить холсты","Как тебе этот цвет для крыши?"),
    ("Марк",29,"художник",7,3,14,21,"artskls","Развесить серию работ","В этом переулке я вырос."),
    ("Денис",26,"саунд-дизайнер",8,3,11,20,"musicprod","Найти шум дождя","Ты слышишь здесь второй голос?"),
    ("Соня",23,"ведущая подкаста",8,3,15,22,"musicprod","Проверить микрофоны","Давай запишем, как звучит город."),
    ("Лев",28,"переводчик",9,3,11,19,"persuas","Сверить перевод","В оригинале у книги другое название."),
    ("Вера",25,"редактор",9,1,16,22,"persuas","Выбрать обложку","Посоветуй что-нибудь на выходные."),
    ("Арина",27,"экскурсовод",10,1,10,18,"photoskl","Найти ракурс","Сверху хорошо видно, как петляет река."),
    ("Глеб",31,"аналитик",11,1,9,18,"persuas","Проверить доклад","Я сбился на третьем слайде. Послушаешь?"),
    ("Яна",25,"организатор встреч",11,1,12,20,"servng","Встретить гостей","Вечером здесь собирают команду."),
    ("Руслан",24,"инструктор",12,2,9,17,"agil","Расставить конусы","Начинаем с широкого поворота."),
    ("Лиза",22,"спортсменка",12,2,14,21,"agil","Засечь время","Как насчёт одного круга наперегонки?"),
    ("Антон",30,"шахматист",13,2,10,19,"chess","Проверить часы","Оставил тебе белые фигуры."),
    ("Даша",26,"фотокорреспондент",14,3,9,17,"photoskl","Выбрать кадр","Подожди, сейчас из-за тучи выйдет солнце."),
    ("Роман",28,"виолончелист",15,3,12,21,"musicprod","Подготовить пюпитры","У меня остался билет на репетицию."),
    ("Майя",24,"танцовщица",16,3,13,22,"danc","Повторить связку","Попробуем с припева?"),
    ("Егор",25,"хореограф",16,3,10,18,"danc","Разобрать шаги","У тебя хорошее чувство ритма."),
    ("Алина",23,"марафонка",17,2,8,16,"run","Проверить маршрут","До моста и обратно — мой любимый маршрут."),
    ("Павел",29,"судья",18,2,10,19,"run","Раздать номера","Слышишь, как трибуны отвечают эхом?"),
    ("Оксана",28,"тренер",19,2,12,21,"stren","Разложить инвентарь","Зал свободен до следующей группы."),
    ("Вадим",22,"студент архитектуры",20,1,9,17,"artskls","Собрать макет","Я пытаюсь нарисовать этот фасад."),
    ("Полина",25,"аспирантка",21,1,10,20,"intel","Найти старое издание","Ты тоже за последним экземпляром?"),
    ("Вика",24,"актриса",22,3,11,19,"persuas","Прочитать роль","Нужен кто-то на роль незнакомки."),
    ("Миша",27,"режиссёр",22,3,15,22,"persuas","Разобрать сцену","В финале хочется оставить тишину."),
    ("Алекс",30,"саксофонист",23,3,17,23,"musicprod","Настроить аппаратуру","Выбирай, с какой мелодии начать."))
define -9 extra24 = tuple((n,a,r,venues24[v-7][0],c,h,e,venues24[v-7][2].lower(),job,skill,c%5,line) for n,a,r,v,c,h,e,skill,job,line in locals24)
define -9 districts24 = tuple(next(z[0] for z in zones24 if j in z[3]) for j in range(7,24))
define -9 morelinks24 = tuple((a,b,"на встрече в городе") for a,b in ((1,10),(5,8),(2,9),(3,16),(4,24),(6,19),(7,13),(10,11),(8,9),(12,13),(14,15),(15,16),(17,18),(19,17),(20,21),(22,23),(24,25),(25,26),(27,28),(29,30),(30,31),(6,27),(5,20),(1,31),(4,17),(2,22),(3,14),(7,12),(2,29)))

default outings24 = {}
default events24 = []
default couples24 = {}
default former24 = {}
default rival24 = {}
default day24 = 0
default metday24 = 0
default nearby24 = -1

init python:
    def extend24():
        for arr,fill in ((rel11,0),(met11,False),(helped11,0),(dates11,0),(last11,0)):
            arr.extend([fill]*max(0,len(people11)-len(arr)))
    config.after_load_callbacks.append(extend24)

    def zone24(p):
        ix=places.index(p)
        if ix>=24: return areas25[ix-24]
        return next(n for n,z in enumerate(zones24) if ix in z[3])

    def trip24(dest):
        if dest==place: return 0
        a,b=zones24[zone24(place)],zones24[zone24(dest)]
        if a==b: return 10
        km=((a[4]-b[4])**2+(a[5]-b[5])**2)**0.5
        return min(70,15+5*int(km/2))

    def local24():
        row=venues24[places.index(place)-7]
        p,desc,title,skill,cost,start,end=row
        reason="Уже сегодня" if outings24.get(place)==day else "Открыто %02d–%02d"%(start,end) if clock<60*start or clock+60>end*60 else "Мало денег" if not can_afford26(cost) else "Нужно 10 сил" if gl_last<10 else ""
        rows=[("visit24",title,"1 ч · "+(str(cost)+" ₽" if cost else "бесплатно"),reason),("sit","Передохнуть рядом","30 мин · +10 сил","")]
        if p=="Кампус":
            rows.insert(0,("university27","Университет","Пары, библиотека и экзамены",""))
        return rows

    def visit24():
        global money,gl_last,note,mood
        p,desc,title,skill,cost,start,end=venues24[places.index(place)-7]
        outings24[p]=day
        spend_any26(cost)
        gl_last-=10
        gl_gain(skill,60)
        mood=clamp(mood+6)
        note=title+" · практика — "+gl_names[skill]+". Настроение +6."

    def log24(msg):
        events24.insert(0,(day,msg))
        del events24[36:]

    def arrival24():
        global nearby24,metday24,note
        nearby24=-1
        if metday24==day or place=="Квартира" or clock>=1440: return
        pool=[i for i in range(1,len(people11)) if not kin11(i) and people11[i][1]>=18 and together11(i) and clock+15<=people11[i][6]*60]
        if not pool or renpy.random.randint(1,100)>45: return
        i=renpy.random.choice(pool)
        nearby24=i
        metday24=day
        note="Неожиданная встреча · "+people11[i][0]+". "+people11[i][11]
        log24(place+" · случайная встреча — "+people11[i][0]+".")

    def rumour24():
        c=crowd21()
        if c<0 or outings24.get("rumour")==day: return
        witnesses=[i for i in range(1,len(people11)) if not kin11(i) and people11[i][1]>=18 and met11[i] and together11(i)]
        for i in witnesses:
            for a,b in connections23:
                if i not in (a,b): continue
                j=a+b-i
                if not met11[j] or j==partner11 or j==0: continue
                outings24["rumour"]=day
                d=tastes21[j][2]*2
                affection23[j]=clamp(npcfeel23(j)+d)
                log24("Слух о флирте · "+people11[i][0]+" → "+people11[j][0]+". Симпатия %+d."%d)
                return

    def cityday24():
        global day24,nearby24
        if day24>=day: return
        day24=day
        nearby24=-1
        # A second social link per day supplements the original three-day cycle.
        a,b,where=morelinks24[(day-2)%len(morelinks24)]
        connections23[a,b]=min(100,connections23.get((a,b),0)+25)
        parted=set()
        for i in list(couples24):
            if i not in couples24: continue
            j=couples24[i]
            if day-outings24.get(("pair",min(i,j)),day)>=14 and renpy.random.randint(1,100)<=9:
                parted.update((i,j))
                former24[i]=j
                former24[j]=i
                del couples24[i],couples24[j]
                if met11[i] or met11[j]: log24(people11[i][0]+" и "+people11[j][0]+" расстались.")
        rival24.clear()
        for a,b in connections23:
            if a in parted or b in parted or a in couples24 or b in couples24 or a==partner11 or b==partner11: continue
            if met11[a] and dates11[a] and npcfeel23(a)>=30:
                rival24[a]=b
            if met11[b] and dates11[b] and npcfeel23(b)>=30:
                rival24[b]=a
            if connections23[a,b]<20: continue
            # Repeated dates with the heroine reduce the chance of a competing match.
            chance=3 if max(last11[a],last11[b])>=day-3 and (a in rival24 or b in rival24) else 9
            if renpy.random.randint(1,100)>chance: continue
            couples24[a],couples24[b]=b,a
            outings24["pair",min(a,b)]=day
            if met11[a] or met11[b]: log24(people11[a][0]+" и "+people11[b][0]+" теперь встречаются.")
            rival24.pop(a,None)
            rival24.pop(b,None)
            break

    def relation24(i):
        if i in couples24: return "В паре · "+people11[couples24[i]][0]
        if i in rival24 and i!=partner11: return "Тоже проявляет интерес · "+people11[rival24[i]][0]
        if i in former24: return "Раньше встречались · "+people11[former24[i]][0]
        if past_dates22.get(i) and partner11!=i: return "Мы раньше были парой"
        return ""

screen map24():
    style_prefix "edit"
    default zone = zone24(place)
    default dest = places.index(place)
    key "game_menu" action Return(None)
    add Solid("#0d1722")
    text "Москва" pos (38,24) size 35 bold True
    text ("День %d   ·   %02d:%02d   ·   %s"%(day,clock//60,clock%60,place)) pos (247,36) size 20 color "#adc6d0"
    textbutton "Санкт-Петербург" pos (675,23) action Return("qsp41") text_size 17
    textbutton "Автомобили" pos (900,23) action Return("garage40") text_size 17
    textbutton "К игре" pos (1110,23) action Return(None)
    if car40:
        $ why40=drive_block40(places[dest])
        textbutton (why40 or ("За рулём · %d мин · 1 л"%drive_time40(places[dest])+(" · риск" if alcohol10>0 else ""))) pos (847,680) xsize 389 action Return(("drive40",places[dest])) sensitive (not why40) text_size 16 padding (9,5)
    fixed:
        pos (34,89)
        xysize (780,586)
        add "map24.svg"
        for k24,z24 in enumerate(zones24):
            $ here24=zone24(place)==k24
            textbutton (("●  " if here24 else "")+z24[0]):
                pos (z24[1],z24[2])
                anchor (0.5,0.5)
                background ("#91e3cc" if zone==k24 else "#265952" if here24 else "#253d50")
                hover_background ("#abeedd" if zone==k24 else "#41736f")
                text_color ("#102731" if zone==k24 else "#fafafa")
                text_size 17
                padding (12,9)
                action [SetScreenVariable("zone",k24),SetScreenVariable("dest",z24[3][0])]
        text "●  Вы здесь     /     Игровая схема" pos (20,550) size 15 color "#a5c5ce"
    frame:
        pos (832,89)
        xysize (415,586)
        vbox:
            spacing 8
            text zones24[zone][0] size 24 bold True color "#91e3cc"
            for id24 in zone_places25(zone):
                textbutton ( ("Дом родителей" if id24==0 else places[id24]) +(" · дом" if places[id24]==home25() else "")) action SetScreenVariable("dest",id24) selected (dest==id24) xsize 367 text_size 17 padding (10,6)
            $ travel24=trip24(places[dest])
            $ arrival_time24=clock+travel24
            text ("В пути %d мин   ·   %02d:%02d"%(travel24,(arrival_time24//60)%24,arrival_time24%60)) size 19 color "#efd2a8"
            text descriptions[dest] size 16 xmaximum 365
            if dest>=36 or dest==0:
                $ house25=0 if dest==0 else dest-35
                text map_house_line(house25) size 16 color "#91e3cc"
            if 0<dest<7:
                text ("Отдых · еда · душ · сон","Смена · обед","Купить продукты","Прогулка · отдых · фото","Прогулка · фото","Прогулка · фото","Выполнить заказы")[dest] size 16 color "#91e3cc"
            if dest>=24 and dest<36:
                $ spot25=nightlife25[dest-24]
                text ("%02d–%02d ч · %s · %s"%(spot25[2],spot25[3],str(spot25[5])+" ₽" if spot25[5] else "каталог","успеваю" if spot25[2]*60<=arrival_time24<spot25[3]*60 and arrival_time24+spot25[4]<=spot25[3]*60 else "вне расписания")) size 16 color "#91e3cc" xmaximum 365
                if spot25[1]=="private":
                    text ("Приглашение до дня %d"%ticket25 if ticket25>=day else "Сначала сходи в «Ритм» или «Орбиту»") size 16 color "#efd2a8"
            if 7<=dest<24:
                $ v24=venues24[dest-7]
                text ("%s · %02d–%02d ч · %s"%(v24[2],v24[5],v24[6],str(v24[4])+" ₽" if v24[4] else "бесплатно")) size 16 color "#91e3cc" xmaximum 365
            if dest<24:
                text "Кого можно встретить" size 18 bold True
            for j24,p24 in enumerate(people11):
                if p24[3]==places[dest]:
                    $ available24=p24[5]*60<=arrival_time24 and arrival_time24+15<=p24[6]*60
                    if not travel24 and available24:
                        textbutton (p24[0]+"  ·  %02d–%02d  ·  Открыть контакт"%(p24[5],p24[6])) text_size 16 padding (8,4) action Return(("profile24",j24))
                    else:
                        text ("%s  ·  %02d–%02d  ·  %s"%(p24[0],p24[5],p24[6],"на месте" if available24 else "не застать")) size 16 color ("#91e3cc" if available24 else "#adc6d0")
            textbutton ("Вы здесь" if not travel24 else "Поздно для поездки" if arrival_time24>=1440 else "Отправиться"):
                action Return(places[dest])
                sensitive (travel24>0 and arrival_time24<1440)
                text_size 20
                xsize 365

init python:
    def group24(i):
        return [j for j in range(1,len(people11)) if j!=i and met11[j] and j not in fights11 and ((i,j) in connections23 or (j,i) in connections23)][:3]

screen selector24():
    $ ids24=[q for q in range(1,len(people11)) if met11[q]]
    default group_page24 = ids24.index(selected11)//7 if selected11 in ids24 else 0
    hbox:
        spacing 8
        if len(ids24)>7:
            textbutton "←" action SetLocalVariable("group_page24",group_page24-1) sensitive group_page24>0 text_size 16
        for pick24 in ids24[group_page24*7:group_page24*7+7]:
            textbutton people11[pick24][0] action [SetVariable("selected11",pick24),SetScreenVariable("sheet",0)] selected (selected11==pick24) text_size 16 padding (9,7)
        if len(ids24)>7:
            textbutton "→" action SetLocalVariable("group_page24",group_page24+1) sensitive (group_page24+1)*7<len(ids24) text_size 16

screen news24():
    style_prefix "edit"
    default part24=0
    default mode24=0
    key "game_menu" action Return()
    add Solid("#0d1722")
    $ records24=[("День %d   ·   %s"%(d,l)) for d,l in events24] if mode24==0 else [people11[i][0]+"   ·   "+relation24(i) for i in range(1,len(people11)) if met11[i] and relation24(i)] if mode24==1 else [people11[i][0]+"   ·   "+", ".join(people11[j][0] for j in group24(i)) for i in range(1,len(people11)) if met11[i] and group24(i)]
    frame:
        pos (38,30)
        xysize (1204,660)
        vbox:
            spacing 18
            hbox:
                spacing 45
                text "Городские новости" size 30 bold True
                textbutton "К игре" action Return()
            hbox:
                spacing 14
                for n24,caption24 in enumerate(("События","Личная жизнь","Компании друзей")):
                    textbutton caption24 action [SetScreenVariable("mode24",n24),SetScreenVariable("part24",0)] selected (mode24==n24) text_size 18
            hbox:
                spacing 16
                textbutton "Назад" action SetScreenVariable("part24",part24-1) sensitive part24>0 text_size 16
                text ("%d / %d"%(part24+1,max(1,(len(records24)+7)//8))) size 18 yalign 0.5
                textbutton "Далее" action SetScreenVariable("part24",part24+1) sensitive (part24+1)*8<len(records24) text_size 16
            if not records24:
                text "Здесь появятся новости о людях, с которыми ты знакома." size 18
            for record24 in records24[part24*8:part24*8+8]:
                text record24 size 18 xmaximum 1080 color "#c5e1e6"
