# Contract careers are independent of café shifts and the origin gig.
# workplace, start window, lead, colleague, skill, wages, ranks, question, answers, preferred answer
define jobs26 = (
    ("Бизнес-центр",9,14,15,16,"persuas",(1700,2400,3300),("Ассистент","Координатор","Менеджер проектов"),
     "До презентации час. В отчёте расходятся две суммы. Что сделаешь?",
     ("Сверю исходные данные и предупрежу команду.","Оставлю прошлую версию без пояснения.","Перенесу встречу, не обсудив это с коллегами."),0),
    ("Павильон звука",11,15,10,11,"musicprod",(1550,2250,3400),("Стажёр студии","Звукооператор","Звукорежиссёр"),
     "Гость уже в студии. В наушниках слышен фон. С чего начнёшь?",
     ("Запишу всё одним дублем.","Сделаю пробную запись и проверю подключение.","Попрошу гостя говорить громче."),1),
    ("Театральная студия",11,15,30,29,"persuas",(1450,2200,3200),("Помощник режиссёра","Администратор сцены","Продюсер"),
     "За полчаса до показа один из актёров отменил участие. Твой план?",
     ("Закрою кассу и уйду.","Пусть зрители сами догадаются о замене.","Свяжусь с дублёром и согласую изменения с режиссёром."),2),
    ("Стадион",10,14,25,24,"run",(1500,2150,3000),("Помощник судьи","Инструктор","Куратор соревнований"),
     "Две команды получили одинаковые номера. Как избежать путаницы?",
     ("Оставлю номера как есть.","Сверю заявки, заменю номера и обновлю протокол.","Запомню форму каждой команды."),1))
define prices26 = (0,45000,80000,135000)
define loans26 = (5000,15000,30000)
default employer26 = -1
default grade26 = 0
default service26 = 0
default deadline26 = 0
default attendance26 = 0
default warning26 = False
default worked26 = 0
default talked26 = 0
default applied26 = 0
default cooldown26 = {}
default jobs_done26 = 0
default bank26 = 0
default reserve26 = 0
default balance26 = 0
default payment26 = 0
default next26 = 0
default overdue26 = 0
default last_day26 = 0
default deeds26 = []
default ledger26 = []
default result26 = "Выбери вакансию или открой банковские счета."
default career_milestones26 = {}

init python:
    def record26(text26):
        global result26
        result26=text26
        ledger26.insert(0,(day,clock,text26))
        del ledger26[60:]

    def rent26(i):
        return 0 if i in deeds26 else rentals25[i][2] // (2 if living27() else 1)

    def movefee26(i):
        return 0 if i in deeds26 else rentals25[i][3]

    def funds26():
        return money+bank26

    def debit26(amount):
        global money,bank26
        assert 0<=amount<=funds26()
        frombank=min(amount,bank26)
        bank26-=frombank
        money-=amount-frombank

    def can_afford26(amount):
        return funds26()>=amount

    def spend_any26(amount):
        global money,bank26
        if amount<=0: return True
        if funds26()<amount: return False
        fromcash=min(money,amount)
        money-=fromcash
        rem=amount-fromcash
        if rem>0:
            bank26-=rem
        return True

    def career_bonus26(idx=None):
        if idx is None: idx=employer26
        if idx<0: return 0
        lvl=min(3,career_milestones26.get(idx,0))
        return (0,250,500,800)[lvl]

    def transfer26(op,amount):
        global bank26,money,reserve26
        if not isinstance(amount,int) or amount<=0: return
        if op=="in" and amount<=money:
            money-=amount
            bank26+=amount
            label26="Из кошелька на счёт"
        elif op=="out" and amount<=bank26:
            bank26-=amount
            money+=amount
            label26="Со счёта в кошелёк"
        elif op=="save" and amount<=bank26:
            bank26-=amount
            reserve26+=amount
            label26="В накопления"
        elif op=="restore" and amount<=reserve26:
            reserve26-=amount
            bank26+=amount
            label26="Из накоплений на счёт"
        else: return
        record26("%s · %d ₽."%(label26,amount))

    def limit26():
        return 30000 if jobs_done26>=8 else 15000 if jobs_done26>=3 else 5000

    def borrow26(amount):
        global bank26,balance26,payment26,next26
        if balance26 or due()>0 or amount not in loans26 or amount>limit26(): return
        bank26+=amount
        balance26=amount*11//10
        payment26=balance26//5
        next26=day+7
        record26("Кредит на счёт +%d ₽. Вернуть %d ₽, первый платёж в день %d."%(amount,balance26,next26))

    def pay26(amount):
        global balance26,overdue26,next26,payment26
        amount=min(amount,funds26(),balance26)
        if amount<=0: return
        debit26(amount)
        balance26-=amount
        overdue26=max(0,overdue26-amount)
        if balance26==0:
            next26=payment26=overdue26=0
        record26("Погашение кредита −%d ₽. Осталось %d ₽."%(amount,balance26))

    def purchase_home26(i):
        if i not in (1,2,3) or i in deeds26 or funds26()<prices26[i] or due() or overdue26: return
        debit26(prices26[i])
        deeds26.append(i)
        sync_housing_milestones28()
        record26("Куплено жильё · %s, −%d ₽. Начисленная аренда сохранена."%(rentals25[i][0],prices26[i]))

    def effort26(minutes,key,cost=0):
        global clock,water,fullness,gl_last,sweat
        before=snap10()
        clock+=minutes
        water=clamp(water-minutes*4//30)
        fullness=clamp(fullness-minutes*3//30)
        gl_last=max(0,gl_last-cost)
        sweat=clamp(sweat+sweat30(minutes//20))
        gl_tick(key,minutes,before)

    def apply_lock26(i):
        if contract29(): return "У тебя уже есть основной договор"
        if employer26>=0: return "Сначала уволься"
        if cooldown26.get(i,0)>day: return "С дня %d"%cooldown26[i]
        if applied26==day: return "Одна попытка в день"
        if open_date20(): return "Заверши встречу"
        if clock>1170: return "До 19:30"
        sk_key=jobs26[i][5]
        if (gigs+shifts)<3 and rating(sk_key)<30:
            return "Нужно 3 заказа/смены (%d/3) или %s 30+"%(gigs+shifts,gl_names[sk_key])
        return ""

    def interview26(i,answer):
        global employer26,grade26,service26,deadline26,attendance26,warning26,applied26
        if i not in range(len(jobs26)) or answer not in (0,1,2) or apply_lock26(i): return
        row=jobs26[i]
        applied26=day
        skill=rating(row[5])
        effort26(30,"talk")
        if answer!=row[10] and skill<45:
            record26("Отказ. Подумай, как проверить факты и предупредить команду. Новая попытка завтра.")
            return
        employer26=i
        grade26=service26=attendance26=0
        deadline26=day+7
        warning26=False
        for person in row[3:5]:
            if not met11[person]:
                met11[person]=True
                rel11[person]=20
                last11[person]=day
        record26("Принята · %s. До конца дня %d отработай две смены."%(row[7][0],deadline26-1))

    def team_lock26(shift):
        if employer26<0: return "Нет договора"
        p,start,end,boss,mate=jobs26[employer26][:5]
        if place!=p: return "Нужно приехать · "+p
        if open_date20(): return "Сначала заверши встречу"
        if shift:
            if worked26==day: return "Сегодня уже работала"
            if not start*60<=clock<=end*60: return "Начало с %02d:00 до %02d:00"%(start,end)
            if gl_last<35 or fullness<25 or water<25: return "Нужно 35 сил, вода и сытость от 25"
        else:
            if talked26==day: return "Уже общалась сегодня"
            if not start*60<=clock<=(end+5)*60-30: return "Офис закрыт"
        return ""

    def salary26():
        return jobs26[employer26][6][grade26]+career_bonus26(employer26)

    def shift26():
        global bank26,worked26,attendance26,service26,grade26,jobs_done26
        if team_lock26(True): return
        row=jobs26[employer26]
        boss,mate,skill=row[3:6]
        amount=salary26()
        team=rel11[mate]>=40 and mate not in fights11
        if team: amount+=150
        effort26(300,"work",35)
        gl_gain(skill,100)
        bank26+=amount
        worked26=day
        attendance26+=1
        service26+=1
        jobs_done26+=1
        circle11(1,1)
        for i in (boss,mate):
            if i not in fights11:
                change11(i,1)
                last11[i]=day
        msg="%s · +%d ₽ на счёт%s."%(row[7][grade26],amount," с премией" if team else "")
        if grade26<2 and service26>=(3,8)[grade26] and rel11[boss]>=(25,40)[grade26] and boss not in fights11:
            grade26+=1
            msg+=" Повышение! "+row[7][grade26]+", %d ₽ за смену."%salary26()
        elif grade26==2:
            ms=career_milestones26.get(employer26,0)
            ms_specs=((12,"Ведущий специалист",3500,5,3),(16,"Руководитель направления",6000,8,5),(20,"Партнёр и эксперт",10000,10,8))
            if ms<3 and service26>=ms_specs[ms][0]:
                _,ms_title,ms_prem,ms_rep,ms_fame=ms_specs[ms]
                career_milestones26[employer26]=ms+1
                bank26+=ms_prem
                circle11(1,ms_rep,ms_fame)
                msg+=" Крупный проект: «%s»! Премия +%d ₽ на счёт, ставка теперь %d ₽."%(ms_title,ms_prem,salary26())
        record26(msg)

    def team26(boss):
        if team_lock26(False): return
        i=jobs26[employer26][3 if boss else 4]
        if i in fights11: return
        global talked26
        talked26=day
        old=rel11[i]
        effort26(30,"talk")
        change11(i,2)
        last11[i]=day
        label26="Обсудили результаты смены" if boss else "Помогла с задачей"
        report11(i,"Работа",label26,old)
        record26("%s · %s. Отношения %+d."%(people11[i][0],label26,rel11[i]-old))

    def resign26(fired=False):
        global employer26,grade26,service26,attendance26,warning26,deadline26
        if employer26<0: return
        i=employer26
        cooldown26[i]=day+(7 if fired else 1)
        record26(jobs26[i][0]+(" · увольнение за две недели с пропусками." if fired else " · ушла по собственному желанию."))
        employer26=-1
        grade26=service26=attendance26=deadline26=0
        warning26=False

    def tick26():
        global next26,overdue26,last_day26,warning26,attendance26,deadline26,note,reserve26
        if last_day26>=day: return
        last_day26=day
        morning29()
        if (day-1)%7==0 and reserve26>=1000:
            interest26=min(5000,max(10,reserve26//100))
            reserve26+=interest26
            record26("Процент по накоплениям +%d ₽ (1%% в неделю)."%interest26)
        if balance26:
            if day>=next26:
                overdue26=min(balance26,overdue26+payment26)
                next26+=7
            if overdue26:
                pay26(overdue26)
                if overdue26:
                    record26("Просрочка по кредиту · %d ₽. Пополни счёт или кошелёк."%overdue26)
                    note+=" Есть просрочка по кредиту."
        if employer26>=0 and day>=deadline26:
            if attendance26<2 and warning26:
                resign26(True)
                note+=" Увольнение. Подробности в разделе «Карьера и банк»."
            else:
                warning26=attendance26<2
                attendance26=0
                deadline26=day+7
                record26("Предупреждение. Ещё одна неделя с пропусками приведёт к увольнению." if warning26 else "Норма смен выполнена. Началась новая рабочая неделя.")
                if warning26: note+=" На работе вынесли предупреждение."

screen economy26():
    style_prefix "edit"
    default panel26=0
    default chosen29="city_diner_dishwasher"
    default candidate26=-1
    default page26=0
    key "game_menu" action Return("back")
    add Solid("#0d1722")
    frame:
        pos (38,28)
        xysize (1204,666)
        vbox:
            spacing 13
            hbox:
                spacing 28
                text "Карьера и банк" size 28 bold True color "#91e3cc"
                text ("День %d · %02d:%02d    Кошелёк %d ₽    Счёт %d ₽"%(day,clock//60,clock%60,money,bank26)) size 19 yalign 0.5
                textbutton "К игре" action Return("back")
            hbox:
                spacing 12
                for k26,name26 in enumerate(("Работа","Счета","Кредит","Недвижимость","Журнал","Вакансии")):
                    textbutton name26 action [SetScreenVariable("panel26",k26),SetScreenVariable("candidate26",-1),SetScreenVariable("page26",0)] selected (panel26==k26) text_size 18
            text result26 size 17 color "#efd2a8" xmaximum 1100
            if panel26==5:
                use vacancies29(chosen29)
            elif panel26==0:
                if employer26>=0:
                    $ job26=jobs26[employer26]
                    $ shiftlock26=team_lock26(True)
                    $ teamlock26=team_lock26(False)
                    text ("%s · %s · %d ₽ за смену"%(job26[0],job26[7][grade26],salary26())) size 22 bold True color "#91e3cc"
                    text ("Начало %02d:00–%02d:00 · 5 часов · смен за неделю %d из 2 · до конца дня %d"%(job26[1],job26[2],attendance26,deadline26-1)) size 18
                    if warning26:
                        text "Последнее предупреждение. Чтобы остаться, выполни норму на этой неделе." size 16 color "#efaa86"
                    hbox:
                        spacing 12
                        textbutton (shiftlock26 or "Отработать смену") action Function(shift26) sensitive (not shiftlock26) text_size 18
                        if place!=job26[0]:
                            textbutton ("Поехать · %d мин"%trip24(job26[0])) action Return(job26[0]) sensitive clock+trip24(job26[0])<1440 text_size 18
                    if grade26<2:
                        text ("Повышение · %s · смен %d/%d · отношения с руководителем %d/%d"%(job26[7][grade26+1],service26,(3,8)[grade26],rel11[job26[3]],(25,40)[grade26])) size 17
                    else:
                        $ ms_done26 = career_milestones26.get(employer26, 0)
                        if ms_done26 < 3:
                            $ ms_req26 = (12, 16, 20)[ms_done26]
                            $ ms_name26 = ("Ведущий специалист", "Руководитель направления", "Партнёр и эксперт")[ms_done26]
                            text ("Следующий этап · %s · смен %d/%d · премия и рост ставки" % (ms_name26, service26, ms_req26)) size 17 color "#ffe08a"
                        else:
                            text "Высший статус: Партнёр и эксперт (надбавка +800 ₽ за смену)." size 17 color "#ffe08a"
                    for who26 in (3,4):
                        $ member26=job26[who26]
                        hbox:
                            spacing 18
                            text (("Руководитель" if who26==3 else "Коллега")+" · %s · %d/100"%(people11[member26][0],rel11[member26])) size 18 xsize 345 yalign 0.5
                            textbutton ("Сначала помириться" if member26 in fights11 else "Обсудить работу" if who26==3 else "Помочь с задачей") action Function(team26,who26==3) sensitive (not teamlock26 and member26 not in fights11) text_size 17
                    text ((teamlock26 or "Одно общение в день · 30 мин")+". От 40 с коллегой без ссоры — премия 150 ₽ за смену.") size 16 color "#bacdda"
                    textbutton "Уволиться" action Confirm("Уйти с этой работы? При повторном найме придётся начать с первой должности.",Function(resign26)) text_size 16
                elif candidate26>=0:
                    $ job26=jobs26[candidate26]
                    text ("Собеседование онлайн · "+job26[0]) size 23 bold True color "#91e3cc"
                    text ("Руководитель · %s. Навык «%s» · %d. От 45 баллов опыт компенсирует неудачный ответ."%(people11[job26[3]][0],gl_names[job26[5]],rating(job26[5]))) size 17 xmaximum 1090
                    text job26[8] size 20 xmaximum 1050
                    for index26,answer26 in enumerate(job26[9]):
                        textbutton answer26 action [Function(interview26,candidate26,index26),SetScreenVariable("candidate26",-1)] text_size 18 xsize 1070
                    textbutton "К вакансиям" action SetScreenVariable("candidate26",-1) text_size 17
                else:
                    text "Вакансии · собеседование онлайн, 30 мин" size 21 bold True color "#91e3cc"
                    text "Один договор · две смены за семь дней. Собеседование раз в день. Подработки остаются доступны." size 17
                    for i26,j26 in enumerate(jobs26):
                        button:
                            xysize (1100,76)
                            action SetScreenVariable("candidate26",i26)
                            sensitive (not apply_lock26(i26))
                            hbox:
                                spacing 18
                                vbox:
                                    xsize 615
                                    text (j26[0]+" · "+j26[7][0]) size 19 bold True
                                    text ("Начало %02d–%02d ч · %s → %s"%(j26[1],j26[2],j26[7][1],j26[7][2])) size 16 color "#bacdda"
                                text (apply_lock26(i26) or "%d–%d ₽ за смену    ›"%(j26[6][0],j26[6][2])) size 18 yalign 0.5 color "#efd2a8"
            elif panel26==1:
                text ("Расчётный счёт · %d ₽       Накопления · %d ₽"%(bank26,reserve26)) size 23 bold True color "#91e3cc"
                text "Зарплата по договору поступает на счёт. Повседневные покупки автоматически доплачиваются с карты, если в кошельке не хватает наличных. Накопления защищены и приносят +1% каждый понедельник." size 17 xmaximum 1080
                for op26,label26,available26 in (("in","Кошелёк → Счёт",money),("out","Счёт → Кошелёк",bank26),("save","Счёт → Накопления",bank26),("restore","Накопления → Счёт",reserve26)):
                    hbox:
                        spacing 14
                        text label26 size 19 xsize 290 yalign 0.5
                        for q26 in (100,500,1000,5000):
                            textbutton ("%d ₽"%q26) action Function(transfer26,op26,q26) sensitive (available26>=q26) text_size 18
                        textbutton "Всё" action Function(transfer26,op26,available26) sensitive available26>0 text_size 18
                text ("Жильё · к списанию %d ₽, старый долг %d ₽. Сначала используется счёт, затем кошелёк."%(forecast25(),due())) size 17 color "#bacdda"
                textbutton "Погасить долг за жильё" action Function(clear_rent26) sensitive (due()>0 and funds26()>0) text_size 18
            elif panel26==2:
                text ("Лимит %d ₽ · отработано смен по договорам %d"%(limit26(),jobs_done26)) size 22 color "#91e3cc" bold True
                text "Игровые условия · фиксированная доплата 10% за весь срок. Пять еженедельных платежей. Сначала оплачивается жильё, затем кредит со счёта и из кошелька." size 17 xmaximum 1080
                if balance26:
                    text ("Остаток %d ₽ · просрочено %d ₽"%(balance26,overdue26)) size 22 color "#efd2a8"
                    if balance26>overdue26:
                        text ("Следующий платёж %d ₽ · день %d"%(min(payment26,balance26-overdue26),next26)) size 18
                    text "Недоплата списывается повторно каждое утро. Пока есть просрочка, покупка квартиры недоступна. Досрочная оплата уменьшает остаток, дата следующего платежа сохраняется." size 17 xmaximum 1080
                    hbox:
                        spacing 18
                        textbutton ("Внести %d ₽"%min(payment26,balance26,funds26())) action Function(pay26,payment26) sensitive funds26()>0
                        textbutton "Закрыть кредит" action Confirm("Списать %d ₽ и закрыть кредит?"%balance26,Function(pay26,balance26)) sensitive funds26()>=balance26
                else:
                    text ("Сначала погаси долг за жильё." if due() else "Лимит растёт после 3 и 8 смен по договорам. Новый кредит доступен после закрытия текущего.") size 17
                    for amt26 in loans26:
                        textbutton ("%d ₽ на счёт · 5 × %d ₽ · вернуть %d ₽"%(amt26,amt26*11//50,amt26*11//10)) xsize 995 sensitive (not due() and amt26<=limit26()) action Confirm("Взять %d ₽? Вернуть %d ₽. Первый платёж в день %d."%(amt26,amt26*11//10,day+7),Function(borrow26,amt26)) text_size 19
            elif panel26==3:
                text ("Доступно для покупки · %d ₽"%funds26()) size 22 color "#91e3cc" bold True
                text "Купленное жильё не требует аренды и платы за переезд. Уже начисленные ночи сохраняются. Чтобы сменить адрес, открой «Жильё»." size 17 xmaximum 1080
                for prop26 in (1,2,3):
                    $ price26=prices26[prop26]
                    $ locked26="В собственности" if prop26 in deeds26 else "Погаси задолженность" if due() or overdue26 else "Не хватает %d ₽"%(price26-funds26()) if funds26()<price26 else ""
                    button:
                        xysize (1080,79)
                        action Confirm("Купить «%s» за %d ₽? Продажа не предусмотрена."%(rentals25[prop26][0],price26),Function(purchase_home26,prop26))
                        sensitive (not locked26)
                        hbox:
                            spacing 20
                            text rentals25[prop26][0] xsize 345 size 19
                            text ("%d ₽"%price26) xsize 200 size 19 color "#efd2a8"
                            text (locked26 or "Купить") size 18
                textbutton "Открыть жильё" action Return("rent") text_size 18
            else:
                hbox:
                    spacing 18
                    textbutton "Новее" action SetScreenVariable("page26",page26-1) sensitive page26>0 text_size 17
                    textbutton "Раньше" action SetScreenVariable("page26",page26+1) sensitive (page26+1)*7<len(ledger26) text_size 17
                    text "Последние 60 записей · работа, счета, кредиты и жильё" size 16 yalign 0.5
                for d26,t26,line26 in ledger26[page26*7:page26*7+7]:
                    text ("День %d   %02d:%02d   ·   %s"%(d26,t26//60,t26%60,line26)) size 16 xmaximum 1090

init python:
    def clear_rent26():
        global paid
        amount=min(due(),funds26())
        if amount<=0: return
        debit26(amount)
        paid+=amount
        record26("Долг за жильё −%d ₽."%amount)
