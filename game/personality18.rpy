# v0.18. Reads completed events only. UI queries must remain side-effect free.
default outlook18 = 50
default week_moods18 = []
default confidence18 = 50
default burnout18 = 0
default lonely18 = 15
default boundaries18 = 50
default minutes18 = {}
default memory18 = []
default events18 = []
default preference18 = [0,0,0,0]
default choice18 = ""
default choice_day18 = 0
default settled18 = 0
default trait_days18 = [0,0,0]
define interests18 = ("Учёба","Движение","Общение","Тишина")
define groups18 = (("study","practice10","exam10","think"),("walk","run","dance","cheer12"),("talk","call10","date10","social","party","connect18","listen18"),("rest","pause10","reflect10","sit","quiet18"))
define decisions18 = {
    "quiet18": ("Оставить время для себя",30,"Отложила дела и дала себе передышку."),
    "connect18": ("Поговорить с близким человеком",30,"Рассказала, что меня тревожит. Мне стало легче."),
    "plan18": ("Разбить большую задачу на шаги",20,"Начну с малого. Сегодня хочу найти время на учёбу."),
    "move18": ("Выделить время на движение",15,"Запланировала прогулку или тренировку."),
    "limit18": ("Отказаться от лишней просьбы",15,"Я спокойно объяснила, что сегодня у меня другие планы."),
    "accept18": ("Взять на себя ещё одно дело",45,"Я помогла знакомой, хотя пришлось отложить свои дела."),
    "listen18": ("Выслушать, не обещая помощи",20,"Мы поговорили. Я оставила за собой право решить позже."),
}
define prompts18 = {
    "tired": ("Вечер без сил","После дел мне хочется тишины, но разговор с близким тоже мог бы помочь.","quiet18","connect18"),
    "alone": ("Слишком тихо","Ловлю себя на том, что весь день проверяю сообщения. Позвонить или выйти из дома?","connect18","move18"),
    "request": ("Ещё одна просьба","Знакомая просит выручить. Я ещё не знаю, хватит ли у меня времени.","limit18","listen18","accept18"),
    "free": ("Час для себя","В расписании появилось окно. Хочу разобраться в сложной теме или размяться?","plan18","move18"),
    "company": ("Свободный вечер","Хочется поговорить, но и побыть одной было бы приятно. Как провести полчаса?","connect18","quiet18"),
    "doubt": ("Снова попробовать","Вчера не всё получилось. Взяться за маленькую задачу или сначала отдохнуть?","plan18","quiet18"),
}
init python:
    def traits18(i):
        # Seven net repetitions shift behaviour one step. Preserve editor values.
        delta = (1 if trait_days18[i]>=7 else -1 if trait_days18[i]<=-7 else 0)
        return min(2,max(0,nature[i]+delta))

    def background18():
        return int((outlook18-50)/5) + int((confidence18-50)/10) - lonely18//20 - burnout18//15

    def attention18():
        return (traits18(2)-1)*3 + int((confidence18-50)/10) - burnout18//6

    def record18(label):
        events18.insert(0,(day,clock,label))
        del events18[20:]

    def social_memory18(key,person):
        global confidence18, boundaries18
        shifts = {"help":(3,0,"Сдержала обещание"),"miss":(-3,0,"Пропустила встречу"),
                  "cancel":(0,1,"Предупредила об отмене"),"sorry":(1,0,"Нашла слова для извинения")}
        if key not in shifts: return
        dc,db,label=shifts[key]
        if key=="miss": concern18(0,12,"Пропустила встречу",day-1)
        old=confidence18
        confidence18=clamp(confidence18+dc)
        boundaries18=clamp(boundaries18+db)
        record18("%s · %s · %s"%(people11[person][0],label,("уверенность %+d"%(confidence18-old) if dc else "обозначила границу")))

    def pressure18():
        return min(12,max(0,8-boundaries18//10)+(2 if confidence18<40 else 0))

    def category18(key):
        return next((i for i,group in enumerate(groups18) if key in group),-1)

    def tick18(key,mins):
        global strain, mood
        if mins<=0: return
        if key in ("work","desk","gig","speech","study","practice10","exam10","accept18"):
            minutes18["load"]=minutes18.get("load",0)+mins
        i=category18(key)
        if i>=0:
            k=interests18[i]
            first=not minutes18.get(k)
            minutes18[k]=minutes18.get(k,0)+mins
            if first and preference18[i]>=5:
                strain=clamp(strain-3)
                mood=clamp(mood+2)
                return "любимое занятие"
        return ""

    def dilemma18():
        if burnout18>=45 or strain>=65: return "tired"
        if lonely18>=40: return "alone"
        if confidence18<40: return "doubt"
        if boundaries18<40 or day%3==2: return "request"
        return "free" if day%3==1 else "company"

    def choices18():
        if choice_day18==day: return []
        return [(k,decisions18[k][0],decisions18[k][1],0,"") for k in prompts18[dilemma18()][2:]]

    def resolve18(key):
        global choice18,choice_day18,boundaries18,strain,confidence18
        choice18,choice_day18=key,day
        if key=="limit18":
            strain=clamp(strain+pressure18())
            boundaries18=clamp(boundaries18+3)
        elif key=="accept18":
            boundaries18=clamp(boundaries18-2)
            strain=clamp(strain+6+traits18(1))
            confidence18=clamp(confidence18+1)
        elif key=="listen18":
            boundaries18=clamp(boundaries18+1)
        elif key=="quiet18":
            strain=clamp(strain-8)
        record18(decisions18[key][0])
        return decisions18[key][2]

    def goal18():
        if choice_day18!=day: return ""
        if choice18 not in ("plan18","move18"): return decisions18[choice18][2]
        name=interests18[int(choice18=="move18")]
        return "Цель на сегодня · %s  %d / 30 мин. За выполнение +2 к уверенности."%(name,min(30,minutes18.get(name,0)))

    def night18():
        # Called after day advances, before the night's recovery and used10.clear().
        global outlook18,confidence18,lonely18,burnout18,settled18
        d=day-1
        if d<=settled18: return
        settled18=d
        old=(outlook18,confidence18,lonely18,burnout18)
        study,move,contact,quiet=[minutes18.get(k,0) for k in interests18]
        work=minutes18.get("load",0)
        social_need=3+2*traits18(0)
        lonely18=clamp(lonely18+(social_need if not contact else max(-16,social_need-3-contact//3)))
        strain_load=max(0,strain-45)//6
        overload=max(0,work-180)//30
        relief=min(8,(quiet+move)//20)
        burnout18=clamp(burnout18+min(18,overload+strain_load)-relief-(4 if work<180 else 1))
        goal=choice18 if choice_day18==d else ""
        done=(goal=="plan18" and study>=30) or (goal=="move18" and move>=30)
        success=any(k in used10 for k in ("work","gig","exam10","speech","practice10"))
        confidence18=clamp(confidence18+int(success and strain<80)+2*int(done)-int(strain>=85))
        week_moods18.append(mood)
        del week_moods18[:-7]
        outlook18=clamp(round((sum(week_moods18)+(7-len(week_moods18))*50)/7.0))
        for i,v in enumerate((study,move,contact,quiet)):
            preference18[i]=max(0,min(14,preference18[i]+(1 if v>=20 else -1)))
        signals=(1 if contact>=45 else -1 if not contact and quiet>=30 else 0,
                 1 if strain>=75 else -1 if strain<=30 and work>=120 else 0,
                 1 if done else -1 if goal in ("plan18","move18") else None)
        for i,v in enumerate(signals):
            if v is None: continue
            n=trait_days18[i]
            trait_days18[i]=min(14,max(-14,n+(v if v else (int(n<0)-int(n>0)))))
        delta=tuple(a-b for a,b in zip((outlook18,confidence18,lonely18,burnout18),old))
        reason=("цель выполнена" if done else "цель отложена" if goal in ("plan18","move18") else "без плана")
        memory18.insert(0,(d,work,contact,quiet+move,delta,reason))
        del memory18[14:]
        evening18(done,goal,work,contact)
        minutes18.clear()

    def tendencies18():
        # Show existing scores only. No stacking perks or changing source formulas.
        top=sorted(range(len(arch_names)),key=lambda i:-inclinations[i])
        return [i for i in top if inclinations[i]>=37500][:2]

    def tendency_line18(i):
        change=inclinations[i]-average9(i)
        return "%s  ·  %d очк.  ·  %+.1f к среднему"%(arch_names[i],archetype_score(i),change/2500.0)

screen personality18_panel():
    if mindpage==5:
        vbox:
            spacing 11
            text "Как я меняюсь" color "#91e3cc" size 23 bold True
            for title,val,hint,negative in (("Фон недели",outlook18,"Меняется вслед за настроением",False),("Уверенность",confidence18,"Растёт с выполненными планами и обещаниями",False),("Одиночество",lonely18,"Снижается после общения и звонков",True),("Выгорание",burnout18,"Растёт от перегрузок, снижается на отдыхе",True),("Личные границы",boundaries18,"Помогают спокойнее отказывать",False)):
                hbox:
                    spacing 12
                    text title size 16 xsize 155
                    bar value val range 100 xsize 120 ysize 7 yalign 0.5 left_bar Solid("#efa983" if negative else "#91e3cc") right_bar Solid("#354959")
                    text str(val) size 16 xsize 34
                    text hint size 15 color "#b1c6d6" xmaximum 420
            text ("Влияние на базовое настроение  %+d    ·    Сосредоточенность  %d%%"%(background18(),focus10())) size 17 color "#efd2a8"
            text "Предпочтения" size 19 bold True
            hbox:
                spacing 16
                for j,caption in enumerate(interests18):
                    text ("%s  %d/14"%(caption,preference18[j])) size 16 color ("#91e3cc" if preference18[j]>=5 else "#b1c6d6")
            text "20 минут в день дают очко, пропуск снимает одно. От 5 очков первое занятие за день даёт +2 к настроению и −3 к напряжению." xmaximum 760 size 15 color "#b1c6d6"
            text "Склонности по очкам архетипов" size 19 bold True
            if not tendencies18():
                text "Первая склонность проявится при 15 очках." size 16
            for idx18 in tendencies18():
                text tendency_line18(idx18) size 16 color arch_colors[idx18]
            text "После семи устойчивых повторений черта меняется на ступень и отмечается звёздочкой. Бонусы остаются у основного архетипа." size 15 xmaximum 755 color "#b1c6d6"
    elif mindpage==6:
        vbox:
            spacing 14
            if choice_day18==day:
                text "Моё решение" color "#91e3cc" size 23 bold True
                text decisions18[choice18][0] size 20
                if diary10 and diary10[0][2]==decisions18[choice18][0]:
                    text diary10[0][3] size 16 color "#b1c6d6"
                text goal18() size 18 xmaximum 745 color "#efd2a8"
                text "Завтра появится новый выбор." size 16 color "#b1c6d6"
            else:
                $ scenario18 = prompts18[dilemma18()]
                text scenario18[0] color "#91e3cc" size 23 bold True
                text scenario18[1] size 20 xmaximum 750
                text "Можно принять одно решение в день или пропустить его." color "#b1c6d6" size 16
                if "limit18" in scenario18:
                    text ("Отказ потребует усилий · напряжение +%d. Если согласиться, на свои дела останется меньше времени."%pressure18()) color "#efd2a8" size 16 xmaximum 745
                if "plan18" in scenario18 or "move18" in scenario18:
                    text "Для цели нужно 30 минут учёбы или движения за день. Уже потраченное время тоже учитывается." color "#efd2a8" size 16 xmaximum 745
    else:
        vbox:
            spacing 7
            text "Последние семь дней" color "#91e3cc" size 22 bold True
            if memory18:
                $ prev18=memory18[0][4]
                text ("За ночь   ·   фон %+d    ·    уверенность %+d    ·    одиночество %+d    ·    выгорание %+d"%prev18) size 16 color "#efd2a8"
            text "Нагрузка / общение / отдых и движение в минутах. Справа — изменения за ночь." size 15 color "#b1c6d6"
            if not memory18:
                text "Первый итог появится после сна." size 17
            for d,work18,contact18,rest18,delta18,why18 in memory18[:7]:
                text ("День %d    ·    %d / %d / %d мин    ·    одиночество %+d    ·    выгорание %+d    ·    %s"%(d,work18,contact18,rest18,delta18[2],delta18[3],why18)) size 15
            text "Что мне запомнилось" color "#91e3cc" size 19 bold True
            if not events18:
                text "Здесь останутся решения и важные встречи." size 16
            for d,t,caption18 in events18[:4]:
                text ("День %d   %02d:%02d    ·    %s"%(d,t//60,t%60,caption18)) size 16 xmaximum 750
