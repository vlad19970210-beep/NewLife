default bodytab = 0
default choice12 = 0
default phases12 = [28,14,5]
default cycle12 = 7
default fatigue12 = 0
default bodyload = 0
default strength12 = 0
default recovery12 = 100
default foodlow12 = 0
default thirst12 = 0
default intake12 = 0
default trend12 = []
default mass12 = 0.0
default muscle12 = 0.0
default plan12 = False
default expecting12 = 0
default co12 = -1
default birth12 = -100
default kids12 = []
default tries12 = []
default story12 = []
default streaks12 = [0,0,0,0]
default best12 = [0,0,0,0]
default stop12 = [False]*4
default paused12 = [0]*4
default cues12 = [0]*4
default coffee12 = 0
default cigs12 = 0
default assist12 = -1
default bodymsg = "В сводке видны сегодняшние нагрузки. После сна можно сравнить изменения по дням."
define bioTabs = ("Самочувствие","Цикл","Семья","Привычки","По дням","Питание","Сон","Быт","Здоровье","18+")
define habit12 = ("Соцсети","Алкоголь","Никотин","Кофеин")
define hkeys12 = ("feed10","drink10","smoke12","coffee12")
define htitle12 = ("Полистать соцсети","Бокал вина в баре","Перекур","Выпить кофе")
define hcost12 = (0,350,25,120)
define htime12 = (30,45,10,15)
define hlimit12 = (8,2,6,3)
define phaseNames = ("Менструация","Фолликулярная фаза","Овуляторная фаза","Лютеиновая фаза","Беременность","Восстановление")
define baseMass = (62,55,65,75,52)
define baseFat = (25,21,20,32,23)
define baseLean = (35,35,41,31,34)

init python:
    def bioPhase():
        if expecting12: return 4
        if day-birth12<42: return 5
        if cycle12<=phases12[2]: return 0
        if cycle12<phases12[1]: return 1
        if cycle12==phases12[1]: return 2
        return 3

    def hormones12():
        p=bioPhase()
        if p==1: return (30+50*(cycle12-phases12[2])//max(1,phases12[1]-phases12[2]),15)
        if p==3:
            delta=abs(cycle12-(phases12[1]+phases12[0])//2)
            return (max(20,60-5*delta),max(15,85-10*delta))
        return {0:(20,12),2:(90,20),4:(85,92),5:(22,17)}[p]

    def phaseCost():
        if expecting12: return 5 if expecting12<90 else 3 if expecting12<180 else 9
        if bioPhase()==5: return max(0,12-(day-birth12)//3)
        return (5 if cycle12<=2 else 2) if bioPhase()==0 else 3 if cycle12>phases12[0]-3 else 0

    def startWeight():
        return baseMass[look[1]]*(int(traits[0][1][look[0]].split()[0])/168.0)**2 + rating("stren_plus")*.12

    def weight12():
        return startWeight()+mass12+muscle12+max(0,expecting12-60)*0.05

    def fat12():
        return 100*(startWeight()*baseFat[look[1]]/100+mass12)/(startWeight()+mass12+muscle12)

    def muscleKg():
        return startWeight()*baseLean[look[1]]/100+muscle12

    def bioevent(msg):
        global bodymsg
        bodymsg=msg
        story12.insert(0,(day,msg))
        del story12[30:]

    def pregnancy12():
        global plan12,pending25
        if not plan12 or today11!=partner11 or not planok25() or day in tries12: return
        plan12=False
        tries12.append(day)
        pending25=(day,partner11,renpy.random.randrange(6 if abs(cycle12-phases12[1])<=2 else 24)==0)
        bioevent("Результат пока неизвестен. С дня %d доступен игровой тест."%(day+7))

    def transition12():
        global expecting12,co12,birth12,cycle12,phases12,plan12
        plan12=False
        if pending25 and day-pending25[0]>=14:
            reveal25()
            if expecting12: return
        if expecting12:
            expecting12+=1
            if expecting12>=267:
                kids12.append((day,co12))
                birth12=day
                co12=-1
                expecting12=0
                cycle12=1
                bioevent("Ребёнок родился. Начался период восстановления.")
            elif expecting12 in (90,180):
                bioevent("Начался "+("второй" if expecting12==90 else "третий")+" этап беременности.")
        elif day-birth12==42:
            cycle12=1
            bioevent("Период восстановления завершён. Начался новый цикл.")
        elif day-birth12>42:
            if pending25 and cycle12>=phases12[0]:
                if not any(t=="Задержка цикла. Проверь результат в разделе «18+»." and d>=pending25[0] for d,t in story12):
                    bioevent("Задержка цикла. Проверь результат в разделе «18+».")
                return
            cycle12+=1
            if cycle12>phases12[0]:
                length=renpy.random.randint(26,32)
                phases12=[length,length-renpy.random.randint(13,15),renpy.random.randint(4,6)]
                cycle12=1
                bioevent("Начался новый цикл.")

    def support12():
        return assist12>=0 and assist12 not in fights11 and rel11[assist12]>=50

    def urges12(i):
        if not habits[i] or paused12[i]>0: return 0
        e=habits[i]//2+strain//4+(8 if gl_sleep<35 else 0)
        if clock>=1080 and i in (0,1): e+=12
        if i==3 and clock<660: e+=10
        if i==2 and strain>50: e+=10
        if (cues12[i]==1 and strain>=55) or (cues12[i]==2 and gl_sleep<35) or (cues12[i]==3 and clock>=1080): e+=6
        if support12(): e-=10
        return clamp(e)

    def effort12(i):
        return max(1,3+urges12(i)//8+(2-nature[2])*2-rating("sprt")//15) if urges12(i)>0 else 0

    def habitlock12(i):
        if stop12[i]: return "Пауза до утра"
        if i==1 and used10.get("soft10"): return "Без алкоголя до утра"
        if i==1 and clock<1080: return "С 18:00"
        if expecting12 and i in (1,2): return "Недоступно в этой главе"
        if clock+htime12[i]>=1440: return "Слишком поздно"
        if money<hcost12[i]: return "Не хватает денег"
        if used10.get(hkeys12[i],0)>=hlimit12[i]: return "На сегодня хватит"
        return ""

    def consume12(i):
        global coffee12,cigs12
        habits[i]=clamp(habits[i]+(5,8,7,4)[i]+profile_traits.get("addictive_personality",0)+2*int(strain>=55))
        streaks12[i]=0
        paused12[i]=htime12[i]+(40,100,45,90)[i]
        cues12[i]=1 if strain>=55 else 2 if gl_sleep<35 else 3 if clock>=1080 else 4
        if i==2: cigs12+=1
        if i==3: coffee12=180

    def biotick(k,mins):
        global bodyload,strength12,foodlow12,thirst12,coffee12,intake12,fatigue12,gl_last
        if mins<=0: return
        coffee12=max(0,coffee12-mins)
        for i in range(4): paused12[i]=max(0,paused12[i]-mins)
        welltick25(k,mins)
        needs221(k,mins)
        if physical221(k):
            bodyload+=mins
            if k in ("practice10","exam10") and gl_pick in ("stren","stren_plus","butt_tr","wrstlng"): strength12+=mins
            fatigue12=clamp(fatigue12+mins//5+soreness221*mins//600)
        elif k in ("walk","work","gig"):
            bodyload+=mins//3
            fatigue12=clamp(fatigue12+mins//15)
        elif k in ("rest","sit","pause10"):
            fatigue12=clamp(fatigue12-mins//3)
        if k in ("run","work","gig","practice10","exam10") and fatigue12>60:
            gl_last=max(0,gl_last-(fatigue12-60)//3)

    def overnight12():
        global bodyload,strength12,intake12,foodlow12,thirst12,fatigue12,coffee12,cigs12,assist12
        global recovery12,gl_last,gl_sleep,gl_will,strain,mass12,muscle12,bodymsg
        deficit=min(25,(foodlow12+thirst12)//45+8*int(fullness<25)+8*int(water<25))
        withdrawal=0
        for i,key in enumerate(hkeys12):
            if key not in used10:
                streaks12[i]+=1
                best12[i]=max(best12[i],streaks12[i])
                if habits[i]>=40 and streaks12[i]<=3: withdrawal+=habits[i]//20
                habits[i]=max(0,habits[i]-(4 if i<2 else 3)-int(support12()))
            else: streaks12[i]=0
            stop12[i]=False
            paused12[i]=0
        strain=clamp(strain+withdrawal)
        penalty=nightcost221(deficit,withdrawal)
        recovery12=max(30,100-penalty)
        fatigue12=clamp(fatigue12-recovery12//2)
        gl_sleep=recovery12
        gl_last=stam_limit()*max(20,recovery12-fatigue12//3)//100
        gl_will=max(0,gl_will-penalty//5)
        trend12.insert(0,(day-1,bodyload,intake12,recovery12,withdrawal,weight12(),tuple(used10.get(k,0) for k in hkeys12)))
        del trend12[30:]
        bodymsg="За ночь восстановление составило %d из 100."%recovery12+(" Тяга усилила напряжение на %d."%withdrawal if withdrawal else "")
        bodyload=strength12=intake12=foodlow12=thirst12=coffee12=cigs12=0
        assist12=-1
        wellnight25()
        transition12()

    def bodyact(k):
        global bodymsg,clock,money,water,fullness,gl_will,strain,mindpage,plan12,assist12,gl_sleep,bodyload,gl_last
        if k.startswith("w25"):
            care25(k)
            return
        if k in ("snack221","protein221","nap221","comfort221"):
            care221(k)
            return
        i=choice12
        if k=="plan":
            if not plan12 and (not planok25() or partner11 in fights11 or used10.get("yes10") or used10.get("no10")): return
            plan12=not plan12
            bodymsg="Решение принято на одну встречу до конца дня." if plan12 else "Планирование выключено."
            return
        before12=snap10()
        if k=="friend":
            if not met11[selected11] or rel11[selected11]<50 or selected11 in fights11 or clock+15>=1440 or support12(): return
            assist12=selected11
            bodymsg=people11[assist12][0]+" на связи. До утра тяга будет слабее."
            mins=15
        elif k=="use":
            if habitlock12(i): return
            if i<2:
                oldpage=mindpage
                mindpage=1
                decide10(hkeys12[i])
                mindpage=oldpage
                bodymsg=mindnote
                return
            mins=htime12[i]
            money-=hcost12[i]
            consume12(i)
            if i==3:
                gl_sleep=clamp(gl_sleep+max(1,10-habits[i]//10))
                bodymsg="Сделала перерыв на кофе. Если эффект сохранится до сна, восстановление будет слабее."
            else:
                bodymsg="Перекур закончен. Привычка закрепилась, завтра останется меньше сил."
        elif k=="pause":
            if stop12[i] or clock+15>=1440: return
            mins=15
            cost=effort12(i)
            strain=clamp(strain+max(0,cost-gl_will))
            gl_will=max(0,gl_will-cost)
            stop12[i]=True
            bodymsg="Сегодня обойдусь без этого. Решение действует до утра."
        elif k=="rest":
            if clock+30>=1440: return
            mins=30
            gl_last=min(stam_limit(),gl_last+10)
            bodymsg="Полчаса отдыха помогли снизить физическую усталость."
        else: return
        clock+=mins
        actionkey="sit" if k=="rest" else "call10" if k=="friend" else hkeys12[i] if k=="use" else "break12"
        gl_tick(actionkey,mins,before12)
        if k in ("use","pause","friend"): diary10[0]=(day,clock,psylabels[actionkey],diary10[0][3],bodymsg)
        if k=="friend": report11(assist12,"Поддержка",bodymsg,rel11[assist12])

screen body12():
    style_prefix "edit"
    key "game_menu" action Return("back")
    default pg12 = 0
    add Solid("#0d1722")
    frame:
        pos (36,24)
        xysize (1208,672)
        vbox:
            spacing 14
            hbox:
                spacing 28
                text "Организм" size 27 bold True
                text ("День %d   ·   %02d:%02d   ·   %d ₽"%(day,clock//60,clock%60,money)) size 20 yalign 0.5
                textbutton "Люди" action Return("people")
                textbutton "К игре" action Return("back")
            hbox:
                spacing 10
                for j,word in enumerate(bioTabs):
                    textbutton word action [SetVariable("bodytab",j),SetScreenVariable("pg12",0)] selected (j==bodytab) text_size 16 padding (9,6)
            if bodytab==0:
                hbox:
                    spacing 60
                    vbox:
                        spacing 13
                        xsize 485
                        text "Сейчас" color "#91e3cc" size 23 bold True
                        for name,val in (("Физическая усталость",fatigue12),("Бодрость",gl_sleep),("Напряжение",strain),("Восстановление за ночь",recovery12)):
                            text ("%s    %d / 100"%(name,val)) size 18
                            bar value val range 100 xsize 475 ysize 7 left_bar Solid("#f7cf9f" if name in ("Напряжение","Физическая усталость") else "#91e3cc") right_bar Solid("#354959")
                        text ("Опыт на занятиях до поправки на сон   ·   %d%%"%focus10()) size 17
                        textbutton "Передохнуть 30 минут" action Return("rest") sensitive (clock+30<1440)
                    vbox:
                        spacing 14
                        xsize 570
                        text "Изменения тела" color "#91e3cc" size 23 bold True
                        text ("Вес %.1f кг   ·   Жир %.1f%%   ·   Мышцы %.1f кг"%(weight12(),fat12(),muscleKg())) size 18
                        text ("Нагрузка за день   ·   %d усл. мин"%bodyload) size 18
                        text ("Силовая тренировка   ·   %d мин"%strength12) size 18
                        text ("Приёмов пищи   ·   %d"%intake12) size 18
                        text ("Опьянение   ·   "+("активно" if alcohol10 else "нет")+"     Кофеин   ·   "+("активен" if coffee12 else "нет")) size 18
                        text "Высокая усталость увеличивает расход сил. Вечерний кофе, алкоголь, курение и длительная нехватка еды или воды мешают восстановлению в игре." size 17 color "#b1c6d6"
            elif bodytab>=7:
                use wellness25
            elif bodytab==5:
                use nutrition221
            elif bodytab==6:
                use recovery221(pg12)
            elif bodytab==1:
                text phaseNames[bioPhase()] size 25 bold True color "#91e3cc"
                if bioPhase()<4:
                    text ("День цикла %d из %d"%(cycle12,phases12[0])) size 19
                    hbox:
                        spacing 5
                        for j in range(1,phases12[0]+1):
                            vbox:
                                spacing 5
                                add Solid("#f3eee6" if j==cycle12 else ("#e690a3" if j<=phases12[2] else "#91e3cc" if j<phases12[1] else "#f7cf9f" if j==phases12[1] else "#ad9ad5")) xysize (29,28)
                                text str(j) size 14
                    text "Белый — сегодня. Розовый — менструация, зелёный — рост фолликула, жёлтый — овуляция, сиреневый — лютеиновая фаза." size 17 xmaximum 1070
                else:
                    text "Во время этой главы обычный календарь приостановлен."
                for label12,v12 in zip(("Эстроген","Прогестерон"),hormones12()):
                    text ("%s    ·    игровой индекс %d"%(label12,v12)) size 18
                    bar value v12 range 100 xsize 780 ysize 6 left_bar Solid("#91e3cc") right_bar Solid("#354959")
                text ("Поправка к ночному восстановлению   −%d"%max(0,phaseCost()-comfort221)) size 18
                if phaseCost():
                    textbutton ("Отдых уже учтён" if comfort221 else "Тихий отдых дома · 20 минут") action Return("comfort221") sensitive (not reason221("comfort221")) text_size 16
                text "Это условный календарь персонажа. Он не подходит для прогнозов реального цикла или планирования беременности." size 16 color "#f7cf9f"
            elif bodytab==2:
                text ("Партнёр   ·   "+(people11[partner11][0] if partner11>=0 else "сначала обсудите отношения в разделе «Люди»")) color "#91e3cc" size 22 bold True
                if expecting12:
                    text ("Беременность   ·   день %d из 266   ·   второй родитель — %s"%(expecting12,people11[co12][0])) size 19
                    bar value expecting12 range 266 xsize 900 ysize 7 left_bar Solid("#91e3cc") right_bar Solid("#354959")
                elif pending25:
                    text ("Результат ожидается. С дня %d доступен тест в разделе «18+»."%(pending25[0]+7)) size 18
                elif bioPhase()==5:
                    text ("Восстановление после рождения   ·   день %d из 42"%(day-birth12+1))
                else:
                    text "По умолчанию беременность выключена. При планировании одна встреча проходит без защиты, с риском ИППП. В день приёма таблетки попытка недоступна. Её можно отменить до взаимного решения о близости." size 18 xmaximum 1070
                    textbutton ("Отменить планирование" if plan12 else "Мы оба хотим попробовать завести ребёнка") action Return("plan") sensitive (plan12 or (planok25() and partner11 not in fights11 and not used10.get("yes10") and not used10.get("no10")))
                    textbutton "Перейти к свиданию" action Return("dating") sensitive (partner11>0)
                text ("Детей   ·   %d"%len(kids12)) size 18
                if kids12:
                    text ("Последнее рождение — день %d. Второй родитель — %s."%(kids12[-1][0],people11[kids12[-1][1]][0])) size 17
                for when,what in story12[:3]:
                    text ("День %d   ·   %s"%(when,what)) size 16 color "#b1c6d6" xmaximum 1090
            elif bodytab==3:
                $ a=choice12
                hbox:
                    spacing 12
                    for j,word in enumerate(habit12):
                        textbutton word action SetVariable("choice12",j) selected (j==a)
                text ("Привычка %d / 100     ·     Тяга %d / 100     ·     Усилие для паузы %d"%(habits[a],urges12(a),effort12(a))) size 19 color "#91e3cc"
                bar value habits[a] range 100 xsize 1050 ysize 6 left_bar Solid("#91e3cc") right_bar Solid("#354959")
                text ("Сегодня %d    ·    Дней подряд без повторения %d    ·    Лучший результат %d"%(used10.get(hkeys12[a],0),streaks12[a],best12[a])) size 17
                text ("В прошлый раз   ·   "+("ещё не было","сильное напряжение","усталость","вечер","обычный день")[cues12[a]]) size 17
                $ locked=habitlock12(a)
                hbox:
                    spacing 12
                    textbutton (htitle12[a]+"   ·   %d мин   ·   %d ₽"%(htime12[a],hcost12[a])) action Return("use") sensitive (not locked)
                    textbutton "Пауза до утра   ·   15 мин" action Return("pause") sensitive (not stop12[a] and clock+15<1440)
                text (locked or "При отказе нехватка решимости компенсируется напряжением.") size 16 color "#f7cf9f"
                textbutton ("Поддержка · "+people11[assist12][0] if support12() else "Попросить поддержки · "+people11[selected11][0]+" · 15 мин") sensitive (not support12() and met11[selected11] and rel11[selected11]>=50 and selected11 not in fights11 and clock+15<1440) action Return("friend")
                text "Выбери друга или родственника в «Людях». При отношениях от 50 он может поддержать тебя до утра." size 16
            else:
                hbox:
                    spacing 16
                    textbutton "Новее" action SetScreenVariable("pg12",pg12-1) sensitive (pg12>0)
                    textbutton "Раньше" action SetScreenVariable("pg12",pg12+1) sensitive ((pg12+1)*7<len(trend12))
                fixed:
                    xysize (1110,26)
                    for heading,x12 in zip(("День","Нагрузка","Еда","Восстановление","Тяга утром","Вес","Соцсети / алкоголь / никотин / кофе"),(0,82,209,279,461,606,701)):
                        text heading xpos x12 size 17 color "#91e3cc"
                if not trend12:
                    text "Первая запись появится после сна."
                for dy,load,meals,rec,stress,w,reps in trend12[pg12*7:pg12*7+7]:
                    fixed:
                        xysize (1110,22)
                        for value,x12 in zip((str(dy),"%d мин"%load,str(meals),"%d%%"%rec,"+%d"%stress,"%.1f"%w,"  /  ".join(str(x) for x in reps)),(0,82,209,279,461,606,701)):
                            text value xpos x12 size 18
                text "Тяга утром показывает, сколько напряжения добавила пауза в закрепившихся привычках. Нагрузка измеряется в условных минутах." size 16 xmaximum 1080
            if bodytab not in (1,2,6) or (bodytab==2 and plan12):
                text bodymsg color "#b1c6d6" size 17 xmaximum 1080
