# Indexed by people11. Topic, sensitivity to flirting, attitude to public attention, quote.
define tastes21 = (
    None,
    ("secret20",22,-1,"Мне нравится, когда у нас есть секрет на двоих."),
    ("limits20",16,-1,"Хочу сближаться постепенно. Мне важно, чтобы мы слышали друг друга."),
    ("spark20",20,1,"Мне проще, когда о симпатии говорят прямо."),
    ("limits20",12,0,"Мне нравится уверенность в своих границах."),
    ("spark20",14,1,"Люблю, когда первый шаг делают навстречу мне."),
    ("secret20",24,-1,"Самые интересные разговоры я оставляю для двоих."),
    ("limits20",18,0,"Мне важно спросить, прежде чем тебя поцеловать."))+tuple((("secret20","spark20","limits20")[i%3],12+i%7*2,i%3-1,("Для меня важна искренность.","Мне нравится, когда мне идут навстречу.","Я ценю уважение к своему темпу.")[i%3]) for i in range(len(extra24)))
define rhythms21 = ("Инициатива","Откровенность","Свой темп")
define cues21 = (("spark20","flirt"),("secret20","fantasy20"),("limits20","pace20"))
default tempo21 = []
default jealousy21 = {}
default visibility21 = [0]*4
default seen21 = {}
default talked21 = {}
default lastnight21 = 0

init python:
    def rhythm21():
        return [sum(row[j] for row in tempo21) for j in range(3)]

    def drive21():
        lead,openness,pace=rhythm21()
        return min(12,2*lead+openness)

    def interest21(i):
        if i<=0 or kin11(i) or not met11[i] or i>=len(tastes21) or not tastes21[i]: return 0
        topic,sensitivity,public,quote=tastes21[i]
        affinity=rhythm21()[("spark20","secret20","limits20").index(topic)]
        style=8 if look[6]==people11[i][10] else 0
        return clamp((appearance()*4+rel11[i]*3+trust20.get(i,0)*3)//10+
            attitude28(i)+style+2*affinity+public*(visibility21[people11[i][4]]//5)-jealousy21.get(i,0)//2)

    def date21(i):
        global mood
        score=interest21(i)
        delta=3 if score>=70 else 1 if score>=45 else 0
        mood=clamp(mood+delta)
        msg=("Между нами явно искрит." if delta==3 else "Разговор завязался легко." if delta else "Присматриваемся друг к другу.")
        journal18("%s · интерес %d/100. %s"%(people11[i][0],score,msg))
        return " "+msg

    def match21(i,k):
        if tastes21[i][0]!=k: return ""
        trust20[i]=clamp(trust20.get(i,0)+3)
        return " Эта тема особенно важна для нас обоих."

    def crowd21():
        if place in ("Квартира",home25()) or places.index(place)>=36: return -1
        if venue25(): return 3 if venue25()[1] in ("club","private","bar") else 1
        if places.index(place)>=7: return next(p[4] for p in extra24 if p[3]==place)
        if place=="Парк" or place=="Коворкинг": return 2
        if place in ("Арбат","ВДНХ"): return 3
        return 1

    def sees21(t):
        if partner11<=0 or crowd21()<0: return False
        if today11==partner11 and open_date20(): return True
        p=people11[partner11]
        return place==p[3] and t<hours28(partner11)[1]*60 and t+30>hours28(partner11)[0]*60

    def hint21():
        c=crowd21()
        if c<0: return "30 мин · приватно"
        if sees21(clock): return "30 мин · увидит "+people11[partner11][0]
        return "30 мин · "+circles11[c]

    def flirt21():
        global note
        c=crowd21()
        if c<0: return
        if seen21.get(c)!=day:
            seen21[c]=day
            visibility21[c]=clamp(visibility21[c]+10)
            msg="Флирт заметили · %s, интимная репутация %d/100."%(circles11[c],visibility21[c])
            journal18(msg)
            note+=" "+msg
        i=partner11
        street28()
        scene28("flirt")
        if not sees21(clock-30) or touches11.get((i,"saw21"))==day: return
        touches11[i,"saw21"]=day
        gain=max(5,tastes21[i][1]-trust20.get(i,0)//10)
        before=jealousy21.get(i,0)
        jealousy21[i]=clamp(before+gain)
        msg="%s видит флирт. Ревность +%d. Можно обсудить это в разделе «Люди»."%(people11[i][0],jealousy21[i]-before)
        journal18(msg)
        note+=" "+msg

    def resolve21(i):
        global strain
        amount=min(jealousy21[i],18+rhythm21()[2])
        jealousy21[i]-=amount
        talked21[i]=day
        strain=clamp(strain-3)
        msg="Мы обсудили, что считаем флиртом и чего ждём друг от друга. Ревность −%d."%amount
        journal18(people11[i][0]+" · "+msg)
        return msg

    def night21():
        global lastnight21
        d=day-1
        if d<=lastnight21: return
        lastnight21=d
        tempo21.append(tuple(int(any(used10.get(k) for k in group)) for group in cues21))
        del tempo21[:-7]
        for c in range(4):
            if seen21.get(c)!=d: visibility21[c]=max(0,visibility21[c]-2)
        for i in list(jealousy21):
            level=jealousy21[i]
            if i==partner11 and level>=30 and talked21.get(i)!=d:
                loss=min(trust20.get(i,0),2)
                trust20[i]=trust20.get(i,0)-loss
                if loss: journal18("%s · не обсудили ревность. Доверие −%d."%(people11[i][0],loss))
            jealousy21[i]=max(0,level-4)

screen chemistry_panel21():
    $ counts21=rhythm21()
    text "Темперамент за последние семь завершённых дней" size 22 bold True color "#91e3cc"
    hbox:
        spacing 30
        for n21,caption21 in enumerate(rhythms21):
            vbox:
                spacing 6
                text ("%s   %d / 7"%(caption21,counts21[n21])) size 18
                bar value counts21[n21] range 7 xysize (235,7) left_bar Solid("#91e3cc") right_bar Solid("#354959")
        text ("К желанию   +%d"%drive21()) size 18 color "#efd2a8"
    text "Инициатива и откровенность усиливают желание. Если я знаю свой темп, мне легче обсуждать ревность." size 16 color "#bacdda"
    use selector24
    if selected11>0 and met11[selected11]:
        $ person21=selected11
        $ t21=tastes21[person21]
        text ("«"+t21[3]+"»") size 20 color "#efd2a8"
        text ("Интерес ко мне  %d/100     Внешность  %d/100     Доверие  %d/100     Ревность  %d/100"%(interest21(person21),appearance(),trust20.get(person21,0),jealousy21.get(person21,0))) size 18
        text ("На свидании особенно ценит разговор «%s». %s"%(topics20[t21[0]][0],("Любит внимание публики." if t21[2]>0 else "Ценит приватность." if t21[2]<0 else "Публичность не важна."))) size 16
        if partner11==person21 and jealousy21.get(person21,0):
            text "Люди → Отношения → Обсудить ревность. При 30 и выше без разговора доверие снижается на 2 за ночь." size 16 color "#efaa86"
    text "Интимная репутация · где замечали мой флирт" size 21 bold True color "#91e3cc"
    hbox:
        spacing 26
        for c21 in range(1,4):
            text ("%s  %d/100"%(circles11[c21],visibility21[c21])) size 17 color colors11[c21]
    text "В каждом кругу публичный флирт добавляет 10 один раз за день. Тихий день снимает 2. Свидания и личные разговоры остаются между нами." size 16 xmaximum 1050 color "#bacdda"
