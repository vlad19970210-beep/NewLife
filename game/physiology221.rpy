# Game balance units, not a medical or nutrition model.
default remainder221 = [0,0,0]
default energy221 = 0
default protein221 = 0
default alarm221 = 8
default slept221 = 0
default missed221 = 0
default nap221 = 0
default comfort221 = 0
default soreness221 = 0
default nights221 = []
default meals221 = []

define dishes221 = {
    "eat": ("Домашняя еда",50,3,1),
    "lunch": ("Обед в кафе",65,4,1),
    "snack221": ("Перекус",30,2,0),
    "protein221": ("Белковый ужин",55,3,2),
    "dinner221": ("Ресторан",80,5,1),
    "hotel221": ("Завтрак в отеле",45,3,1)}
init python:
    def meal221(key):
        global fullness,intake12,energy221,protein221
        title,sat,energy,protein=dishes221[key]
        renpy.store.load25=min(200,load25+sat)
        renpy.store.breath25=clamp(breath25-8)
        fullness=clamp(fullness+sat)
        intake12+=1
        energy221+=energy
        protein221+=protein
        meals221.insert(0,(day,clock,title,energy,protein))
        del meals221[40:]

    def physical221(key):
        return key in ("run","party","dance","cheer12") or (key in ("practice10","exam10") and (gl_group in ("Единоборства","Спорт","Танцы") or gl_pick in ("stren","stren_plus","agil","butt_tr","vital")))

    def needs221(key,mins):
        global water,fullness,sweat,foodlow12,thirst12
        if mins<=0: return
        heavy=physical221(key)
        rates=(10 if key=="run" else 7 if heavy else 4,4 if heavy else 3,8 if key=="run" else 5 if heavy else 2)
        # Exact minute at which the value falls below 25, including partial intervals.
        for i,rate in enumerate(rates):
            value=(water,fullness,sweat)[i]
            before=remainder221[i]
            units,remainder221[i]=divmod(before+mins*rate,30)
            if i<2:
                first=max(1,((value-24)*30-before+rate-1)//rate)
                low=max(0,mins-first+1)
                if i==0:
                    water=clamp(value-units)
                    thirst12+=low
                else:
                    fullness=clamp(value-units)
                    foodlow12+=low
            elif key=="wash" or (key=="enjoy25" and venue25() and venue25()[1]=="spa"):
                sweat=remainder221[i]=0
            else:
                sweat=clamp(value+units)
        if key in dishes221: meal221(key)
        if key=="enjoy25" and venue25() and venue25()[1]=="dinner": meal221("dinner221")

    def bedtime221():
        global slept221,missed221
        # Sleeping early skips idle evening hours, with at most ten hours counted.
        slept221=min(600,max(0,1440+alarm221*60-clock))
        missed221=min(720,max(0,missed221+480-slept221))

    def nightcost221(deficit,withdrawal):
        global soreness221,nap221,comfort221,energy221,protein221
        global health,gl_pain,mass12,muscle12
        penalties=[
            ("Самочувствие",discomfort25()+8*bool(illness25)+4*bool(sprain25)),
            ("Недосып",min(24,missed221//15)),
            ("Питание и вода",deficit),
            ("Нагрузка",min(25,bodyload//18)),
            ("Напряжение",strain//10),
            ("Алкоголь",8*used10.get("drink10",0)),
            ("Никотин",cigs12*2),
            ("Кофеин",8 if coffee12>0 else 0),
            ("Цикл и восстановление",max(0,phaseCost()-comfort221)),
            ("Тяга",withdrawal),
            ("Дискомфорт",min(8,gl_pain//15+max(0,sweat-75)//6))]
        cost=sum(v for t,v in penalties)
        recovery=max(30,100-cost)
        soreness221=clamp(soreness221//2+max(0,bodyload-60)//6+strength12//10)
        gl_pain=clamp(gl_pain+soreness221//4)
        # A target is a gameplay unit. Body composition is held during story recovery.
        target=6+bodyload//90
        if not expecting12 and day-birth12>42:
            delta=max(-3,min(3,energy221-target))
            mass12=max(-3.0,min(5.0,mass12+delta*.025))
            if strength12>=60 and recovery>=65 and protein221>=2:
                muscle12=min(5.0,muscle12+min(2,strength12//60)*.025)
        health=clamp(health+(-4 if not water or not fullness else -2 if recovery<50 else 3+rating("medcn")//20 if recovery>=75 else 0))
        nights221.insert(0,(day-1,slept221,missed221,recovery,tuple((t,v) for t,v in penalties if v),energy221,target,protein221,foodlow12,thirst12,soreness221))
        del nights221[30:]
        nap221=comfort221=energy221=protein221=0
        return cost

    def caretime221(key):
        return {"snack221":10,"protein221":40,"nap221":25,"comfort221":20}[key]

    def reason221(key):
        minutes=caretime221(key)
        if clock+minutes>=1440: return "Слишком поздно"
        if key!="snack221" and place!=home25(): return "Только дома"
        if key in ("snack221","protein221"):
            if not food: return "Нет порций"
            if fullness>=95: return "Я сыта"
        if key=="nap221" and (nap221 or clock>=1080): return "Раз в день до 18:00"
        if key=="comfort221" and (not phaseCost() or comfort221): return "Сейчас не требуется"
        return ""

    def care221(key):
        global food,clock,gl_sleep,gl_last,missed221,nap221,comfort221,strain,fatigue12,bodymsg
        if reason221(key): return
        before=snap10()
        minutes=caretime221(key)
        clock+=minutes
        if key in dishes221:
            food-=1
            bodymsg=dishes221[key][0]+" · использована одна порция."
        elif key=="nap221":
            nap221=1
            missed221=max(0,missed221-20)
            fatigue12=clamp(fatigue12-8)
            bodymsg="Я немного поспала. До 20 минут недосыпа компенсировано."
        else:
            comfort221=min(3,phaseCost())
            strain=clamp(strain-5)
            bodymsg="Тихий отдых дома. Поправка за цикл уменьшилась на %d."%comfort221
        gl_tick(key,minutes,before)
        if key=="nap221":
            gl_sleep=clamp(gl_sleep+16)
            gl_last=min(stam_limit(),gl_last+12)

    def duration221(minutes):
        return "%d ч %02d мин"%divmod(minutes,60)

screen nutrition221():
    hbox:
        spacing 42
        vbox:
            xsize 520
            spacing 13
            text "Сегодня" size 23 bold True color "#91e3cc"
            text ("Вода %d / 100   ·   Сытость %d / 100"%(water,fullness)) size 19
            text ("Минут с водой ниже 25 · %d   /   с голодом · %d"%(thirst12,foodlow12)) size 16
            text ("Энергия еды %d / %d   ·   Белок %d / 2"%(energy221,6+bodyload//90,protein221)) size 18
            text ("Порций осталось · %d"%food) size 17 color "#efd2a8"
            for key221,title221 in (("snack221","Перекус · 10 мин · +30 сытости"),("protein221","Белковый ужин · 40 мин · +55 сытости")):
                textbutton title221 action Return(key221) sensitive (not reason221(key221)) text_size 17
                text (reason221(key221) or ("1 порция · 2 энергии" if key221=="snack221" else "1 порция · 3 энергии и 2 белка")) size 15 color "#adc6d0"
        vbox:
            xsize 550
            spacing 13
            text "Дневник питания" size 23 bold True color "#91e3cc"
            for d221,c221,n221,e221,p221 in meals221[:5]:
                text ("День %d · %02d:%02d   %s   +%d Э / +%d Б"%(d221,c221//60,c221%60,n221,e221,p221)) size 16
            if not meals221:
                text "Здесь появятся последние пять приёмов пищи." size 16
            text "Энергия и белок измеряются в игровых единицах. Нагрузка повышает расход энергии." xmaximum 515 size 17 color "#adc6d0"
            text "Для роста мышц нужны 60 минут силовых занятий, 2 единицы белка и восстановление от 65." xmaximum 515 size 17 color "#adc6d0"

screen recovery221(prior221):
    hbox:
        spacing 36
        vbox:
            xsize 518
            spacing 14
            text "Режим сна" size 23 bold True color "#91e3cc"
            text "Будильник на следующее утро" size 17
            hbox:
                spacing 12
                for hour221 in (6,8,10):
                    textbutton ("%02d:00"%hour221) action SetVariable("alarm221",hour221) selected (alarm221==hour221)
            text ("Накопленный недосып · "+duration221(missed221)) size 18
            text ("Мышечная усталость после нагрузок · %d / 100"%soreness221) size 17
            textbutton "Вздремнуть · 25 мин" action Return("nap221") sensitive (not reason221("nap221"))
            text (reason221("nap221") or "Один раз до 18:00 · +12 сил, усталость −8") size 16 color "#adc6d0"
            text "Игра учитывает до 10 часов сна. Если за ночь набралось меньше 8 часов, остаток переносится на следующий день." size 16 xmaximum 495 color "#adc6d0"
        vbox:
            xsize 560
            spacing 7
            text "Что повлияло на утро" size 23 bold True color "#91e3cc"
            if nights221:
                $ rec221=nights221[prior221]
                hbox:
                    spacing 12
                    textbutton "Новее" action SetScreenVariable("pg12",prior221-1) sensitive (prior221>0) text_size 16
                    textbutton "Раньше" action SetScreenVariable("pg12",prior221+1) sensitive (prior221+1<len(nights221)) text_size 16
                text ("После дня %d   ·   %s   ·   %d / 100"%(rec221[0],duration221(rec221[1]),rec221[3])) size 18 color "#efd2a8"
                text ("Еда %d / %d · Белок %d · Голод %d мин · Жажда %d мин"%(rec221[5],rec221[6],rec221[7],rec221[8],rec221[9])) size 15 color "#adc6d0"
                for cause221,amount221 in rec221[4]:
                    text ("%s   −%d"%(cause221,amount221)) size 16
                if not rec221[4]:
                    text "Восстановление без штрафов." size 16
                if rec221[3]==30:
                    text "Минимум восстановления в игре · 30." size 15
            else:
                text "После первой ночи здесь появятся причины потери сил. Хранятся последние 30 ночей." size 18 xmaximum 496
