# Academic state is independent of the retired attendance rewards.
# Week 1 starts on the first Monday on or after August 28 or January 28.
default u_epoch = day - (day-1)%7
default u_school = None
default u_prep = 0
default u_paid = False
default u_entry = 0
default u_major = ""
default u_term = 0
default u_start = 0
default u_status = "applicant"
default u_history = []
default u_grades = [0]*3
default u_work = [0]*3
default u_library = [0]*3
default u_exams = [False]*3
default u_visits = [0]*3
default u_last = [0]*3
default u_choices = {}
default u_signup = False
default u_msg = "Приёмная комиссия работает по будням с 08:00 до 17:00."
define u_names = {"edu":"Педагогика","med":"Сестринское дело"}
define u_titles = {"general":"Общая педагогика","method":"Методика преподавания","theory":"Теории обучения","psych":"Психология ученика","assess":"Оценивание","care":"Уход за пациентами","anatomy":"Анатомия и физиология","exam":"Обследование и лечение","pharm":"Фармакология"}
define u_programs = {
    "edu":(("general101","method101","theory101"),("general102","method102","psych101"),("general201","assess201","theory201"),("general202","theory202","psych201")),
    "med":(("care101","anatomy101","exam101"),("care102","anatomy102","exam102"),("care201","anatomy201","pharm101"),("care202","anatomy202","pharm102"))}
define u_extra = (("Информатика",0,("intel","compskl")),("Азия",0,("intel","prcptn","humint")),("Искусство",1,("agil","artskls")),("Психология",3,("intel","humint")),("Африка",3,("intel","prcptn","humint")))
define u_times = (540,660,795)
define u_exam_days = (108,113,115)
init python:
    def u_date(d=None):
        import datetime
        return datetime.date(2023,8,7)+datetime.timedelta(days=(day if d is None else d)-u_epoch)

    def u_begin(semester):
        import datetime
        now=u_date()
        month=8 if semester%2 else 1
        year=now.year
        while True:
            last=datetime.date(year,month,28)
            monday=last+datetime.timedelta(days=(-last.weekday())%7)
            if monday>=now or (semester==1 and now.month==8 and (now-monday).days<5):
                return u_epoch+(monday-u_date(u_epoch)).days
            year+=1

    def u_title(code):
        if isinstance(code,int):
            return u_extra[code][0]+(" 101" if u_term%2 else " 102")
        return u_titles[code[:-3]]+" "+code[-3:] if code else "—"

    def u_mark(n):
        return next(t for limit,t in ((10,"1"),(20,"2−"),(35,"2"),(40,"2+"),(50,"3−"),(65,"3"),(70,"3+"),(75,"4−"),(86,"4"),(90,"4+"),(92,"5−"),(97,"5"),(101,"5+")) if n<limit)

    def u_courses():
        return u_programs[u_major][u_term-1] if u_term else ()

    def u_weekday():
        return (day-1)%7

    def u_phase():
        if u_status!="active": return u_status
        offset=day-u_start
        return "wait" if offset<0 else "lesson" if offset<105 else "exam"

    def u_grid(w):
        if w>3 or not u_term: return (None,)*3
        a,b,c=u_courses()
        first,second,third=((a,a,a,b),(b,c,b,c),c) if u_major=="edu" else ((a,b,c,a),(b,a,a,b),b)
        return first[w],second[w],third if w==2 else u_choices.get(((u_term-1)//2,w))

    def u_required():
        return (u_phase()=="lesson" and u_weekday()<4) or (u_phase()=="exam" and day-u_start in u_exam_days)

    def u_advance():
        global u_status,u_msg
        if u_status!="active" or day<=u_start: return
        elapsed=day-u_start
        if elapsed<=105 and elapsed%7==0:
            # grades.calculate_grade: normal work + optional work, break-even 60.
            for i,n in enumerate((3,3,3) if u_major=="edu" else (4,4,1)):
                points=u_work[i]+u_library[i]
                change=5*points//60-5 if points<60 else 3*(points-60)//(60+30*n)
                u_grades[i]=min(100,u_grades[i]+change)
                u_work[i]=u_library[i]=0
        if elapsed>=119:
            missed=not all(u_exams)
            for i,done in enumerate(u_exams):
                if not done: u_grades[i]=0
            u_history.append(dict(zip(u_courses(),u_grades)))
            u_status="missed" if missed else "failed" if min(u_grades)<=40 else "limit" if u_term==4 else "passed"
            u_msg=u_head()
            renpy.store.note+=" "+u_msg

    def u_head():
        p=u_phase()
        if p=="lesson": return "Учебная неделя %d / 15"%((day-u_start)//7+1)
        if p=="exam": return "Сессия · неделя %d / 2"%((day-u_start)//7-14)
        if p=="wait": return "Начало занятий "+u_date(u_start).strftime("%d.%m")
        return {"applicant":"Приём с мая по август","failed":"Отчисление · не пройдена сессия","missed":"Отчисление · пропущен экзамен","passed":"Семестр сдан · нужна регистрация","limit":"Сданы 4 семестра · дальше в QSP нет расписания"}[p]

    def u_register(major):
        global u_major,u_term,u_status,u_start,u_grades,u_prep,u_paid,u_msg,u_signup
        u_major=major
        u_term+=1
        u_start=u_begin(u_term)
        u_signup=u_term==1 or (u_term==3 and major=="med")
        u_status="active"
        u_prep,u_paid=0,False
        u_grades=[]
        for i,k in enumerate(u_courses()):
            prior=[v for record in u_history for code,v in record.items() if code[:-3]==k[:-3]]
            u_grades.append(sum(prior)//(3*len(prior))+10 if prior else 35)
            u_exams[i]=False
            u_visits[i]=u_work[i]=u_library[i]=u_last[i]=0
        u_msg="Выбери факультативы до выхода из комиссии. Выбор действует два семестра." if u_signup else u_head()

    def u_options():
        # Both the UI and the dispatcher validate the current route.
        if place!="Кампус":
            return [("go","Поехать в кампус · %d мин"%trip24("Кампус"))] if clock+trip24("Кампус")<1440 else []
        p=u_phase()
        w=u_weekday()
        now=u_date()
        admin=w<5 and 480<=clock<1020
        rows=[]
        if admin and p=="applicant" and 5<=now.month<=8 and now.year<=2024 and years>=17:
            if u_school is None:
                rows.extend([("high","Аттестат · средний балл от 70"),("low","Аттестат · средний балл ниже 70")])
            elif u_school or u_entry==1:
                rows.extend((m,"Поступить · "+title+" · 30 мин") for m,title in u_names.items())
            elif not u_paid:
                if can_afford26(15000): rows.append(("pay","Подготовка · 15 000 ₽ · 10 мин"))
            elif now.month==8 and not u_entry:
                rows.extend([("prep","Подготовительное занятие · 60 мин"),("test","Вступительный экзамен · 60 мин")])
        if admin and p=="passed":
            rows.append(("next","Регистрация на следующий семестр · 30 мин"))
        if u_signup and p in ("wait","lesson"):
            for j,(title,wd,skills) in enumerate(u_extra):
                if ((u_term-1)//2,wd) not in u_choices and j not in u_choices.values():
                    rows.append(("e%d"%j,"Выбрать · "+title+" · "+weekdays[wd]))
        if p=="lesson":
            for j,course in enumerate(u_grid(w)):
                if course is None or u_last[j]==day or not (420,600,720)[j]<=clock<u_times[j]: continue
                if isinstance(course,int): rows.append(("elect","Посетить · "+u_title(course)))
                else:
                    rows.append(("attend","Присутствовать на паре"))
                    cost=u_attention()
                    if gl_will>=cost:
                        rows.extend([("listen","Слушать внимательно · %d решимости"%cost),("ask","Слушать и задать вопрос · %d решимости"%cost)])
        if p=="exam" and day-u_start in u_exam_days and 420<=clock<540:
            j=u_exam_days.index(day-u_start)
            if not u_exams[j]: rows.append(("exam","Сдать экзамен · 09:00–12:00"))
        if p in ("lesson","exam") and cp_open("library",clock) and clock+30<1440:
            for j in range(3):
                if (p=="lesson" and u_library[j]<120) or (p=="exam" and not u_exams[j] and (day-u_start,clock)<(u_exam_days[j],540)):
                    rows.append(("lib%d"%j,"Библиотека · предмет %d · 30 мин"%(j+1)))
        if p in ("lesson","exam") and clock<795:
            times=[x for x in (420,480,600,720) if x>clock]
            if times: rows.append(("wait","Ждать до %02d:00"%(times[0]//60)))
        return rows

    def u_attention():
        # QSP chore/self, normal difficulty, using the needs tracked by NewLife.
        academic=profile_traits.get("academic",0)
        if academic>=3: return 0
        def penalty(v):
            return 50 if v<5 else 25 if v<10 else 10 if v<20 else 5 if v<30 else 0
        load=gl_pain+sum(penalty(v) for v in (water,fullness,gl_sleep))
        load+=10 if gl_last<=0 else 5 if gl_last<stam_limit()//5 else 0
        load+=next(n for threshold,n in ((5,50),(10,25),(25,15),(40,10),(50,6),(60,3),(101,0)) if mood<threshold)
        if academic:
            cost=max(5,(10+load)//10)
            return cost//2 if academic==2 else cost
        if city_profiles[persona].get("grupTipe")==4:
            return max(7,((40+load)//10)*9//4)
        return max(6,((20+load)//10)*3//2)

    def u_points(value):
        lack=max(0,(48-gl_sleep)//2)
        scale=2 if lack>=20 else 5 if lack>=10 else 7 if lack>=5 else 9 if lack>=2 else 10
        factor=2 if gl_last<=0 else 3 if gl_last<stam_limit()//5 else 4
        return scale*factor*(50+value)//400

    def u_revision():
        if gl_sleep<5 or gl_pain>90 or alcohol10>=6: return 0
        penalty=20*int(gl_sleep<30)+20*int(mood<50)
        penalty+=40 if gl_pain>75 else 20 if gl_pain>60 else 0
        penalty+=20 if fullness<5 else 10 if fullness<20 else 0
        penalty+=40 if alcohol10>=4 else 20 if alcohol10>=2 else 0
        a,b=sorted((30,rating("intel")))
        return max(0,(renpy.random.randint(a,b)+10-penalty)//33)

    def u_credit():
        global class_day,uni_classes28
        if class_day!=day:
            class_day=day
            week_home["class"]+=1
        uni_classes28+=1

    def u_act(key):
        global u_school,u_msg,u_paid,u_prep,u_entry,gl_will,u_signup
        if key not in dict(u_options()): return
        if key not in ("e0","e1","e2","e3","e4"): u_signup=False
        if key=="go":
            act("Кампус")
            return
        if key in ("high","low"):
            u_school=key=="high"
            if not u_school: effort26(20,"admission")
            u_msg="Можно выбрать направление." if u_school else "Для вступительного экзамена нужны подготовительные курсы за 15 000 ₽."
        elif key in u_names or key=="next":
            effort26(30,"admission")
            u_register(u_major or key)
        elif key=="pay":
            if not spend_any26(15000): return
            u_paid=True
            effort26(10,"admission")
            u_msg="Курсы оплачены. Занятия и экзамен доступны в августе."
        elif key in ("prep","test"):
            effort26(60,"admission")
            gl_gain("intel",1)
            if key=="prep":
                u_prep+=1
                u_msg="Пройдено подготовительных занятий · %d"%u_prep
            else:
                score=rating("intel")+u_prep
                u_entry=1 if score>=80 else -1
                u_msg=("Отлично" if score>=100 else "Экзамен сдан" if score>=80 else "Экзамен не сдан")+" · %d"%score
        elif key=="wait":
            effort26(next(x for x in (420,480,600,720) if x>clock)-clock,"wait")
        elif key=="exam":
            i=u_exam_days.index(day-u_start)
            u_exams[i]=True
            u_credit()
            effort26(725-clock,"uniexam")
            u_msg="Экзамен написан. Итоговый балл · %d."%u_grades[i]
        elif key.startswith("lib"):
            i=int(key[-1])
            if u_phase()=="lesson":
                before=u_library[i]
                u_library[i]=min(120,before+u_points(min(100,rating("intel")+10)))
                u_msg="Библиотека · +%d к работе за неделю."%(u_library[i]-before)
            else:
                before=u_grades[i]
                u_grades[i]=min(100,max(0,before+u_revision()))
                u_msg="Подготовка к экзамену · изменение балла %+d."%(u_grades[i]-before)
            effort26(30,"library")
        elif key in ("attend","listen","ask","elect"):
            j=0 if clock<540 else 1 if clock<660 else 2
            course=u_grid(u_weekday())[j]
            u_last[j]=day
            u_credit()
            if isinstance(course,int):
                for skill in u_extra[course][2]: gl_gain(skill,renpy.random.randint(0,1))
                u_msg="Факультатив · "+u_title(course)
            else:
                i=u_courses().index(course)
                u_visits[i]+=1
                points=10
                gl_gain("intel",renpy.random.randint(0,1))
                if key!="attend":
                    gl_will-=u_attention()
                    points+=u_points(rating("intel"))
                    gl_gain("intel",renpy.random.randint(0,1))
                    if key=="ask":
                        points+=u_points(rating("chrsm" if i==0 or u_major=="med" else "intel"))
                        gl_gain("chrsm",renpy.random.randint(1,2))
                u_work[i]+=points
                u_msg=cp_staff[u_major][i]+" · "+u_title(course)+" · +%d за неделю."%points
            effort26(u_times[j]+90-clock,"lecture")
            if renpy.random.randint(1,20)==1 and renpy.random.randint(1,7)==2:
                u_msg+=" Весь коридор заполнили воздушными шарами."
        else:
            index=int(key[1:])
            name,wd,_=u_extra[index]
            u_choices[((u_term-1)//2,wd)]=index
            u_msg="Факультатив на два семестра · "+name

label university27:
    call screen uni_panel27
    if _return == "exit":
        $ u_signup=False
        jump daily
    if _return=="campus28":
        $ u_signup=False
        $ cp_room="square"
        $ cp_message=""
        jump campus28
    $ u_act(_return)
    jump university27

screen uni_panel27():
    style_prefix "edit"
    key "game_menu" action Return("exit")
    add Solid("#0d1722")
    hbox:
        pos (42,28)
        spacing 26
        text "Университет" size 30 bold True
        text ("%s   %s   %02d:%02d     ·     %s     ·     %d ₽"%(weekdays[u_weekday()],u_date().strftime("%d.%m"),clock//60,clock%60,place,funds26())) size 20 yalign 0.5
    if place=="Кампус":
        textbutton "Кампус" action Return("campus28") pos (916,24)
    textbutton "К игре" action Return("exit") pos (1095,24)
    frame:
        pos (36,86)
        xysize (725,564)
        padding (22,20)
        vbox:
            spacing 10
            text (u_names.get(u_major,"Приёмная комиссия")+("   /   Семестр %d"%u_term if u_term else "")) size 24 bold True color "#91e3cc"
            text u_head() size 18 color "#efc388"
            if not u_term:
                text "Два направления" size 20 bold True
                text "Педагогика · общая педагогика, методика преподавания, теории обучения." size 18 xmaximum 652
                text "Сестринское дело · уход за пациентами, анатомия и физиология, обследование и лечение." size 18 xmaximum 652
                text "С аттестатом от 70 баллов можно поступить сразу. При меньшем балле нужны курсы за 15 000 ₽ и вступительный экзамен в августе." size 18 xmaximum 652
                text ("Интеллект %d   +   занятий %d   =   %d   /   нужно 80"%(rating("intel"),u_prep,rating("intel")+u_prep)) size 18 color "#91e3cc"
                if u_school is None:
                    text "В NewLife нет школьного журнала. Укажи результат аттестата один раз при подаче документов." size 16 xmaximum 650
                elif u_entry<0:
                    text "Экзамен не сдан. Повторная попытка сейчас недоступна." size 16
                elif u_school is False and not u_paid:
                    text "Оплата курсов доступна при наличии 15 000 ₽ на руках и счёте." size 16
                elif u_paid and not u_entry:
                    text "Курсы оплачены. Занятия и экзамен доступны в августе." size 16
                text "Администрация · пн–пт, 08:00–17:00. Приём в первые два года игры." size 16 xmaximum 660
            else:
                text "Пары    /    09:00–10:30      11:00–12:30      13:15–14:45" size 17
                for wd27 in range(4):
                    fixed:
                        xysize (672,36)
                        text weekdays[wd27] size 16 bold True color ("#91e3cc" if wd27==u_weekday() else "#f0d7b3")
                        for n27,unit27 in enumerate(u_grid(wd27)):
                            text u_title(unit27) xpos (38+212*n27) xmaximum 201 size 15
                text "Зачётная книжка" size 20 bold True color "#91e3cc"
                fixed:
                    xysize (678,16)
                    for x27,header27 in ((0,"Предмет"),(269,"Пары"),(331,"Неделя"),(432,"Балл"),(528,"Экзамен")):
                        text header27 xpos x27 size 14 color "#a8c8d6"
                for ix27,course27 in enumerate(u_courses()):
                    fixed:
                        xysize (678,20)
                        text ("%d. %s"%(ix27+1,u_title(course27))) size 14 xmaximum 265
                        text str(u_visits[ix27]) size 15 xpos 269
                        text ("%d + %d"%(u_work[ix27],u_library[ix27])) size 15 xpos 331
                        text ("%d (%s)"%(u_grades[ix27],u_mark(u_grades[ix27]))) size 15 xpos 432
                        text ("Написан" if u_exams[ix27] else u_date(u_start+u_exam_days[ix27]).strftime("%d.%m")+" 09:00") size 15 xpos 528 color "#efc388"
                text "Вход на пары с 07:00, 10:00 и 12:00 до начала. На экзамен приходи до 09:00. Для перевода нужны все три экзамена и больше 40 баллов по каждому предмету." size 16 xmaximum 660
                text ("Решимость %d   ·   Силы %d   ·   Бодрость %d"%(gl_will,gl_last,gl_sleep)) size 16
    frame:
        pos (778,86)
        xysize (464,564)
        padding (18,18)
        vbox:
            spacing 12
            text "Сейчас" size 22 color "#91e3cc" bold True
            $ actions27=u_options()
            hbox:
                viewport id "uniActions27":
                    xysize (404,465)
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 7
                        if not actions27:
                            text "Сейчас действий нет. Проверь расписание и время работы комиссии." xmaximum 390 size 17
                        for key27,caption27 in actions27:
                            textbutton caption27 action Return(key27) xsize 399 padding (10,9) text_size 17
                vbar value YScrollValue("uniActions27") xsize 10 ysize 465 unscrollable "hide" base_bar Solid("#354959") thumb Solid("#91e3cc")
    text u_msg pos (40,665) xmaximum 1190 size 17 color "#efd2a8"
