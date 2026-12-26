# The sender, day and type identify a message. Reading screens never advances the simulation.
default inbox23 = []
default sent23 = {}
default affection23 = {}
default hurt23 = {}
default connections23 = {}
default crisis23 = {}
default processed23 = 0
default pause23 = {}
default plans23 = {}
define greetings23 = (
    "Как ты там? Нашла в альбоме ещё одну нашу фотографию.",
    "В наушниках сейчас дождь и шум трамвая. Угадай, где записано?",
    "Рисую наш двор. Как думаешь, оставить в кадре бельевые верёвки?",
    "Пытаюсь придумать название для нового кофе. Есть минутка?",
    "Нашла в парке дорожку без единого светофора. Как ты сегодня?",
    "На Арбате потрясающий свет. Хочешь, покажу пару кадров?",
    "На турнире опять ничья. Ты бы рискнула всем ради победы?",
    "У моего кактуса второй бутон! Кажется, пора придумать ему имя.")+tuple(p[11] for p in extra24)
define invites23 = ("","Хочу дать тебе послушать новый трек. Устроим свидание?","Выберем друг другу по книге и погуляем вдвоём?","Я знаю тихую кофейню. Пойдём на свидание?","Встретимся у пруда? Сегодня без секундомера.","Погуляем вдвоём по переулкам? Камеру оставлю дома.","По одной партии и десерт на двоих? Хочу тебя увидеть.","Хочу хоть раз выбрать цветы для тебя. Увидимся?")+tuple("Встретимся после работы? Меня сегодня можно найти здесь — "+p[3]+"." for p in extra24)
define encounters23 = (
    (1,5,"на съёмке концерта"),(2,7,"на мастер-классе по оформлению витрин"),
    (4,6,"на турнире в парке"),(3,7,"на ярмарке у кафе"),
    (2,5,"на выставке иллюстраций"),(1,6,"на репетиции открытия турнира"),
    (3,4,"на утренней пробежке"))+morelinks24
init python:
    def npcfeel23(i):
        if not i: return 0
        return affection23.get(i,min(60,rel11[i]//3+dates11[i]*6+trust20.get(i,0)//4))

    def status23(i):
        if kin11(i): return "Семья"
        if i in fights11 or hurt23.get(i,0)>=15: return "Обида"
        v=npcfeel23(i)
        return "Влюблённость" if v>=55 and dates11[i]>=2 else "Симпатия" if v>=30 else "Дружеский интерес"

    def pending23():
        return sum(1 for m in inbox23 if not m[5])

    def send23(i,kind,line,other=0):
        inbox23.insert(0,(day,i,kind,line,other,""))
        del inbox23[24:]
        sent23[i]=day

    def close23(m,answer):
        if m in inbox23 and not m[5]:
            inbox23[inbox23.index(m)]=m[:5]+(answer,)

    def update23(i,k):
        if i<=0: return
        memory28(i,k)
        if k in topics20:
            affection23[i]=clamp(npcfeel23(i)+(5 if tastes21[i][0]==k else 2))
            return
        if k=="miss":
            hurt23[i]=clamp(hurt23.get(i,0)+22)
        elif k in ("sorry","help","repair21","mend22","talk23"):
            hurt23[i]=max(0,hurt23.get(i,0)-18)
        elif k=="tell22":
            hurt23[i]=clamp(hurt23.get(i,0)+30)
        gains={"date":8,"chat":3,"reply23":2,"help":6,"pair":6,"miss":-8,"sorry":3,"mend22":4,"tell22":-15,"talk23":3}
        if k in gains:
            affection23[i]=clamp(npcfeel23(i)+gains[k])
        if k in ("date","pair","end","sorry","repair21","mend22","talk23"):
            for m in list(inbox23):
                if m[1]!=i: continue
                if k in ("sorry","repair21","mend22","talk23") and m[2]=="warning": close23(m,"Мы поговорили")
                if k=="date" and m[2]=="date": close23(m,"Встреча состоялась")
                if k=="pair" and m[2]=="pair": close23(m,"Мы вместе")
                if k=="sorry" and m[2]=="hurt": close23(m,"Мы помирились")
                if k=="end": close23(m,"Отношения завершены")
        if k=="end":
            crisis23.pop(i,None)
            affection23[i]=npcfeel23(i)//2
            pause23[i]=day+5
        if k in ("pair","date"):
            for m in list(inbox23):
                if m[2]=="date" or (k=="pair" and m[2]=="pair"):
                    close23(m,"Планы изменились")

    def decide23(i):
        # A player can act on two separate warnings before the third morning.
        if i<1: return False
        issue=i in fights11 or jealousy21.get(i,0)>=30 or hurt23.get(i,0)>=20 or bool(repair22.get(i))
        effort=any(touches11.get((i,k))==day-1 for k in ("sorry","repair21","mend22","talk23"))
        if not issue or effort:
            if crisis23.pop(i,None):
                send23(i,"news","Спасибо, что мы поговорили. Я хочу дать нам ещё один шанс.")
                return True
            return False
        n=crisis23.get(i,0)+1
        crisis23[i]=n
        if n>=3:
            end_pair23(i)
            send23(i,"news","Я не хочу продолжать отношения. Мне нужно побыть отдельно.")
            remember22(i,"Партнёр решил закончить отношения после затяжного конфликта.")
        else:
            send23(i,"warning","Мне тяжело. Давай поговорим о том, что случилось." if n==1 else "Так больше не могу. Если сегодня мы не поговорим, завтра я уйду.")
        return True

    def network23():
        if day%3: return
        a,b,where=encounters23[(day//3-1)%len(encounters23)]
        connections23[a,b]=min(100,connections23.get((a,b),0)+20)

    def morning23():
        global processed23,note
        if processed23>=day: return
        processed23=day
        for m in list(inbox23):
            if m[0]<day: close23(m,"Срок ответа прошёл" if m[2]!="news" else "В архиве")
        network23()
        for i in range(1,len(people11)):
            if not eligible25(i): continue
            if not met11[i]: continue
            if i not in fights11: hurt23[i]=max(0,hurt23.get(i,0)-2)
            affection23[i]=clamp(npcfeel23(i)-int(day-last11[i]>7)-int(hurt23.get(i,0)>=15))
        if not decide23(partner11):
            candidates=[]
            for i in range(len(people11)):
                if kin11(i) or people11[i][1]<18 or i>=len(greetings23): continue
                if not met11[i] or pause23.get(i,0)>day: continue
                gap=day-sent23.get(i,-5)
                if i in fights11:
                    if gap>=2: candidates.append((100,i,"hurt","Ты не пришла. Я расстроен. Давай обсудим это?" if i in (1,3,5,7) else "Ты не пришла. Мне было обидно. Поговорим?",0))
                    continue
                if gap<2: continue
                if i and i not in couples24 and partner11<0 and status23(i)=="Влюблённость" and rel11[i]>=70:
                    candidates.append((90,i,"pair","Ты для меня больше, чем друг. Хочешь встречаться только со мной?",0))
                for a,b,where in encounters23:
                    if i not in (a,b) or not connections23.get((a,b)): continue
                    j=a+b-i
                    if not met11[j] and rel11[i]>=40 and plans23.get((i,j),0)<=day:
                        candidates.append((80,i,"intro","Мы познакомились "+where+". Это "+people11[j][0]+", "+people11[j][2]+". Добавить тебя в общий чат?",j))
                if i and not dateblock11(i) and interest21(i)>=35 and day>=2 and plans23.get(i)!="date":
                    text23=invites23[i]
                    if dates11[i] and day-last11[i]<=7:
                        text23="Мне хорошо с тобой. Увидимся сегодня?" if npcfeel23(i)>=45 else "В прошлый раз мы так и не успели обо всём поговорить. Ещё одно свидание?"
                    candidates.append((65+min(10,gap),i,"date",text23,0))
                elif gap>=3:
                    line=greetings23[i]
                    if day-last11[i]>7 and last11[i]: line="Давно от тебя нет вестей. Как ты?"
                    elif strain>=60 and rel11[i]>=50: line="Кажется, у тебя непростая неделя. Хочешь выговориться?"
                    candidates.append((min(60,10+gap*4),i,"chat",line,0))
            if candidates:
                _,i,kind,line,other=max(candidates)
                send23(i,kind,line,other)
                plans23[i]=kind
                if other: plans23[i,other]=day+10
        if pending23(): note+=" Новое сообщение · Люди → Почта."

    def choices23(m):
        d,i,kind,line,j,result=m
        if result or d!=day: return []
        rows=[]
        if kind=="date":
            rows=[("date","Начать свидание",60,dateblock11(i))]
        elif kind=="pair":
            rows=[("pair","Стать парой",30,"Условия изменились" if partner11>=0 or i in couples24 or rel11[i]<70 or dates11[i]<2 or i in fights11 else "")]
        elif kind=="intro":
            rows=[("intro23","Познакомиться",10,"Уже знакомы" if met11[j] else "")]
        elif kind in ("warning","hurt"):
            if i in fights11:
                rows=[("sorry","Извиниться",15,"")]
            elif repair22.get(i):
                rows=[("mend22","Обсудить доверие",30,"Завтра" if repair22[i][1]>=day else "")]
            elif i==partner11:
                rows=[("talk23","Поговорить о ссоре",25,"")]
        elif kind=="chat":
            rows=[("reply23","Ответить",10,"")]
        return rows+[("pass23","Прочитано" if kind=="news" else "Отложить без ответа",0,"")]

    def respond23(m,k):
        global socialpage,selected11
        if m not in inbox23: return
        i=m[1]
        row=next((x for x in choices23(m) if x[0]==k),None)
        if not row or locked11(i,row): return
        if k=="pass23":
            if i>0 and m[2] in ("pair","date"): memory28(i,k)
            close23(m,"Прочитано" if m[2]=="news" else "Без ответа")
            if m[2] in ("pair","date"): pause23[i]=day+4

            return
        if k in ("date","pair","sorry"):
            socialpage=0 if k=="sorry" else 1
        elif k=="mend22":
            socialpage=6
        else:
            socialpage=7
        socialact(i,k)
        if touches11.get((i,k))!=day: return
        close23(m,"Ответ отправлен")
        if k=="date": return
        socialpage=7

    def reply_rows23(i):
        return [r for m in inbox23 if m[1]==i for r in choices23(m) if r[0] in ("intro23","reply23","talk23")]

    def reply23(i,k):
        if k=="intro23":
            j=next(m[4] for m in inbox23 if m[1]==i and m[2]=="intro" and not m[5])
            met11[j]=True
            rel11[j]=20
            last11[j]=day
            return "В моих контактах теперь есть "+people11[j][0]+"."
        if k=="talk23":
            jealousy21[i]=max(0,jealousy21.get(i,0)-18)
            return "Мы выслушали друг друга. Завтра решим, как быть дальше."
        change11(i,1)
        return "Мы немного поболтали. Приятно, когда обо мне помнят."

    def end_pair23(i):
        global partner11,plan12
        if i!=partner11 or i<=0: return
        plan12=False
        leave27(i,True)
        separate22(i)
        update23(i,"end")
        jealousy21.pop(i,None)
        partner11=-1
        dates11[i]=0
        if today11==i: used10["no10"]=1

screen mail23(sheet):
    hbox:
        spacing 20
        text "Входящие" size 23 bold True color "#91e3cc" yalign 0.5
        textbutton "Новее" action SetScreenVariable("sheet",sheet-1) sensitive sheet>0 text_size 16
        textbutton "Раньше" action SetScreenVariable("sheet",sheet+1) sensitive (sheet+1)*3<len(inbox23) text_size 16
        text "Ответить можно до конца дня. Ссора требует внимания." size 16 color "#bacdda" yalign 0.5
    if not inbox23:
        text "Пока тихо. Утром здесь могут появиться сообщения и приглашения." size 18
    for m23 in inbox23[sheet*3:sheet*3+3]:
        $ sender23=m23[1]
        vbox:
            spacing 6
            hbox:
                spacing 22
                text people11[sender23][0] size 20 bold True color colors11[people11[sender23][4]]
                text ("День %d   ·   %s"%(m23[0],m23[5] or "Ждёт ответа")) size 16 yalign 0.5 color "#efd2a8"
            text m23[3] size 18 xmaximum 1080
            if m23[2]=="warning" and not m23[5]:
                text "Если конфликт останется без внимания два дня подряд, партнёр уйдёт." size 16 color "#efaa86"
            if not m23[5]:
                hbox:
                    spacing 12
                    for r23 in choices23(m23):
                        $ lock23=locked11(sender23,r23)
                        textbutton (r23[1]+(" · "+lock23 if lock23 else " · %d мин"%r23[2] if r23[2] else "")) action Return(("mail23",m23,r23[0])) sensitive (not lock23) text_size 16
    if connections23:
        text "Общие знакомые" size 19 color "#91e3cc" bold True
        text (",  ".join(people11[a][0]+" и "+people11[b][0] for a,b in list(connections23)[-8:] if met11[a] and met11[b]) or "Пока никто не представил меня своим друзьям.") size 16 color "#bacdda" xmaximum 1100
