# Zone keys are stable indices in zones24. Only actual game actions produce records.
default local28 = {}
default marks28 = {}
# Old districts stored unsigned boldness, contributing half its value.
default signed28 = {}
default looks282 = {}
default talk282 = []
default routes282 = {}
default feed28 = {}
default recent28 = {}
default pending28 = []
default respect28 = {}
default temper28 = {}
default memories28 = {}
default budget28 = {}
default past28 = 0
default event28 = None
default pulse28 = {}
default weeks28 = []
default news28 = ""
define labels28 = ("Известность","Надёжность","Мнение об одежде","Слухи о личной жизни")
define image28 = ("Без ярлыка","На виду","Любит флирт","Скандальная слава","«Шлюха»")
define manners28 = ("Тактичность","Общительность","Импульсивность")
define fears28 = ("Огласка","Одиночество","Обман")
define wishes28 = ("Доверие","Новые знакомства","Искренность")
define events28 = ("День рождения","Вечеринка друзей","Встреча после работы","Прогулка с бывшими","Общий пикник")
init python:
    def district28(i):
        return zone24(people11[i][3])

    def habits28(i):
        return {"secret20":0,"spark20":1,"limits20":2}[tastes21[i][0]]

    def off28(i,d):
        return i>0 and (d-1-i)%7 in (4,5)

    def hours28(i,d=None):
        d=day if d is None else d
        a,b=people11[i][5:7]
        # Days off retain a brief social window in the same neighbourhood.
        if off28(i,d) and b-a>=4:
            mid=(a+b)//2
            return mid-1,mid+1
        return a,b

    def reputation28(z):
        a,b,c,d=local28.get(z,(0,50,0,0))
        return a,b,c if signed28.get(z) else -(c//2),d

    def standing28(z):
        a,b,c,d=reputation28(z)
        return max(-100,min(100,c-d))

    def heat28(z):
        return max(0,-standing28(z))

    def title28(z):
        score=standing28(z)
        if score>=80: return "Скромница"
        if score>=50: return "Сдержанная"
        if score>=25: return "Сдержанный стиль"
        if score>=10: return "Одевается неброско"
        return image28[sum(-score>=n for n in (10,25,50,80))]

    def log28(z,msg):
        feed28[z]=[(day,msg)]+feed28.get(z,[])[:29]

    def add28(z,why,fame=0,reliable=0,style=0,rumour=0):
        before=reputation28(z)
        old=standing28(z)
        label=title28(z)
        a,b,c,d=before
        after=(clamp(a+fame),clamp(b+reliable),max(-100,min(100,c+style)),clamp(d+rumour))
        if before==after: return
        local28[z]=after
        signed28[z]=True
        diff=" · ".join("%s %+d"%(n,b-a) for n,a,b in zip(("изв.","над.","образ","слухи"),before,after) if a!=b)
        now=standing28(z)
        if old!=now: diff+=" · 18+ %+d → %+d"%(old,now)
        log28(z,why+" · "+diff)
        if rumour or style: log24(zones24[z][0]+" · "+why+" · 18+ %+d"%now)
        if label!=title28(z):
            log28(z,"Теперь в районе говорят обо мне — "+title28(z))

    def first28(z,k):
        if marks28.get((z,k))==day: return False
        marks28[z,k]=day
        return True

    def public28():
        return 0<places.index(place)<36 and not (venue25() and venue25()[1] in ("hotel","spa"))

    def outfit28():
        # Only visible garments. Never use preview15, underwear, cosmetic toggles or the archetype.
        if years<18: return 0
        coat,top,bot,dress=wear13[:4]
        jacket=V18_ITEMS.get(coat,{}).get("code")
        upper=V18_ITEMS.get(top,{}).get("code")
        lower=V18_ITEMS.get(bot,{}).get("code")
        gown=V18_ITEMS.get(dress,{}).get("code")
        if dress>=0:
            level={"j146":-10,"j149":-6}.get(gown,4 if dress==50 else 0)
        else:
            level=(-5 if upper=="j147" else 0) + (-5 if lower=="j148" else 0)
            if upper in ("j011","j030","tpl_turtleneck") and lower in ("j008","j009","j077","tpl_culottes","j151","tpl_maxi"):
                level=6
        if level<0:
            if coat>=0: level=-max(1,abs(level)//2)
            if wear13[6]==164 and (gown in ("j146","j149") or lower=="j148"): level-=1
        elif level>0 and jacket in ("j001","j003"): level+=2
        return level

    def clothing28():
        level=outfit28()
        if level and venue25() and venue25()[1] in ("club","private"):
            level=(1 if level>0 else -1)*max(1,abs(level)//2)
        return level

    def trend282(z,amount):
        # Consecutive significant outings of the same kind inside a rolling week.
        sign=1 if amount>0 else -1
        visits=[d for d,k in looks282.get(z,[]) if k==sign and 0<day-d<7]
        return visits+[day],amount+sign*min(2,len(visits))

    def gossip282(z,amount):
        for w in range(1,len(people11)):
            if not eligible25(w): continue
            if not met11[w] or not together11(w) or habits28(w)==0 or w in fights11: continue
            if trust20.get(w,0)>=45: continue
            for j in group24(w):
                target=district28(j)
                if z==target or day-routes282.get((z,target),-7)<7: continue
                if max(connections23.get((w,j),0),connections23.get((j,w),0))<=0: continue
                if any(q[2]==target for q in talk282): continue
                routes282[z,target]=day
                points=(1 if amount>0 else -1)*max(1,abs(amount)//3)
                talk282.append((day+1,z,target,w,j,points))
                remember28(w,"Снова замечаю "+("закрытый" if amount>0 else "вызывающий")+" наряд",7)
                return

    def deliver282():
        for packet in list(talk282):
            due,z,target,w,j,points=packet
            if day<due: continue
            talk282.remove(packet)
            line="В последнее время она выбирает "+("закрытые наряды" if points>0 else "вызывающие наряды")
            route=people11[w][0]+" → "+people11[j][0]
            remember28(j,people11[w][0]+" о стиле · "+line,7)
            log28(z,route+" · слух об одежде дошёл до района "+zones24[target][0])
            why=route+(" · закрытый стиль" if points>0 else " · вызывающий стиль")
            if reputation28(target)[2]==(100 if points>0 else -100):
                log28(target,why+" · мнение уже на пределе")
            else:
                add28(target,why,style=points)

    def street28():
        if not public28(): return
        z=zone24(place)
        amount=clothing28()
        if not amount or not first28(z,"wear"): return
        visits,impact=trend282(z,amount)
        looks282[z]=[(d,1 if amount>0 else -1) for d in visits]
        why="Вызывающий наряд" if amount<0 else "Закрытый наряд"
        if len(visits)>1:
            why+=" · %d-й выход"%len(visits)
            gossip282(z,impact)
        add28(z,why+" · "+place,2 if amount<0 else 0,0,impact)

    def clothes_hint28(z):
        if marks28.get((z,"wear"))==day:
            return "Сегодня наряд здесь уже учли. Следующая оценка завтра."
        amount=clothing28() if zone24(place)==z and public28() else outfit28()
        if not amount: return "Нейтральный наряд. На репутацию не влияет."
        visits,points=trend282(z,amount)
        return ("Здесь" if zone24(place)==z and public28() else "На улице")+" · %d-й выход за неделю · к мнению об одежде %+d"%(len(visits),points)

    def remember28(i,text,days=14):
        memories28[i]=[(day,day+days,text)]+memories28.get(i,[])[:19]

    def attitude28(i):
        z=district28(i)
        local=reputation28(z)
        return min(3,local[0]//25) + (local[1]-50)//10 - tastes21[i][2]*int(standing28(z)/10) + (respect28.get(i,50)-50)//8 - temper28.get(i,0)//10

    def memory28(i,k):
        if i<=0: return
        info={"help":("Помогла, как обещала",6,-6,60),"miss":("Не пришла на встречу",-7,12,60),
            "sorry":("Извинилась",2,-8,14),"tell22":("Призналась в измене",-10,15,90),
            "mend22":("Обсудили доверие",3,-6,30),"end":("Расставание",0,0,90),
            "date":("Свидание",1,-2,30),"pair":("Начали встречаться",4,-4,90),
            "chat":("Разговор о любимом занятии",1,-2,7),"kiss22":("Поцелуй",0,0,30),
            "pledge":("Пообещала помочь",0,0,7),"cancel":("Заранее отменила встречу",0,0,7),
            "support":("Поговорили по душам",2,-3,14),"pass23":("Отложила ответ",0,0,7)}
        if k not in info: return
        line,r,t,n=info[k]
        remember28(i,line,n)
        respect28[i]=clamp(respect28.get(i,50)+r)
        temper28[i]=clamp(temper28.get(i,0)+t)
        if k in ("help","miss"):
            add28(district28(i),people11[i][0]+" · "+line,1,6 if k=="help" else -7)
        if k=="kiss22": scene28("kiss",i)
        if k=="date" and look[6]==people11[i][10]:
            remember28(i,"На свидании мне понравился её стиль",21)

    def scene28(kind,i=-1):
        if years<18 or not public28(): return
        z=zone24(place)
        if not first28(z,kind): return
        cause={"flirt":"Публичный флирт","kiss":"Поцелуй на людях","date":"Видели на свидании"}[kind]
        points={"flirt":4,"kiss":10,"date":0}[kind]
        add28(z,cause,2,0,0,points)
        if not points: return
        forwarded=False
        for w in range(1,len(people11)):
            if not eligible25(w): continue
            if w==i or not met11[w] or not together11(w): continue
            remember28(w,cause,21)
            if w==partner11 and kind=="kiss":
                jealousy21[w]=clamp(jealousy21.get(w,0)+20)
                log28(z,people11[w][0]+" видит поцелуй · ревность +20")
            if forwarded or habits28(w)==0 or trust20.get(w,0)>=45: continue
            for j in group24(w):
                if j==i or district28(j)==z or max(connections23.get((w,j),0),connections23.get((j,w),0))<=0: continue
                pending28.append((day+1,z,w,j,cause,points//2))
                forwarded=True
                break

    def personal28(i):
        if years<18 or i<=0 or people11[i][1]<18: return
        previous=recent28.get(i,-60)
        recent28[i]=day
        remember28(i,"Близость по взаимному желанию",60)
        if previous>day-30: return
        # A partner can discuss only their own relationship with a mutual acquaintance.
        shared=[]
        for j in range(1,len(people11)):
            if not eligible25(j): continue
            if i==j or max(connections23.get((i,j),0),connections23.get((j,i),0))<=0: continue
            if recent28.get(j,-60)>day-30 and habits28(i)!=0 and habits28(j)!=0 and max(trust20.get(i,0),trust20.get(j,0))<45:
                shared.append(j)
        if not shared: return
        j=shared[0]
        z=district28(i)
        pending28.append((day+1,z,i,j,"Разговор о разных партнёрах за 30 дней",min(24,12+4*(len(shared)-1))))

    def daily28():
        global past28,event28,note,news28
        if past28>=day: return
        past28=day
        news28=''
        for i in list(recent28):
            if recent28[i]<=day-30: del recent28[i]
        for z in range(len(zones24)):
            if z in local28 and (day-1)%7==0:
                impression=reputation28(z)[2]
                add28(z,"Неделя прошла",-1,0,max(-5,min(5,-impression)),-4)
        deliver282()
        for packet in list(pending28):
            due,z,w,j,line,n=packet
            if due>day: continue
            pending28.remove(packet)
            target=z if line.startswith("Разговор") else district28(j)
            if not first28(target,"heard_private" if line.startswith("Разговор") else "heard"): continue
            add28(target,"%s → %s · %s"%(people11[w][0],people11[j][0],line),1,0,0,n)
            remember28(j,"Разговор с "+people11[w][0]+" · "+line,21)
            if j==partner11 and not line.startswith("Разговор"):
                jealousy21[j]=clamp(jealousy21.get(j,0)+n)
            if target!=z: log28(z,"Слух дошёл до района "+zones24[target][0])
        for i in range(1,len(people11)):
            if not eligible25(i): continue
            memories28[i]=[x for x in memories28.get(i,[]) if x[1]>day]
            temper28[i]=max(0,temper28.get(i,0)-1)
            income=0 if off28(i,day-1) else 900+150*(i%6)
            budget28[i]=max(0,min(40000,budget28.get(i,2000+300*i)+income-800))
        for a,b in list(connections23):
            if (day+3*a+5*b)%17==0 and connections23[a,b]>=20:
                connections23[a,b]=max(0,connections23[a,b]-15)
                if met11[a] and met11[b]: log24("%s и %s поссорились. Связь −15."%(people11[a][0],people11[b][0]))
        event28=None
        choices=[]
        for i in range(1,len(people11)):
            if not eligible25(i): continue
            if not met11[i] or i in fights11 or temper28.get(i,0)>=40 or rel11[i]<30 or pause23.get(i,0)>day: continue
            kind=0 if (day+i*11)%365==0 else 3 if wounds22.get(i,0) and day%5==0 else 2 if employer26>=0 and i in jobs26[employer26][3:5] and day%4==0 else 1 if day%3==0 and budget28[i]>=700 else 4 if off28(i,day) and day%2==0 else -1
            if kind>=0: choices.append((kind,i))
        if choices:
            kind,i=min(choices,key=lambda p:((0,4,2,1,3)[p[0]],(p[1]-day)%len(people11)))
            event28=(day,i,kind,district28(i))
            note+=" Приглашение · Карта Москвы → Репутация."
            log24(people11[i][0]+" · "+events28[kind]+" · "+zones24[event28[3]][0])
        weeks28.insert(0,(day-1,dict(pulse28),water,fullness,strain))
        del weeks28[7:]
        pulse28.clear()

    def eventlock28():
        if not event28 or event28[0]!=day: return "Событие закончилось"
        if event28[1] in fights11: return "Сначала помиритесь"
        if open_date20(): return "Сначала заверши свидание"
        if zone24(place)!=event28[3] or not public28(): return "Выйди в людное место нужного района"
        if clock+60>=1440: return "Уже поздно"
        return ""

    def attend28(accept):
        global event28,news28
        if not event28 or (accept and eventlock28()): return
        _,i,k,z=event28
        event28=None
        if not accept:
            remember28(i,"Отказалась от приглашения",7)
            news28="Отказалась без последствий."
            return
        street28()
        effort26(60,"talk")
        change11(i,2)
        last11[i]=day
        if k==1: budget28[i]=max(0,budget28[i]-700)
        if k==3:
            wounds22[i]=max(0,wounds22.get(i,0)-2)
        if k==2: respect28[i]=clamp(respect28.get(i,50)+3)
        if k==0: trust20[i]=clamp(trust20.get(i,0)+3)
        introduced=""
        if k in (1,4):
            guests=[j for j in range(1,len(people11)) if not met11[j] and j!=i and ((i,j) in connections23 or (j,i) in connections23)]
            if guests:
                guest=guests[0]
                met11[guest]=True
                rel11[guest]=max(20,rel11[guest])
                last11[guest]=day
                remember28(guest,"Познакомились через "+people11[i][0])
                introduced=" Новое знакомство · "+people11[guest][0]
                log28(z,introduced)
        remember28(i,events28[k],30)
        warm22(i,2)
        add28(z,events28[k],4,1)
        news28="Провели час вместе · "+people11[i][0]+". Отношения стали теплее."+introduced

    def clarify28(z):
        global news28
        if zone24(place)!=z or not public28() or open_date20() or clock+30>=1440 or reputation28(z)[3]<=0 or day-marks28.get((z,"clarify"),-10)<7: return
        marks28[z,"clarify"]=day
        effort26(30,"talk")
        add28(z,"Объяснила свою позицию",0,0,0,-10)
        log28(z,"Следующий разговор доступен в день %d."%(day+7))

screen districts28(start28):
    modal True
    zorder 170
    style_prefix "edit"
    default area28=start28
    default page28=0
    default offset28=0
    key "game_menu" action Hide("districts28")
    add Solid("#0d1722")
    text "Репутация Москвы" pos (40,24) size 32 bold True
    text ("День %d   ·   %02d:%02d   ·   %s"%(day,clock//60,clock%60,place)) pos (462,32) size 19
    textbutton "К карте" pos (1100,22) action Hide("districts28")
    frame:
        pos (36,85)
        xysize (353,602)
        vbox:
            spacing 6
            text "Район                         18+" size 18 color "#efc69f"
            for idx28,row28 in enumerate(zones24):
                textbutton (("• " if zone24(place)==idx28 else "")+row28[0]+"   ·   "+("%+d"%standing28(idx28))) action [SetScreenVariable("area28",idx28),SetScreenVariable("offset28",0),SetScreenVariable("page28",0)] selected (area28==idx28) xysize (310,39) text_size 17 padding (10,6)
    frame:
        pos (405,85)
        xysize (839,602)
        vbox:
            spacing 10
            text (zones24[area28][0]+"   /   "+title28(area28)+"   ·   18+   %+d"%standing28(area28)) size 21 color "#91e3cc" bold True
            for ix28,n28 in enumerate(labels28):
                $ v28=reputation28(area28)[ix28]
                hbox:
                    text (n28+"   "+(("%+d"%v28) if ix28==2 else str(v28))) size 18 xsize 317
                    if ix28==2:
                        fixed:
                            xysize (445,11)
                            yalign 0.5
                            add Solid("#304455") xysize (445,9)
                            add Solid("#e8a796" if v28<0 else "#91e3cc") xpos (222+min(0,int(v28*2.22))) xysize (int(abs(v28)*2.22),9)
                            add Solid("#f7f4ed") xpos 222 xysize (1,11)
                    else:
                        bar value v28 range 100 xysize (445,9) yalign 0.5 left_bar Solid("#e8a796" if ix28>=2 else "#91e3cc") right_bar Solid("#304455")
            text clothes_hint28(area28) size 16 color "#baceda" xmaximum 780
            hbox:
                spacing 9
                textbutton "История" action SetScreenVariable("page28",0) selected (page28==0) text_size 16
                textbutton "Об одежде" action SetScreenVariable("page28",3) selected (page28==3) text_size 16
                textbutton "Правила" action SetScreenVariable("page28",1) selected (page28==1) text_size 16
                textbutton ("Приглашение •" if event28 else "Приглашения") action SetScreenVariable("page28",2) selected (page28==2) text_size 16
            if page28==0:
                if not feed28.get(area28):
                    text "В этом районе обо мне пока не говорят." size 18
                $ rows28=feed28.get(area28,[])
                for d28,line28 in rows28[offset28:offset28+4]:
                    text ("День %d   ·   "%d28+line28) size 16 xmaximum 750
                if len(rows28)>4:
                    hbox:
                        spacing 10
                        textbutton "Новее" action SetScreenVariable("offset28",offset28-4) sensitive (offset28>0) text_size 15
                        textbutton "Раньше" action SetScreenVariable("offset28",offset28+4) sensitive (len(rows28)>offset28+4) text_size 15
                if area28==zone24(place) and reputation28(area28)[3]>0:
                    textbutton "Объясниться · 30 мин · слухи −10" action Function(clarify28,area28) sensitive (public28() and not open_date20() and clock+30<1440 and day-marks28.get((area28,"clarify"),-10)>=7) text_size 16
            elif page28==3:
                $ outings282=[row for row in looks282.get(area28,[]) if 0<=day-row[0]<7]
                text ("За 7 дней · "+(("закрытый" if outings282[-1][1]>0 else "вызывающий")+" стиль · %d выходов подряд"%len(outings282) if outings282 else "нет серии")) size 19 color "#91e3cc"
                text "Первый выход даёт обычную оценку. Второй усиливает её на 1, третий и следующие на 2. Смена стиля начинает новую серию." size 16 xmaximum 750
                text "Со второго выхода знакомый очевидец может рассказать о стиле в другом районе. Слух приходит на следующий день и не касается личной жизни." size 16 xmaximum 750
                text "Примерка, нейтральная одежда и скрытое бельё не меняют серию. Учитывается один выход в районе за день." size 16 xmaximum 750
            elif page28==1:
                for rule28 in ("Репутация 18+ от −100 до +100. Из мнения об одежде вычитаются слухи. Оценка не меняет характер или согласие героини.","−80 «Шлюха» · −50 скандальная слава · −25 любит флирт · −10 на виду. От −9 до +9 без ярлыка. От +10 неброский стиль, от +80 скромница.","Клубное мини −10, корсет и кожаная мини по −5. Закрытый верх с брюками, миди или макси +6. Длинное пальто с таким комплектом ещё +2.","Считается первый значимый выход в районе за день. Примерка и бельё под одеждой не влияют. В клубах эффект слабее.","Флирт +4 к слухам, поцелуй на людях +10. Слухи переходят через знакомых. Раз в неделю мнение на 5 ближе к нулю, слухи −4. Разговор снимает до 10."):
                    text rule28 size 16 xmaximum 765
            else:
                if event28:
                    $ who28=event28[1]
                    text (people11[who28][0]+" приглашает · "+events28[event28[2]]) size 21
                    text ("Сегодня · "+zones24[event28[3]][0]+" · 1 час") size 19
                    text (eventlock28() or "Можно встретиться прямо сейчас.") color "#efc69f" size 17
                    hbox:
                        spacing 12
                        textbutton "Встретиться" action Function(attend28,True) sensitive (not eventlock28())
                        textbutton "Отказаться" action Function(attend28,False)
                else:
                    text "На сегодня приглашений нет." size 19
                if news28:
                    text news28 size 16 xmaximum 755

screen dossier28(sheet):
    $ contact28=selected11
    if not eligible25(contact28) or not met11[contact28]:
        text "Выбери знакомого в разделе «Контакты». Для семьи доступна обычная карточка." size 18
    else:
        $ person28=people11[contact28]
        $ nature28=habits28(contact28)
        $ start28,end28=hours28(contact28)
        text ("%s   ·   %s   ·   %s, %02d–%02d   ·   %s"%(person28[0],person28[2],person28[3],start28,end28,"Выходной" if off28(contact28,day) else "Будни")) size 21 color "#91e3cc"
        text ("Характер — %s   ·   Страх — %s   ·   Желание — %s   ·   Интересы — %s"%(manners28[nature28],fears28[nature28],wishes28[nature28],person28[7])) size 17
        text ("Деньги %d ₽    ·    Реакция на публичность — %s    ·    Поправка к влечению %+d"%(budget28.get(contact28,2000+300*contact28),("избегает","нейтральная","приветствует")[tastes21[contact28][2]+1],attitude28(contact28))) size 17 color "#efd2a8"
        $ ratings28=(rel11[contact28],trust20.get(contact28,0),respect28.get(contact28,50),npcfeel23(contact28),interest21(contact28),attachment22(contact28),jealousy21.get(contact28,0),hurt23.get(contact28,0),temper28.get(contact28,0))
        grid 3 3:
            spacing 12
            for label28,num28 in zip(("Дружба","Доверие","Уважение","Романтический интерес","Влечение","Моя привязанность","Ревность","Обида","Раздражение"),ratings28):
                vbox:
                    spacing 4
                    text (label28+"   %d/100"%num28) size 17
                    bar value num28 range 100 xysize (355,7) left_bar Solid("#91e3cc") right_bar Solid("#304455")
        text "Что осталось в памяти" size 19 bold True
        $ recalls28=memories28.get(contact28,[])
        for d28,until28,story28 in recalls28[sheet*4:sheet*4+4]:
            text ("День %d   ·   %s   ·   ещё %d дн."%(d28,story28,until28-day)) size 17
        if not recalls28:
            text "Новые воспоминания появятся после общения." size 17
        if len(recalls28)>4:
            hbox:
                spacing 12
                textbutton "Новее" action SetScreenVariable("sheet",sheet-1) sensitive (sheet>0) text_size 15
                textbutton "Раньше" action SetScreenVariable("sheet",sheet+1) sensitive (len(recalls28)>sheet*4+4) text_size 15
