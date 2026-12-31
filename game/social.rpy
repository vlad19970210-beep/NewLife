# Московские контакты. name, age, role, place, circle, hours, interest, errand, reward skill, style, first line
define family11 = (
    ("Сергей",46,"семья · отчим","Квартира",0,7,23,"работа и дом","Спросить, как смена","persuas",1,"Я дома после шести. Если что-то сломается — зови, не жди."),
    ("Артём",15,"семья · брат, сын мамы и отчима","Квартира",0,15,22,"школа","Спросить про уроки","intel",0,"Контрольную написал. Не идеально, но сам."),
    ("Миша",7,"семья · брат, сын мамы и отчима","Квартира",0,13,21,"рисунки","Найти синий карандаш","artskls",0,"Смотри, это наша квартира. Вот моё окно."),
    ("Алина",20,"семья · старшая сестра","Квартира",0,8,23,"общая комната","Разобрать общую полку","intel",2,"Твоя половина стола снова на моей. Я подвинула."))
define people11 = (
    ("Мама",44,"семья · мама","Квартира",0,7,23,"семья","Накрыть к ужину","cleaning",0,"Чайник уже стоит. К ужину, надеюсь, соберёмся все."),
    ("Саша",25,"давний друг, звукорежиссёр","ВДНХ",3,11,21,"концерты","Записать звуки фонтанов","musicprod",4,"Я всё-таки нашёл ту песню из нашей переписки. Хочешь послушать?"),
    ("Лера",23,"соседка, иллюстратор","Квартира",0,8,22,"книги и рисунок","Собрать полку для книг","hndiwrk",2,"Можешь брать с полки что угодно. Только оставляй закладки на месте."),
    ("Тимур",27,"старший бариста","Кафе",1,9,17,"кофе","Подготовить стойку к открытию","servng",1,"Я думал, навсегда запомню первый заказ. Сейчас помню только разбитую чашку."),
    ("Ника",26,"тренер","Парк",2,8,19,"бег","Разметить дорожку у пруда","run",2,"Сегодня без рекордов. Хочу просто добежать до моста до дождя."),
    ("Илья",28,"уличный фотограф","Арбат",3,12,21,"уличные портреты","Отобрать кадры для выставки","photoskl",4,"Смотри, как свет отражается в витрине. Тут можно снять целую историю."),
    ("Мира",24,"организатор турниров","Коворкинг",2,10,20,"шахматы","Расставить шахматные доски","chess",3,"Мне нужен ещё один человек на турнир. Даже если не играешь, приходи смотреть."),
    ("Костя",30,"владелец цветочной лавки","Магазин",1,9,20,"витрины и цветы","Оформить витрину с цветами","artskls",1,"Весь день собираю букеты для других. Дома у меня один кактус."))+extra24+family11
define circles11 = ("Дом и семья","Работа","Спорт и игры","Творчество")
define colors11 = ("#f7cf9f","#96d8cb","#a7c7ff","#d3b3ff")
default rel11 = [70,50,0,0,0,0,0,0]+[0]*len(extra24)+[75,70,65,70]
default met11 = [True,True,False,False,False,False,False,False]+[False]*len(extra24)+[True,True,True,True]
default rep11 = [0]*4
default fame11 = 0
default touches11 = {}
default journal11 = []
default promises11 = {}
default fights11 = []
default helped11 = [0]*(8+len(extra24)+len(family11))
default dates11 = [0]*(8+len(extra24)+len(family11))
default partner11 = -1
default today11 = -1
default selected11 = 2
default socialpage = 0
default socialnote = "Я могу познакомиться с людьми в разных районах Москвы. У каждого своё расписание."
default last11 = [0]*(8+len(extra24)+len(family11))

init python:
    def kin11(i):
        return 0<=i<len(people11) and str(people11[i][2]).startswith("семья")

    def kin_pad():
        for arr,fill in ((rel11,0),(met11,False),(helped11,0),(dates11,0),(last11,0)):
            arr.extend([fill]*max(0,len(people11)-len(arr)))
        for i in range(len(people11)):
            if not kin11(i): continue
            met11[i]=True
            if rel11[i]<40: rel11[i]=65
    config.after_load_callbacks.append(kin_pad)

    kin_day = {
        "Мама": ((420,540,"kitchen"),(540,1020,"hall"),(1020,1170,"kitchen"),(1170,1260,"living"),(1260,1350,"parents")),
        "Сергей": ((440,520,"kitchen"),(1080,1170,"kitchen"),(1170,1260,"living"),(1260,1380,"parents")),
        "Артём": ((900,1110,"boys"),(1110,1170,"kitchen"),(1170,1320,"boys")),
        "Миша": ((450,510,"kitchen"),(780,840,"kitchen"),(840,1110,"boys"),(1110,1160,"kitchen"),(1160,1260,"living")),
        "Алина": ((460,530,"mine"),(960,1140,"mine"),(1140,1200,"kitchen"),(1200,1260,"living"),(1260,1410,"mine"))}

    kin_day_weekend = {
        "Мама": ((480,630,"kitchen"),(630,900,"living"),(900,1170,"kitchen"),(1170,1290,"living"),(1290,1380,"parents")),
        "Сергей": ((510,630,"kitchen"),(630,960,"living"),(960,1140,"hall"),(1140,1290,"living"),(1290,1380,"parents")),
        "Артём": ((540,720,"boys"),(720,960,"living"),(960,1140,"boys"),(1140,1230,"kitchen"),(1230,1350,"boys")),
        "Миша": ((510,630,"kitchen"),(630,900,"living"),(900,1110,"boys"),(1110,1200,"kitchen"),(1200,1290,"living")),
        "Алина": ((540,690,"mine"),(690,900,"kitchen"),(900,1140,"living"),(1140,1260,"living"),(1260,1410,"mine"))}

    def kin_present(room):
        sched = kin_day if weekday18() else kin_day_weekend
        found=[]
        for i,person in enumerate(people11):
            if not kin11(i): continue
            nm = person[0]
            if nm == "Алина" and home_now_abs() < home_alina_private_until:
                if room == "living":
                    found.append(i)
                continue
            for start,end,where in sched.get(nm,()):
                if where==room and start<=clock<end:
                    found.append(i)
                    break
        return found

    def kin_activity(name, room):
        return {
            ("Мама","kitchen"): "готовит у плиты",
            ("Мама","hall"): "разбирает домашние дела",
            ("Мама","living"): "отдыхает с книгой",
            ("Мама","parents"): "отдыхает",
            ("Сергей","kitchen"): "пьёт чай",
            ("Сергей","living"): "смотрит новости",
            ("Сергей","hall"): "возится с инструментами",
            ("Сергей","parents"): "отдыхает после смены",
            ("Артём","boys"): "сидит за уроками и играми",
            ("Артём","living"): "залипает в телевизор",
            ("Артём","kitchen"): "перекусывает",
            ("Миша","boys"): "рисует и собирает конструктор",
            ("Миша","living"): "играет на ковре",
            ("Миша","kitchen"): "пьёт какао",
            ("Алина","mine"): "разбирает конспекты",
            ("Алина","living"): "слушает музыку",
            ("Алина","kitchen"): "пьёт кофе",
        }.get((name, room), "")

    def kin_blurb(room):
        who = kin_present(room)
        if not who:
            return "Сейчас никого"
        parts = []
        for i in who:
            nm = people11[i][0]
            act_s = kin_activity(nm, room)
            parts.append("%s (%s)" % (nm, act_s) if act_s and len(who) == 1 else nm)
        return "Сейчас здесь: " + ", ".join(parts)

    def kin_line(name):
        idx = home_kin_idx(name)
        r = rel11[idx] if idx >= 0 else 65
        if r >= 80:
            base_line = {
                "Мама": "Мама тепло улыбается, наливает мне чай и расспрашивает, как дела на парах.",
                "Сергей": "Сергей кивает с уважением: «Видно, что стараешься. Если что-то нужно по дому — говори».",
                "Артём": "Артём с порога делится мемами и спрашивает совета по школьному проекту.",
                "Миша": "Миша радостно бежит навстречу и протягивает рисунок, который нарисовал специально для меня.",
                "Алина": "Алина делится новостями с факультета и предлагает вечером спокойно поболтать.",
            }[name]
        elif r >= 55:
            base_line = {
                "Мама": "Мама наливает чай и спрашивает, поела ли я.",
                "Сергей": "Отчим спрашивает, как прошёл день, и предлагает помочь, если что-то сломалось.",
                "Артём": "Артём ворчит про контрольную и всё-таки показывает смешное видео.",
                "Миша": "Миша показывает рисунок школы и просит найти синий карандаш.",
                "Алина": "Алина двигает мои учебники со своей половины стола и сразу возвращает их на место.",
            }[name]
        else:
            base_line = {
                "Мама": "Мама говорит сдержанно и напоминает не забывать про учёбу и дом.",
                "Сергей": "Сергей отвечает коротко и просит соблюдать порядок и время возвращения домой.",
                "Артём": "Артём бурчит что-то себе под нос и снова уткнулся в телефон.",
                "Миша": "Миша тихо рисует в углу и только кивает в ответ.",
                "Алина": "Алина просит не шуметь — ей нужно закончить конспект.",
            }[name]
        react = home_family_style_reaction(name)
        return (base_line + " " + react).strip()

    def rank11(i):
        if not met11[i]: return "Не знакомы"
        if kin11(i): return "Семья"
        if i==partner11: return "В отношениях"
        n=rel11[i]
        return "Особая близость" if n>=90 else "Близкая дружба" if n>=70 else "Дружба" if n>=50 else "Знакомство" if n>=20 else "Прохлада"

    def change11(i,kind):
        # Girl Life npc_relationship.modify, positive and negative integer truncation.
        amount=renpy.random.randint(2*abs(kind)-1,2*abs(kind))
        if kind>1: gl_gain("humint",renpy.random.randint(kind-2,kind-1))
        value=amount+amount*rating("humint")//100 if kind>0 else -amount+amount*rating("humint")//200
        rel11[i]=clamp(rel11[i]+value)

    def report11(i,action,detail,old):
        global socialnote,note
        delta=rel11[i]-old
        title=people11[i][0]+"   ·   "+action+("   %+d"%delta if delta else "")
        socialnote=detail
        note=people11[i][0]+" — "+detail
        journal11.insert(0,(day,clock,title,detail))
        del journal11[80:]

    def circle11(c,value,public=0):
        global fame11
        rep11[c]=max(-100,min(100,rep11[c]+value))
        fame11=clamp(fame11+public)

    def together11(i):
        p=people11[i]
        return place==p[3] and p[5]*60<=clock<p[6]*60

    def open11(i):
        p=people11[i]
        return "Нужно прийти — "+p[3] if place!=p[3] else ("С %02d до %02d"%(p[5],p[6]) if not together11(i) else "")

    def target11():
        if partner11>=0 and not kin11(partner11): return partner11
        if selected11>0 and not kin11(selected11) and met11[selected11] and rel11[selected11]>=50: return selected11
        return 1

    def dateblock11(i):
        if i in couples24: return "Уже в паре"
        if not met11[i]: return "Нет знакомства"
        if kin11(i): return "Это семья"
        if people11[i][1]<18: return "Слишком молод"
        if partner11 not in (-1,i): return "Уже в отношениях"
        if i in fights11: return "Сначала помириться"
        if rel11[i]<50: return "Нужна дружба"
        if used10.get("date10"): return "Сегодня уже было свидание"
        if clock+75>=1440: return "Слишком поздно"
        return ""

    def socialrows(i):
        p=people11[i]
        local=open11(i)
        if not met11[i]: return [("meet","Познакомиться",15,local)]
        if kin11(i):
            return [("family","Поговорить по-семейному",20,"" if place=="Квартира" else "Они дома, в квартире родителей")]
        if socialpage==7: return reply_rows23(i)
        if socialpage==6: return romance_rows22(i)
        if socialpage==1:
            if partner11==i:
                rows=[("date","Предложить свидание",60,dateblock11(i))]
                if jealousy21.get(i,0): rows.append(("repair21","Обсудить ревность",25,""))
                return rows+[("end","Завершить отношения",15,"")]
            return [("date","Предложить свидание",60,dateblock11(i)),("pair","Обсудить отношения",30,"Уже в отношениях" if partner11>=0 or i in couples24 else "Сначала помириться" if i in fights11 else "Дружба 70 и два свидания" if rel11[i]<70 or dates11[i]<2 else "")]
        rows=[("chat","Поговорить лично",30,local),("text","Написать сообщение",10,""),("support","Попросить поддержки",20,"Сначала помириться" if i in fights11 else "Нужна дружба" if rel11[i]<50 else "")]
        if i in promises11:
            due11=promises11[i]
            rows.extend([("help",p[8],45,local or ("Завтра" if day<due11 else "Не хватит времени" if clock+45>p[6]*60 else "")),("cancel","Предупредить об отмене",5,"")])
        elif i in fights11: rows.append(("sorry","Извиниться за срыв встречи",15,""))
        else: rows.append(("pledge","Пообещать помочь завтра",5,"Уже помогла" if touches11.get((i,"help"))==day else ""))
        if not kin11(i) and rel11[i]>=50: rows.append(("invite","Вместе в компании",60,local or ("Сначала помириться" if i in fights11 else "Нужна репутация 10" if rep11[p[4]]<10 else "")))
        return rows

    def locked11(i,row):
        key,title,mins,why=row
        if why: return why
        if key=="text" and phone_reason36("sms"): return phone_reason36("sms")
        if key=="pledge" and touches11.get((i,"cancel"))==day: return "Планы уже отменены"
        if key in ("meet","chat","invite") and clock+mins>people11[i][6]*60: return "Не хватит времени"
        if touches11.get((i,key))==day: return "Сегодня уже было"
        if clock+mins>=1440: return "Слишком поздно"
        return ""

    def socialact(i,key):
        global clock,water,fullness,strain,mood,partner11,dates10,today11,socialnote,gl_will,selected11
        row=next((x for x in socialrows(i) if x[0]==key),None)
        if not row or locked11(i,row): return
        if key=="text" and not charge36("sms",people11[i][0]): return
        selected11=i
        _,title,mins,_=row
        p=people11[i]
        c=p[4]
        before=snap10()
        old=rel11[i]
        clock+=mins
        water=clamp(water-mins*4//30)
        fullness=clamp(fullness-mins*3//30)
        last11[i]=day
        touches11[i,key]=day
        topic="social"
        if key in ("kiss22","tell22","mend22","heal22"):
            detail=choice22(i,key)
            topic=key
        elif key=="meet":
            met11[i]=True
            rel11[i]=20
            detail=p[11]
            if look[6]==p[10] or (p[10]==4 and wardrobe9[0] in (3,4)) or (p[10]==1 and wardrobe9[0]==1):
                change11(i,1)
                detail+=" У нас похожий стиль."
            if fame11>=20:
                change11(i,1)
                detail+=" Меня узнали."
            if rep11[c]>=10:
                change11(i,1)
                detail+=" Обо мне уже хорошо отзывались."
            elif rep11[c]<0:
                change11(i,-1)
                detail+=" Пока ко мне относятся настороженно."
        elif key=="chat":
            topic="talk"
            change11(i,2)
            detail="Нашлась общая тема — "+p[7]+"."
            if rating(p[9])>=40:
                change11(i,1)
                detail+=" Есть чему научиться друг у друга."
            if active9()==6 and archetype_tier(6)>=3:
                change11(i,1)
                detail+=" Твоя уверенность производит сильное впечатление."
            if active9() in (3,7) and archetype_tier()>=3:
                circle11(c,1,2)
            dcheck=location_dresscode_check(place)
            detail += dress_rep171(c, dcheck)
            if dcheck["status"]!="ok":
                detail+=" "+dcheck["reaction"]
        elif key=="text":
            change11(i,1)
            detail=("Мама прислала фотографию нашего старого двора.","Саша прислал короткую запись с репетиции. На фоне слышно, как идёт дождь.","Лера оставила мне на кухне книгу с запиской.","Тимур объяснил, как отличить два сорта кофе по запаху.","Ника прислала маршрут в обход раскопанной дорожки.","Илья нашёл старый снимок того же переулка, где мы встретились.","Мира прислала шахматную задачу. Говорит, её можно решить за два хода.","Костя прислал фото первого бутона на своём кактусе.")[i] if i<8 else greetings23[i]
        elif key in ("support","family"):
            topic="call10"
            change11(i,1)
            detail="Меня выслушали. Стало легче разобраться, что делать дальше."
        elif key=="pledge":
            promises11[i]=day+1
            detail="Договорились на завтра. "+p[3]+", с %02d до %02d. Нужно 45 минут."%(p[5],p[6])
        elif key=="help":
            promises11.pop(i)
            helped11[i]+=1
            change11(i,3)
            circle11(c,6,1)
            gl_gain(p[9],20)
            detail="Сдержала слово. Репутация в кругу «%s» +6. Практика — %s."%(circles11[c],gl_names[p[9]])
        elif key=="cancel":
            promises11.pop(i)
            detail="Предупредила заранее. Успели поменять планы без обиды."
        elif key=="sorry":
            fights11.remove(i)
            change11(i,1)
            detail="Я признала, что подвела человека. Чтобы вернуть доверие, нужно время."
        elif key=="invite":
            change11(i,2)
            topic="talk"
            circle11(c,2,3)
            detail="Меня представили друзьям. Известность +3."
            group=group24(i)
            if group:
                for friend in group: change11(friend,1)
                detail+=" С нами "+", ".join(people11[j][0] for j in group)+"."
                log24(p[0]+" · "+detail)
        elif key=="date":
            today11=i
            dates10+=1
            bond22[i]=attachment22(i)
            dates11[i]+=1
            topic="date10"
            change11(i,2)
            detail="Свидание состоялось. Завершение встречи можно выбрать в разделе «Психология» → «Близость»."
            detail+=date21(i)
        elif key=="repair21":
            detail=resolve21(i)
        elif key=="pair":
            partner11=i
            detail="Мы оба хотим быть вместе. Договорились встречаться только друг с другом."
        elif key=="end":
            end_pair23(i)
            detail="Мы решили расстаться. Можно продолжать общаться по-дружески."
        elif key in ("reply23","intro23","talk23"):
            detail=reply23(i,key)
            topic="talk"
        if key!="end":
            shared22(i,key)
            update23(i,key)
        social_memory18(key,i)
        gl_tick(topic,mins,before)
        report11(i,title,detail,old)

    def rollover11():
        global strain,today11
        today11=-1
        for i,d in list(promises11.items()):
            if d>=day: continue
            del promises11[i]
            old=rel11[i]
            change11(i,-3)
            circle11(people11[i][4],-6)
            if i not in fights11: fights11.append(i)
            strain=clamp(strain+5)
            update23(i,"miss")
            social_memory18("miss",i)
            report11(i,"Пропущена встреча","Я не пришла и не предупредила. Репутация −6. Можно извиниться.",old)

    def dress_rep171(c, check):
        # Only an actual interaction counts. Never mutate state from previews.
        delta = check["rep_mod"]
        if not delta or dress_days171.get(c)==day: return ""
        dress_days171[c] = day
        before = rep11[c]
        circle11(c, delta)
        return " Дресс-код · %s %+d." % (circles11[c], rep11[c]-before)

    def public11(key):
        global note
        if key in ("work","desk","gig","party","run"):
            loc={"work":"cafe","desk":"office","party":"club","run":"Парк"}.get(key,place)
            c=2 if loc=="Парк" else 3 if loc in ("club","Арбат","ВДНХ") else 1
            note += dress_rep171(c,location_dresscode_check(loc))
        if key=="work": circle11(1,2)
        elif key=="gig": circle11(2 if place=="Парк" else 3 if place in ("Арбат","ВДНХ") else 1,3,2)
        elif key=="speech" and used10.get("speech")==1: circle11(3,1,1)

screen social11():
    style_prefix "edit"
    key "game_menu" action Return("back")
    default sheet = 0
    default book24 = selected11//7
    default only_here28 = False
    add Solid("#0d1722")
    $ i=selected11
    $ p=people11[i]
    $ accent=colors11[p[4]]
    frame:
        pos (36,25)
        xysize (1208,670)
        vbox:
            spacing 14
            hbox:
                spacing 22
                text "Мои люди" size 27 bold True xsize 255
                text ("День %d   ·   %02d:%02d   ·   %s"%(day,clock//60,clock%60,place)) size 19 xsize 500 yalign 0.5
                textbutton ("Почта"+(" · %d"%pending23() if pending23() else "")) action [SetVariable("socialpage",7),SetScreenVariable("sheet",0)] selected (socialpage==7) text_color "#91e3cc"
                textbutton ("Вдвоём" + (" •" if offer27>0 else "")) action SetVariable("socialpage",8) selected (socialpage==8)
                textbutton "К игре" action Return("back")
            hbox:
                spacing 9
                for idx,word in enumerate(("Контакты","Отношения","Круги общения","Договорённости","История","Влечение","Чувства")):
                    textbutton word action [SetVariable("selected11",target11() if idx in (5,6) and (kin11(i) or not met11[i]) else i),SetVariable("socialpage",idx),SetScreenVariable("sheet",0)] selected (socialpage==idx)
            if socialpage<2:
                hbox:
                    spacing 30
                    vbox:
                        spacing 6
                        xsize 330
                        $ _vis_people28 = [idx for idx in range(len(people11)) if (not only_here28 or people11[idx][3]==place)]
                        $ _max_pg28 = max(0, (len(_vis_people28)-1)//7)
                        $ _cur_pg28 = min(book24, _max_pg28)
                        hbox:
                            spacing 8
                            textbutton "Назад" action SetScreenVariable("book24",_cur_pg28-1) sensitive _cur_pg28>0 text_size 14
                            text ("%d/%d"%(_cur_pg28+1,_max_pg28+1)) yalign 0.5 size 15
                            textbutton "Далее" action SetScreenVariable("book24",_cur_pg28+1) sensitive _cur_pg28<_max_pg28 text_size 14
                            textbutton ("Рядом" if only_here28 else "Все") action [ToggleScreenVariable("only_here28"), SetScreenVariable("book24", 0)] selected only_here28 text_size 14
                        if not _vis_people28:
                            text "В этой локации контактов нет." size 15 color "#b5cad6"
                        for j in _vis_people28[_cur_pg28*7:_cur_pg28*7+7]:
                            $ person=people11[j]
                            button:
                                xysize (318,55)
                                action SetVariable("selected11",j)
                                selected (j==selected11)
                                vbox:
                                    text (person[0]+("   •   Встреча" if j in promises11 else "   •   Обиделись" if j in fights11 else "")) size 17 color colors11[person[4]] bold True
                                    text (rank11(j)+" · "+person[3]) size 13
                    vbox:
                        spacing 7
                        xsize 800
                        text ("%s, %d   ·   %s"%(p[0],p[1],p[2])) color accent size 23 bold True
                        hbox:
                            spacing 14
                            text ("%s   ·   %02d:00 – %02d:00   ·   %s"%(p[3],p[5],p[6],circles11[p[4]])) size 17 yalign 0.5
                            if p[3]!=place:
                                $ _npc_trip = trip24(p[3])
                                textbutton ("Поехать сюда · %d мин"%_npc_trip) action Return(("goto_npc",p[3])) sensitive (clock+_npc_trip<1440 and not open_date20()) text_size 15 padding (10,4) text_color "#91e3cc"
                        text ("%s   ·   %d / 100    ·    Помощь %d    ·    Свидания %d"%(rank11(i),rel11[i],helped11[i],dates11[i])) size 17
                        bar value rel11[i] range 100 xsize 780 ysize 6 left_bar Solid(accent) right_bar Solid("#354959")
                        fixed:
                            xysize (790,69)
                            text (socialnote if journal11 and journal11[0][2].startswith(p[0]+" ") else (p[11] if met11[i] else "Для знакомства нужно встретиться лично. Место и время указаны выше.")) size 17 yalign 0.5 xmaximum 780
                        if socialpage==1 and relation24(i):
                            text relation24(i) size 16 color "#efd2a8"
                        $ _ev_thresh28 = next_npc_story28(i)
                        if _ev_thresh28 is not None:
                            $ _ev_title28 = NPC_STORIES28[(i, _ev_thresh28)][0]
                            $ _ev_why28 = ("Сначала заверши свидание" if open_date20() else "" if together11(i) else "Встреться: %s (%02d–%02d)"%(p[3],p[5],p[6]))
                            button:
                                xysize (785,42)
                                action Show("npc_story28", npc_i=i, thresh=_ev_thresh28)
                                sensitive (not _ev_why28)
                                fixed:
                                    xysize (752,24)
                                    text ("★  Личное событие · " + _ev_title28) size 17 yalign 0.5 color "#ffe08a" bold True
                                    text (_ev_why28 or "30 мин") size 15 xalign 1.0 yalign 0.5 color "#ffe08a"
                        for row in socialrows(i):
                            $ why=locked11(i,row)
                            button:
                                xysize (785,42)
                                action Return(row[0])
                                sensitive (not why)
                                fixed:
                                    xysize (752,24)
                                    text row[1] size 17 yalign 0.5
                                    text (why or "%d мин"%row[2]) size 16 xalign 1.0 yalign 0.5 color "#f7cf9f"
                        if socialpage==1 and i>0 and met11[i]:
                            text ("Интерес %d   ·   Ревность %d   ·   Подробнее во вкладке «Влечение»"%(interest21(i),jealousy21.get(i,0))) size 16 color "#91e3cc"
                        if socialpage==1 and today11==i and not used10.get("yes10") and not used10.get("no10"):
                            textbutton "Завершить встречу" action Return("mind")
            elif socialpage==8:
                use household27
            elif socialpage==7:
                use mail23(sheet)
            elif socialpage==6:
                use feelings22(sheet)
            elif socialpage==5:
                use chemistry_panel21
            elif socialpage==2:
                text ("Известность в Москве   ·   %d / 100"%fame11) color "#91e3cc" size 22
                text "С 20 очков меня узнают при знакомстве. Репутация в каждом кругу меняется отдельно." size 18
                for c,group in enumerate(circles11):
                    text ("%s    %+d    ·    %s"%(group,rep11[c],", ".join(x[0] for j,x in enumerate(people11) if x[4]==c and met11[j]) or "Пока нет знакомых")) size 21 bold True color colors11[c]
                    bar value (rep11[c]+100) range 200 xsize 1090 ysize 6 left_bar Solid(colors11[c]) right_bar Solid("#354959")
                text "Смена в кафе, заказы, выступления и выполненные обещания влияют на репутацию. От +10 друзья могут представить меня своей компании." size 18 xmaximum 1080
            elif socialpage==3:
                text "Кому я обещала помочь" size 24 bold True
                if not promises11:
                    text "Планы свободны. Договориться о встрече можно в карточке знакомого."
                for j,deadline in sorted(promises11.items(),key=lambda x:x[1]):
                    $ who=people11[j]
                    textbutton ("День %d   ·   %s   ·   %s   ·   %s   ·   %02d:00 – %02d:00"%(deadline,who[0],who[8],who[3],who[5],who[6])) action [SetVariable("selected11",j),SetVariable("socialpage",0)] text_size 17
                text "Заложи 45 минут до конца встречи. Если не успеваешь, предупреди человека до конца дня." size 17 color "#f7cf9f"
            else:
                hbox:
                    spacing 12
                    textbutton "Новее" action SetScreenVariable("sheet",sheet-1) sensitive sheet>0
                    text ("%d / %d"%(sheet+1,max(1,(len(journal11)+3)//4))) yalign 0.5
                    textbutton "Раньше" action SetScreenVariable("sheet",sheet+1) sensitive (sheet+1)*4<len(journal11)
                if not journal11:
                    text "Здесь появятся первые знакомства и встречи."
                for dy,tm,ttl,description in journal11[sheet*4:sheet*4+4]:
                    text ("День %d   %02d:%02d   ·   %s"%(dy,tm//60,tm%60,ttl)) size 18 color "#91e3cc" bold True
                    text description size 17 xmaximum 1090
