default nature = [1,1,1,1]
default belief = False
default strain = 20
default sleep_minutes10 = 0
default drift10 = 0
default pending10 = 0
default sober10 = 0
default scroll10 = 0
default faith10 = 60
default habits = [0,0,0,0]
default used10 = {}
default routine10 = []
default diary10 = []
default mindpage = 0
default alcohol10 = 0
default dates10 = 0
default close10 = 0
default lastclose = 0
default mindnote = "Я могу посмотреть, что на меня влияет, и выбрать, как провести время."
define features10 = (
    ("Общительность",("Люблю тишину","По ситуации","Тянусь к людям"),"Определяет, где легче восстановиться после нагрузки."),
    ("Чувствительность",("Спокойная","Умеренная","Впечатлительная"),"Меняет реакцию на работу, выступления и переживания."),
    ("Самоорганизация",("Спонтанная","Гибкая","Организованная"),"Влияет на усилия, которые нужны, чтобы удержать внимание."),
    ("Интерес к близости",("Редкий","Умеренный","Частый"),"Влияет на желание. Решение о близости всегда принимается отдельно."))
define mindtabs = ("Состояние","Привычки","Близость","Ценности","Дневник","Личность","Выбор дня","История","Желания","Страхи","Опыт")
define habitnames = ("Соцсети","Алкоголь")
define routines = (("study","Любовь к чтению"),("run","Любовь к бегу"),("talk","Привычка общаться"))
define psylabels = dict(smoke12="Перекур",coffee12="Кофе",break12="Пауза до утра",work="Смена",desk="Заказы",gig="Подработка",walk="Прогулка",rest="Отдых",sit="Передышка",speech="Выступление",study="Чтение",run="Пробежка",talk="Беседа",party="Вечеринка",wait="Ожидание",think="Упражнение",flirt="Флирт",practice10="Тренировка",exam10="Испытание",pause10="Перерыв",call10="Звонок",feed10="Соцсети",drink10="Бар",skip10="Без телефона",soft10="Без алкоголя",date10="Свидание",yes10="Близость",no10="Границы",pray10="Молитва",reflect10="Размышления",church10="Служба",sleep10="Сон",eat="Еда",lunch="Обед")
init python:
    def baseline10():
        return max(20,min(85,city_profiles[persona]["mood"]+effect9("disposition")+background18()))

    def stressors10():
        return [(n,v) for n,v in (("голод",fullness<25),("жажда",water<25),("усталость",gl_sleep<35 or gl_last<15),("боль",gl_pain>=30),("долг за жильё",due()>0)) if v]

    def count10(k):
        return sum(k in row for row in routine10[-6:])+int(used10.get(k,0)>0)

    def urge10(i):
        return urges12(i)

    def cost10(i):
        return effort12(i)

    def desire10():
        return clamp(18+18*nature[3]+(hormones12()[0]-50)//12+(mood-50)//3-strain//3-max(0,55-gl_sleep)//2+min(25,arousal9//6))

    def snap10():
        return (strain,mood,gl_will)

    def entry10(title,before,why):
        delta="   ".join("%s %+d"%(name,b-a) for name,a,b in zip(("Напряжение","Настроение","Решимость"),before,snap10()) if a!=b)
        diary10.insert(0,(day,clock,title,delta or "Без изменения показателей",why))
        del diary10[80:]

    def mindtick(key,mins,before):
        global strain,mood,gl_will,arousal9,faith10,alcohol10,drift10,pending10
        if mins<=0: return
        extra18=tick18(key,mins)
        action18(key)
        needs=stressors10()
        n=used10.get(key,0)
        used10[key]=n+1
        pressure,pending10=divmod(len(needs)*mins+pending10,30)
        load={"work":14,"desk":5,"gig":8,"speech":7,"exam10":6,"practice10":2,"study":3}.get(key,0)
        if load: pressure+=max(1,load*(3+traits18(1))//4)
        relief={"rest":12,"walk":10,"sit":6,"pause10":9,"call10":8,"talk":5,"run":6,"reflect10":5,"pray10":8 if belief else 2,"date10":4,"think":3}.get(key,0)
        if key in ("talk","call10","date10"): relief+=3*(traits18(0)-1)
        if key=="connect18": relief=5+3*traits18(0)
        if key in ("pause10","sit","rest"): relief+=3*(1-traits18(0))
        if key in ("study","run","talk") and count10(key)>=3: relief+=4
        if key=="pray10" and belief: relief+=faith10//25
        if key=="study" and profile_traits.get("academic",0)>0: relief+=3

        strain=clamp(strain+pressure-relief//(1+n))
        target=clamp(baseline10()-strain//4-3*len(needs))
        diff=target-mood
        drift10+=diff*min(mins,360)
        shift=int(drift10/360)
        drift10-=360*shift
        mood=clamp(mood+shift)
        if key in ("work","desk","gig","speech","study","exam10","practice10"):
            gl_will=max(0,gl_will-(max(0,strain-45)//12+len(needs))*max(1,mins//60))
        if key in ("pause10","call10","reflect10","pray10","walk"):
            gl_will=min(will_limit(),gl_will+max(0,relief//(1+n)))
        if key in ("flirt","date10"): arousal9=min(150,arousal9+desire10()//4)
        elif active9() not in (0,2): arousal9=max(0,arousal9-mins//10)
        alcohol10=max(0,alcohol10-mins)
        why=[extra18] if extra18 else []
        if load: why.append("нагрузка")
        if needs: why.extend(x[0] for x in needs)
        if relief: why.append("восстановление" if not n else "повторный отдых даёт меньше")
        if key in ("study","run","talk") and count10(key)>=3: why.append("знакомое занятие")
        if shift: why.append("возврат к фону")
        if key in psylabels or key in decisions18 or key=="reflect19" or before!=snap10():
            entry10(psylabels.get(key,key if key in places else "Время"),before,", ".join(why) or "состояние ровное")

    def night10(before=None):
        global strain,mood,gl_will,alcohol10,arousal9,faith10
        global sleep_minutes10,drift10,pending10,sober10,scroll10
        if before is None: before=snap10()
        night18()
        sleep_minutes10=drift10=pending10=0
        sober10=0 if "drink10" in used10 else sober10+1
        scroll10=0 if "feed10" in used10 else scroll10+1
        routine10.append(tuple(used10.keys()))
        del routine10[:-6]
        strain=clamp(strain-18+min(12,used10.get("drink10",0)*6)+(5 if due()>0 else 0))
        mood=clamp((2*mood+baseline10())//3+4-strain//10)
        gl_will=max(0,will_limit()-strain//5)
        alcohol10=0
        arousal9//=2
        if belief and not ("pray10" in used10 or "church10" in used10): faith10=max(0,faith10-4)
        overnight12()
        used10.clear()
        morning18="сон и восстановление"+(", остался долг" if due()>0 else "")
        if memory18 and memory18[0][5]!="без плана":
            morning18+=" · "+memory18[0][5]
        entry10("Утро",before,morning18)

    def mindrows():
        if mindpage==9: return help_rows18()
        if mindpage==6: return choices18()
        if mindpage==0:
            return [("pause10","Побыть в тишине",15,0,""),("call10","Позвонить близкому человеку",30,0,"")]
        if mindpage==1:
            return [("feed10","Полистать соцсети",30,0,""),("skip10","Отложить телефон",15,0,"Уже отложила" if used10.get("skip10") else ""),("drink10","Зайти в бар за бокалом вина",45,350,"После 18:00" if clock<1080 else "Без алкоголя до утра" if used10.get("soft10") else "На сегодня хватит" if used10.get("drink10",0)>=2 else ""),("soft10","Отказаться от алкоголя до утра",30,0,"После 18:00" if clock<1080 else "Уже решила" if used10.get("soft10") else "")]
        if mindpage==2:
            locked="Сначала свидание" if not used10.get("date10") else "Решение принято" if used10.get("yes10") or used10.get("no10") else ""
            return [("date10","Свидание · "+people11[target11()][0],60,0,dateblock11(target11())),("yes10","Мы оба хотим близости",60,0,locked or ("После алкоголя отложим" if alcohol10 else "")),("no10","Закончить встречу без близости",15,0,locked)]
        if mindpage==3:
            return [("reflect10","Обдумать важные для меня вещи",20,0,""),("pray10","Помолиться",10,0,"")]
        return []

    def mindlock(row):
        key,title,mins,price,why=row
        if key in hkeys12: return habitlock12(hkeys12.index(key))
        if key=="soft10" and stop12[1]: return "Пауза до утра"
        return why or ("Мало денег" if money<price else "Слишком поздно" if clock+mins>=1440 else "")

    def decide10(k):
        global clock,money,gl_will,gl_last,water,fullness,mood,strain,alcohol10,faith10,dates10,close10,lastclose,arousal9,note,mindnote,plan12,sober10,scroll10
        row=next((x for x in mindrows() if x[0]==k),None)
        if not row or mindlock(row): return
        _,title,mins,price,_=row
        if k=="date10":
            global socialpage
            socialpage=1
            socialact(target11(),"date")
            mindnote=socialnote
            return
        before=snap10()
        money-=price
        clock+=mins
        water=clamp(water-mins*4//30)
        fullness=clamp(fullness-mins*3//30)
        msg={"pause10":"Отключила уведомления. Наконец-то тихо.","call10":"Рассказала, как прошёл день. Меня выслушали.","reflect10":"Записала, что мне важно и на что я хочу потратить завтра время.","pray10":"Остановилась на несколько минут для молитвы."}.get(k,"")
        if k=="reflect19": msg=rethink18()
        if k in decisions18:
            msg=resolve18(k)
        if k=="call10":
            old=rel11[0]
            if touches11.get((0,"phone"))!=day:
                change11(0,1)
                touches11[0,"phone"]=day
                report11(0,"Звонок",msg,old)
        if k in ("feed10","drink10"):
            i=int(k=="drink10")
            consume12(i)
            mood=clamp(mood+max(0,5-habits[i]//15))
            if i:
                alcohol10+=180
                sober10=0
            else:
                scroll10=0
            msg="На время отвлеклась. Теперь в похожий момент захочется повторить."
        elif k in ("skip10","soft10"):
            i=int(k=="soft10")
            if i: stop12[i]=True
            cost=cost10(i)
            short=max(0,cost-gl_will)
            gl_will=max(0,gl_will-cost)
            strain=clamp(strain+short)
            habits[i]=max(0,habits[i]-int(not used10.get(k,0))*2)
            msg="Решила переключиться." + (" Было трудно, напряжение выросло." if short else "")

        elif k=="yes10":
            was_planned=plan12
            pregnancy12()
            close10+=1
            lastclose=day
            arousal9=0
            msg=bodymsg if was_planned else "Мы оба согласились на близость. Остальное останется между нами."
        elif k=="no10":
            plan12=False
            msg="Я сказала, что хочу закончить встречу. Мой выбор приняли спокойно."
        elif k=="pray10" and belief: faith10=clamp(faith10+10)
        gl_tick(k,mins,before)
        diary10[0]=(day,clock,title,diary10[0][3],msg)
        mindnote=note=msg

screen personality10():
    modal True
    zorder 104
    style_prefix "edit"
    key "game_menu" action Hide("personality10")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1080,655)
        vbox:
            spacing 15
            text "Характер героини" size 29 bold True
            for i,(name,choices,hint) in enumerate(features10):
                hbox:
                    text name size 19 xsize 285 yalign 0.5 color "#91e3cc"
                    for j,word in enumerate(choices):
                        textbutton word action SetVariable("nature",nature[:i]+[j]+nature[i+1:]) selected (nature[i]==j) text_size 17
                text hint size 17 color "#aec2d2"
                null height 3
            hbox:
                text "Вера" xsize 285 yalign 0.5 color "#91e3cc"
                textbutton "Не практикую" action SetVariable("belief",False) selected (not belief)
                textbutton "Для меня важна" action SetVariable("belief",True) selected belief
            text "Выбор независим от города и архетипа. В игре привычки развиваются отдельно." size 17
            textbutton "Сохранить характер" action Hide("personality10")

screen mind10():
    style_prefix "edit"
    default sheet = 0
    key "game_menu" action Return("back")
    add Solid("#0d1722")
    frame:
        pos (36,28)
        xysize (1208,664)
        vbox:
            spacing 14
            hbox:
                spacing 14
                text "Психология" bold True size 27 xsize 360
                text ("День %d   ·   %02d:%02d   ·   %d ₽"%(day,clock//60,clock%60,money)) size 20 xsize 603 yalign 0.5
                textbutton "К игре" action Return("back")
            hbox:
                spacing 10
                for j,label10 in enumerate(mindtabs):
                    textbutton label10 text_size 16 padding (8,7) action [SetVariable("mindpage",j),SetScreenVariable("sheet",0)] selected (mindpage==j)
            hbox:
                spacing 42
                vbox:
                    spacing 10
                    xsize 310
                    for name,v,cap in (("Настроение",mood,100),("Напряжение",strain,100),("Решимость",gl_will,will_limit()),("Бодрость",gl_sleep,100)):
                        fixed:
                            xysize (302,25)
                            text name size 18
                            text ("%d / %d"%(v,cap)) size 17 xalign 1.0
                        bar value v range cap xsize 302 ysize 6 left_bar Solid("#f1be89" if name=="Напряжение" else "#91e3cc") right_bar Solid("#354959")
                    null height 3
                    text "Мой характер" color "#91e3cc" bold True
                    for i,(name,choices,hint) in enumerate(features10):
                        $ effective18 = traits18(i) if i<3 else nature[i]
                        text (name+" · "+choices[effective18]+(" *" if effective18!=nature[i] else "")) size 16 xmaximum 306
                    text ("Что мешает — "+", ".join(x[0] for x in stressors10()) if stressors10() else "Базовые потребности в норме") size 16 color "#f1be89" xmaximum 302
                vbox:
                    xsize 790
                    spacing 11
                    if mindpage==0:
                        text ("Базовое настроение  ·  %d"%baseline10()) size 23 bold True color "#91e3cc"
                        text "По мере отдыха настроение возвращается к привычному уровню. Напряжение и неудовлетворённые потребности снижают его." size 18
                        text "Что вошло в привычку за семь дней" size 20 bold True
                        for k,caption in routines:
                            text ("%s    %d из 7    ·    %s"%(caption,count10(k),"помогает расслабиться" if count10(k)>=3 else "нужно три дня практики")) size 17
                        text ("Сосредоточенность   ·   %d%% опыта на занятиях до учёта усталости"%focus10()) size 17 color "#91e3cc"
                    elif mindpage==1:
                        text ("Дней без соцсетей — %d    ·    Без алкоголя — %d"%(scroll10,sober10)) size 20 bold True color "#91e3cc"
                        for j,label10 in enumerate(habitnames):
                            text ("%s    ·    привычка %d/100    ·    тяга %d/100    ·    усилие %d"%(label10,habits[j],urge10(j),cost10(j))) size 18
                        text "Привычки ослабевают в дни без повторения. Если решимости мало, отказ остаётся доступен, но требует больше усилий." size 17
                    elif mindpage==2:
                        text ("Встреча · "+people11[today11][0] if today11>=0 else "Желание и личные границы") size 23 bold True color "#91e3cc"
                        text ("Желание %d/100    ·    Возбуждение %d/150"%(desire10(),arousal9)) size 19
                        text ("Свидания %d    ·    Близость %d    ·    %s"%(dates10,close10,"Прошло дней %d"%(day-lastclose) if lastclose else "Опыта пока нет")) size 18
                        text ("Мы договорились попробовать завести ребёнка. Можно отменить это решение в разделе «Организм»." if plan12 else "Близость только по взаимному согласию. Планирование беременности выключено.") size 17
                    elif mindpage==3:
                        text "Личные ценности" size 23 bold True color "#91e3cc"
                        text ("Вера важна для меня   ·   %d/100"%faith10 if belief else "Я не придерживаюсь религиозной практики.") size 18
                        text "Если вера важна, молитва и службы помогают поддерживать эту связь. Службы доступны в разделе событий архетипов." size 18
                        textbutton ("Перестать практиковать" if belief else "Начать практиковать") action ToggleVariable("belief")
                    elif mindpage>=8:
                        use motives_panel18
                    elif mindpage>=5:
                        use personality18_panel
                    else:
                        hbox:
                            spacing 12
                            textbutton "Новее" action SetScreenVariable("sheet",sheet-1) sensitive sheet>0
                            text ("%d / %d"%(sheet+1,max(1,(len(diary10)+3)//4))) yalign 0.5
                            textbutton "Раньше" action SetScreenVariable("sheet",sheet+1) sensitive (sheet+1)*4<len(diary10)
                        if not diary10:
                            text "Здесь появятся записи о твоих решениях."
                        for dy,tm,ttl,diff,why in diary10[sheet*4:sheet*4+4]:
                            text ("День %d   %02d:%02d   ·   %s"%(dy,tm//60,tm%60,ttl)) size 18 bold True color "#91e3cc"
                            text diff size 16
                            text why size 15 color "#b1c6d6" xmaximum 780
                    for row in mindrows():
                        $ k,ttl,mins,price,_why=row
                        $ lock=mindlock(row)
                        button:
                            action Return(k)
                            sensitive (not lock)
                            xysize (775,45)
                            fixed:
                                xysize (742,26)
                                text ttl size 17 yalign 0.5
                                text (lock or ("%d мин"%mins+("   ·   %d ₽"%price if price else ""))) size 16 xalign 1.0 yalign 0.5 color "#f1be89"
                    if mindpage<4:
                        text (mindnote if diary10 and diary10[0][4]==mindnote else "Изменения после каждого решения можно посмотреть в дневнике.") size 16 color "#acc6d8" xmaximum 770

init python:
    def focus10():
        return max(50,min(100,100+attention18()-min(35,max(0,strain-45)//2+max(0,20-gl_will)//2+fatigue12//10+(10 if alcohol10 else 0))))

    def service10(key):
        global faith10
        used10["church10"]=1
        if belief: faith10=clamp(faith10+(40 if key=="vigil" else 60))
