# Fictional gameplay counters. All time-based effects use the shared game clock.
default bladder25 = 18
default gut25 = 25
default load25 = 30
default breath25 = 85
default dental25 = 85
default hygiene25 = 85
default feet25 = 0
default exposure25 = 0
default immunity25 = 75
default illness25 = 0
default sprain25 = 0
default rash25 = 0
default carry25 = {}
default absences25 = [0,0]
default lastbrush25 = -1
default drive25 = 50
default policy25 = 0
default limits25 = True
default stock25 = 3
default pills25 = 7
default pillday25 = -1
default streak25 = 0
default pending25 = None
default infection25 = False
default detected25 = False
default check25 = -1
default riskday25 = -1
default reflection25 = ""
define methods25 = ("Презерватив","Таблетки","Оба метода")
define services25 = {
    "w25wc":("В туалет",5,0),
    "w25brush":("Почистить зубы",5,0),
    "w25care":("Интимная гигиена",10,0),
    "w25feet":("Дать ногам отдых",20,0),
    "w25rest":("Восстановление дома",60,0),
    "w25dent":("Стоматолог",60,450),
    "w25doc":("Терапевт",45,300),
    "w25gyn":("Гинеколог",45,400),
    "w25screen":("Анализ на ИППП",30,350),
    "w25treat":("Лечение в клинике",60,500),
    "w25buy":("3 презерватива",10,180),
    "w25pack":("7 таблеток",10,200),
    "w25pill":("Принять таблетку",1,0),
    "w25test":("Тест на беременность",5,100)}
init python:
    def units25(name,amount,step):
        n,carry25[name]=divmod(carry25.get(name,0)+amount,step)
        return n

    def weather25():
        # A compressed fictional year with four 30-day seasons.
        return (8,23,6,-6)[((day-1)//30)%4]+(day*13)%11-5-(4 if clock<420 or clock>=1200 else 0)

    def shoes25():
        return wear13[8] in (106,110,111) if use13 else outfit==2

    def thermal25():
        outer=wear13[0] if use13 else -1
        warmth=(14 if outer in (3,16,18,19,21,22) else 9 if outer>=0 else 0)
        if use13 and wear13[7]>=0: warmth+=2
        elif use13 and wear13[6]>=0: warmth+=1
        return weather25()+warmth

    def odour25():
        return clamp(sweat*3//4+(100-hygiene25)//4)

    def discomfort25():
        return min(20,sum(max(0,x-72) for x in (bladder25,gut25,feet25,exposure25))//6+max(0,load25-95)//8+3*bool(rash25))

    def blocked25(k):
        if illness25 and k in ("run","class18","work","gig","shift","dance","party","sport"): return "Больничный · %d дн."%illness25
        if sprain25 and k in ("run","heels","dance","sport"): return "Травма · %d дн."%sprain25
        if k in ("run","dance","sport") and load25>115: return "Тяжесть после еды"
        if k in ("run","class18","work","gig","shift","dance","sport") and max(bladder25,gut25)>=95: return "Сначала в туалет"
        return ""

    def welltick25(k,m):
        global bladder25,gut25,load25,breath25,hygiene25,feet25,exposure25,sweat,gl_last,sprain25,gl_pain
        outside=k in places or k in ("walk","run","yard")
        active=physical221(k)
        bladder25=clamp(bladder25+units25("water",m*(2 if water>65 else 1),12))
        digested=min(load25,units25("meal",m,5))
        load25-=digested
        gut25=clamp(gut25+units25("gut",digested,2))
        breath25=clamp(breath25-units25("breath",m,25))
        hygiene25=clamp(hygiene25-units25("skin",m*(3 if active else 1),30))
        if k=="wash" or (k=="enjoy25" and venue25() and venue25()[1]=="spa"): hygiene25=100
        if outside:
            t=thermal25()
            exposure25=clamp(exposure25+units25("thermal",m*max(0,12-t,t-27),20))
            sweat=clamp(sweat+units25("heat",m*max(0,t-24),32))
        else:
            exposure25=clamp(exposure25-units25("indoor",m,3))
        if outside or active or k in ("heels","work","gig","shift26"):
            heels=k=="heels" or shoes25()
            feet25=clamp(feet25+units25("feet",m*(max(2,7-rating("heels")//16) if heels else 1),15))
            if heels and k!="heels" and units25("practice",m,90): gl_gain("heels",2)
            if active and not sprain25 and fatigue12>=85 and (feet25>=80 or soreness221>=65):
                sprain25=2
                gl_pain=clamp(gl_pain+20)
                bioevent("Перегрузка. Придётся отложить тренировки на два дня.")
        elif k in ("rest","sit","nap221"): feet25=clamp(feet25-m//2)
        gl_last=max(0,gl_last-units25("discomfort",m*discomfort25(),180))

    def wellnight25():
        global immunity25,illness25,sprain25,feet25,exposure25,bladder25,gut25,load25,dental25,breath25,hygiene25,rash25,gl_skin,streak25
        if pillday25<day-1: streak25=0
        if lastbrush25<day-1: dental25=clamp(dental25-3)
        breath25=clamp(breath25-25)
        hygiene25=clamp(hygiene25-12)
        if hygiene25<25: rash25=2
        else: rash25=max(0,rash25-1)
        if sweat>=70 or missed221>90: gl_skin=clamp(gl_skin-5)
        if illness25: illness25-=1
        elif immunity25<=25 and (exposure25>=55 or recovery12<45):
            illness25=2
            bioevent("Простуда. Два дня больничного, можно отдохнуть или сходить к терапевту.")
        immunity25=clamp(immunity25+(6 if recovery12>=70 else -7)-exposure25//10-4*int(water<15))
        sprain25=max(0,sprain25-1)
        exposure25=0
        feet25=clamp(feet25-slept221//9)
        bladder25=clamp(bladder25+slept221//24)
        digest=min(load25,slept221//6)
        gut25=clamp(gut25+digest//2)
        load25-=digest

    def planok25():
        return eligible25(partner11) and not pending25 and bioPhase()<4 and pillday25!=day and not detected25

    def safe25():
        if not eligible25(today11): return "Нет подходящей встречи"
        if detected25: return "Сначала лечение"
        if limits25 and not used10.get("limits20"): return "Сначала обсудить границы"
        if plan12:
            return "" if today11==partner11 and planok25() else "Отменить планирование"
        if policy25!=1 and not stock25: return "Нужны презервативы"
        if policy25!=0 and (pillday25!=day or streak25<3): return "Нет серии приёма · Организм"
        return ""

    def after25(planned):
        global stock25,infection25,riskday25,hygiene25,reflection25,strain,mood
        if not planned and policy25!=1: stock25-=1
        else:
            riskday25=day
            infection25=infection25 or renpy.random.randrange(8)==0
        hygiene25=clamp(hygiene25-15)
        if used10.get("limits20") or trust20.get(today11,0)>=20:
            reflection25="Меня услышали. Мне спокойно рядом с этим человеком."
            strain=clamp(strain-4)
            mood=clamp(mood+3)
        else:
            reflection25="Хочу обсудить, чего мы ждём от следующей встречи."
            strain=clamp(strain+3)
        return reflection25

    def reveal25():
        global pending25,expecting12,co12
        when,i,success=pending25
        pending25=None
        if success:
            co12=i
            expecting12=day-when+1
            bioevent("Беременность подтверждена. Второй родитель — "+people11[i][0]+".")
        else: bioevent("Результат отрицательный. Планирование можно включить заново.")

    def lockcare25(k):
        name,m,cost=services25[k]
        if clock+m>=1440: return "Поздно"
        if money<cost: return "Мало денег"
        if k in ("w25doc","w25dent","w25screen","w25gyn","w25treat"):
            if clock<540 or clock+m>1200: return "Приём 09–20"
            if open_date20(): return "Идёт встреча"
        if k in ("w25rest","w25care","w25brush") and place!=home25(): return "Только дома"
        if k=="w25pill":
            if plan12 or pending25 or expecting12: return "Планирование или беременность"
            if pillday25==day: return "Уже принято"
            if not pills25: return "Нет запаса"
        if k=="w25test":
            if not pending25: return "Нет ожидания"
            if day-pending25[0]<7: return "С дня %d"%(pending25[0]+7)
        if k=="w25treat" and not detected25: return "Нет назначения"
        return ""

    def care25(k):
        global clock,money,bodymsg,bladder25,gut25,breath25,gl_teeth,lastbrush25,hygiene25,feet25,immunity25,fatigue12,dental25,illness25,rash25,check25,detected25,infection25,pills25,stock25,pillday25,streak25,riskday25
        if k not in services25 or lockcare25(k): return
        name,m,cost=services25[k]
        before=snap10()
        money-=cost
        clock+=m
        gl_tick(k,m,before)
        bodymsg=name+" · %d мин"%m
        if k=="w25wc": bladder25=gut25=0
        elif k=="w25brush":
            breath25=gl_teeth=100
            lastbrush25=day
        elif k=="w25care": hygiene25=100
        elif k=="w25feet": feet25=clamp(feet25-45)
        elif k=="w25rest":
            fatigue12=clamp(fatigue12-30)
            immunity25=clamp(immunity25+12)
        elif k=="w25dent": dental25=100
        elif k=="w25doc":
            immunity25=clamp(immunity25+25)
            illness25=min(1,illness25)
        elif k=="w25gyn":
            rash25=0
            if pending25 and day-pending25[0]>=7: reveal25()
            else: bodymsg="Осмотр завершён. Раздражения нет. Анализ на ИППП оплачивается отдельно."
        elif k=="w25screen":
            check25=day
            riskday25=-1
            detected25=infection25
            bodymsg="Назначено лечение в клинике." if detected25 else "Игровой анализ отрицательный."
        elif k=="w25treat":
            detected25=infection25=False
            bodymsg="Курс лечения завершён."
        elif k=="w25buy": stock25+=3
        elif k=="w25pack": pills25+=7
        elif k=="w25pill":
            pills25-=1
            streak25=streak25+1 if pillday25==day-1 else 1
            pillday25=day
        elif k=="w25test": reveal25()

screen service25(keys):
    hbox:
        spacing 12
        for service in keys:
            $ label25,mins25,cost25=services25[service]
            $ why25=lockcare25(service)
            button:
                xysize (352,62)
                padding (12,6)
                action Return(service)
                sensitive (not why25)
                vbox:
                    text label25 size 18 bold True
                    text (why25 or "%d мин   ·   %d ₽"%(mins25,cost25)) size 16 color ("#f0c897" if why25 else "#91e3cc")

screen wellness25():
    if bodytab==7:
        text ("На улице %+d °C   ·   %s   ·   Дискомфорт %d из 20"%(weather25(),"зябко" if thermal25()<12 else "жарко" if thermal25()>27 else "по погоде",discomfort25())) size 21 bold True color "#91e3cc"
        hbox:
            spacing 18
            for group25 in ((("Мочевой пузырь",bladder25),("Кишечник",gut25),("Желудок",min(100,load25))), (("Запах пота",odour25()),("Нагрузка на стопы",feet25),("Холод или жара",exposure25)), (("Свежее дыхание",breath25),("Чистота волос",gl_hair),("Состояние кожи",gl_skin))):
                vbox:
                    spacing 6
                    for title25,value25 in group25:
                        text ("%s   ·   %d"%(title25,value25)) size 17
                        bar value value25 range 100 xysize (340,6) left_bar Solid("#91e3cc" if group25[0][0]=="Свежее дыхание" else "#e2b585") right_bar Solid("#354959")
        text (("Тяжесть после еды. " if load25>115 else "")+("Мозоли. " if feet25>=80 else "")+"Переполненный мочевой пузырь и кишечник мешают занятиям. Каблуки быстрее утомляют ноги, навык смягчает нагрузку.") size 17 xmaximum 1070
        use service25(("w25wc","w25brush","w25care"))
        use service25(("w25feet","w25rest"))
    elif bodytab==8:
        text ("Иммунитет %d   ·   Здоровье зубов %d   ·   Интимная гигиена %d"%(immunity25,dental25,hygiene25)) size 21 bold True color "#91e3cc"
        text ("Простуда %d дн.   ·   Травма %d дн.   ·   Раздражение %d дн."%(illness25,sprain25,rash25)) size 18
        text ("Больничный за всё время   ·   Пропущено учебных дней %d   ·   Отсрочка на работе %d дн."%tuple(absences25)) size 17
        text ("ИППП   ·   "+("Назначено лечение" if detected25 else "После риска ещё не было анализа" if riskday25>=0 else "Последняя проверка в день %d"%check25 if check25>=0 else "Проверок пока не было")) color "#f0c897" size 18
        text "Запись в клинику с 09:00 до 20:00. Время визита включает дорогу. Приём у гинеколога снимает раздражение и даёт результат доступного теста." size 16 xmaximum 1070
        use service25(("w25doc","w25dent","w25gyn"))
        use service25(("w25screen","w25treat"))
    else:
        text ("Либидо %d   ·   Желание сейчас %d   ·   %s"%(drive25,desire10(),"Планирование без защиты" if plan12 else methods25[policy25])) size 21 bold True color "#91e3cc"
        hbox:
            spacing 8
            for ix25,option25 in enumerate(methods25):
                textbutton option25 action SetVariable("policy25",ix25) selected (policy25==ix25 and not plan12) sensitive (not plan12) text_size 16
            textbutton ("Сначала обсудить границы · "+("да" if limits25 else "нет")) action ToggleVariable("limits25") selected limits25 text_size 16
        text ("Презервативы %d   ·   Таблетки %d   ·   Дней подряд %d   ·   %s"%(stock25,pills25,streak25,"Сегодня принято" if pillday25==day else "Сегодня не принято")) size 17
        text "В игре для таблеток нужна серия из 3 дней. Без презерватива есть риск ИППП. Беременность возможна только при планировании во вкладке «Семья»." size 16 xmaximum 1080
        use service25(("w25buy","w25pack","w25pill"))
        hbox:
            spacing 12
            use service25(("w25test",))
            if pending25:
                text ("Попытка в день %d. Автоответ в день %d."%(pending25[0],pending25[0]+14)) size 17 yalign 0.5
            else:
                text reflection25 size 16 xmaximum 680 yalign 0.5
    text "Игровая модель. Сроки и эффекты вымышлены и не подходят для медицинских решений." size 15 color "#e8c89c"
