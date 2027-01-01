# appointments, clinic_functions and random. Deadlines are absolute game minutes.
define doctors38 = ("Окулист","Стоматолог")
default booking38 = {}
default offers38 = {}
default schedule_seed38 = -1
default visit38 = ()
default alignment38 = 0
default braces38 = False
default removal38 = 0
default missing38 = 0

init python:
    def slot_time38(ts):
        d,t=divmod(ts,1440)
        return "%s %s · %02d:%02d"%(weekdays[(d-1)%7],u_date(d).strftime("%d.%m"),t//60,t%60)

    def can_visit38():
        return place=="Коворкинг" and not open_date20()

    def slot_clear38(ts):
        return all(abs(ts-other)>=90 for other in booking38.values())

    def draw_slot38(doc,offset,attempt):
        chars=" ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_"
        seed=0
        for char in ("City Optometrist_city","City Dentist_city")[doc]:
            seed=(seed*131+chars.find(char)+1)%1000003
        n=schedule_seed38+seed+day+offset*654321+attempt*7654321
        return (day+offset)*1440+15*(27+(1664525*n+1013904223)%2147483647%56)

    def slots38(doc):
        if doc not in offers38 or doc in booking38: return ()
        checked,rows=offers38[doc]
        if checked!=now30()//15: return ()
        return tuple((ts,fee) for ts,fee in rows if ts>now30() and slot_clear38(ts))

    def search38(doc):
        global schedule_seed38,receipt30,visit38
        if not can_visit38() or doc not in (0,1) or doc in booking38 or slots38(doc): return
        if schedule_seed38<0: schedule_seed38=renpy.random.randint(1,999999)
        rows=[]
        for offset in range(1,15):
            if (day+offset-1)%7>=5: continue
            for attempt in range(3):
                ts=draw_slot38(doc,offset,attempt)
                if slot_clear38(ts):
                    rows.append((ts,0))
                    break
            if len(rows)>=6: break
        urgent=clock//15+renpy.random.randint(1,3)
        if 27<=urgent<=82 and slot_clear38(day*1440+urgent*15):
            rows.insert(0,(day*1440+urgent*15,0 if renpy.random.randint(0,99)<15 else 1000))
        offers38[doc]=(now30()//15,tuple(rows))
        receipt30="Приём по записи. Подойти можно за 65 минут. При опоздании на 90 минут запись сгорает."

    def reserve38(doc,ts,fee):
        global receipt30
        if not can_visit38() or (ts,fee) not in slots38(doc) or not spend_any26(fee): return
        booking38[doc]=ts
        # Keep the offer until the next quarter-hour so cancellation cannot reroll its price.
        receipt30=doctors38[doc]+" · "+slot_time38(ts)+(" · срочная запись −1 000 ₽" if fee else " · бесплатно")
        record26(receipt30)

    def cancel38(doc):
        global receipt30
        if doc not in booking38: return
        del booking38[doc]
        receipt30=doctors38[doc]+" · запись отменена."
        record26(receipt30)

    def wait38(doc):
        if not can_visit38() or doc not in booking38: return
        ts=booking38[doc]
        if ts//1440==day and ts>now30()+65: effort26(ts-now30()-65,"inventory30")

    def visit_open38(doc):
        return can_visit38() and visit38==(doc,now30())

    def expire38():
        global visit38
        if visit38 and (not can_visit38() or visit38[1]!=now30()): visit38=()
        for doc,ts in list(booking38.items()):
            if now30()-ts>=90:
                del booking38[doc]
                record26(doctors38[doc]+" · время приёма пропущено.")

    def checkin38(doc):
        global referral38,glasses38,sight38,receipt30,visit38,alignment38,braces38
        if not can_visit38() or doc not in booking38: return
        wait=booking38[doc]-now30()
        if wait>65: return
        del booking38[doc]
        visit38=()
        if wait<0 and renpy.random.randint(0,99)<min(100,(-wait)*100//90):
            receipt30=doctors38[doc]+" · очередь прошла. Запишись заново."
            record26(receipt30)
            return
        if wait>0: effort26(wait,"inventory30")
        if doc==0:
            effort26(60,"inventory30")
            if blocked38() or glasses38:
                seed_reader38()
                profile_traits["bookworm_exp"]+=1
                referral38=2
                if not glasses38: glasses38=1
                sight38+=1
                receipt30="Осмотр закончен. Можно читать в очках."
            else: receipt30="Осмотр закончен. Очки пока не нужны."
        else:
            effort26(10,"inventory30")
            if braces38 and day>removal38:
                braces38=False
                alignment38-=1
                effort26(15,"inventory30")
                receipt30="Брекеты сняты. Положение зубов улучшилось."
            else: receipt30="Осмотр завершён. "+dental_status38()
        visit38=(doc,now30())
        record26(receipt30)

    def dental_status38():
        if braces38: return "Снятие брекетов с "+u_date(removal38+1).strftime("%d.%m.%Y")
        return "Прикус исправлен" if alignment38<0 else "Доступно выравнивание" if not alignment38 else "Можно установить брекеты"

    def corrections38(doc):
        if not visit_open38(doc): return {}
        rows={}
        if doc==0:
            if glasses38==1: rows["frames"]=("Стильные очки",4500,60)
            if glasses38: rows["laser"]=("Лазерная коррекция",75000,60)
        else:
            if missing38>0: rows["replace"]=("Восстановить зубы",30000*missing38,50)
            if not braces38 and alignment38>=0 and day>removal38:
                if alignment38>0: rows["braces"]=("Брекеты",4500,50)
                else: rows["align"]=("Выравнивание",3000,50)
        return rows

    def treatment38(doc,key):
        global sight38,glasses38,referral38,missing38,alignment38,braces38,removal38,visit38,receipt30
        row=corrections38(doc).get(key)
        if not row: return
        title,fee,n=row
        if clock+n>=1440 or not spend_any26(fee): return
        visit38=()
        if key=="frames": glasses38=2
        elif key=="laser": sight38=glasses38=referral38=0
        elif key=="replace": missing38=0
        elif key=="braces":
            braces38=True
            removal38=day+180
        elif key=="align":
            alignment38=-1
            removal38=day+90
        effort26(n,"inventory30")
        receipt30="%s · −%d ₽ · %d мин"%(title,fee,n)
        record26(receipt30)

    def looks38():
        return (10 if glasses38==1 else 0)+10*missing38+(alignment38*10 if alignment38>0 else 5 if alignment38==0 else 0)

screen clinic38(doc38):
    hbox:
        spacing 26
        vbox:
            xsize 485
            spacing 11
            text "Городская клиника · Коворкинг" size 23 color "#91e3cc"
            hbox:
                spacing 12
                for d38 in (0,1):
                    textbutton doctors38[d38] action SetScreenVariable("doc38",d38) selected (doc38==d38) text_size 18
            text ("Зрение · %d · "%sight38+("нужен осмотр" if blocked38() else ("без очков","обычные очки","стильные очки")[glasses38])) size 17
            text dental_status38() size 17
            text ("Влияние на внешность · −%d"%looks38()) size 17
            for d38,ts38 in booking38.items():
                text (doctors38[d38]+" · "+slot_time38(ts38)) size 17 color "#efd2a8"
            if place!="Коворкинг":
                textbutton ("Поехать в клинику · %d мин"%trip24("Коворкинг")) action Function(route29,"Коворкинг") sensitive (not open_date20() and clock+trip24("Коворкинг")<1440) text_size 18
            textbutton "К книгам" action SetScreenVariable("section30","books") text_size 16
        vbox:
            xsize 610
            spacing 7
            if not can_visit38():
                text "Для записи и приёма приезжай в клинику после завершения встречи." size 18 xmaximum 575
            elif doc38 in booking38:
                $ delay38=booking38[doc38]-now30()
                text ("До приёма %d мин"%delay38 if delay38>=0 else "Опоздание %d мин · риск отказа %d%%"%(-delay38, min(100,-delay38*100//90))) size 18
                if delay38>65:
                    text "Регистрация откроется за 65 минут." size 17
                    if booking38[doc38]//1440==day:
                        textbutton "Дождаться регистрации" action Function(wait38,doc38) text_size 17
                else:
                    textbutton ("Пройти на приём · %d мин"%(max(0,delay38)+(10 if doc38 else 60))) action Function(checkin38,doc38) text_size 18
                textbutton "Отменить запись" action Confirm("Отменить запись без возврата оплаты?",Function(cancel38,doc38)) text_size 17
            else:
                for key38,option38 in corrections38(doc38).items():
                    textbutton ("%s · %d ₽ · %d мин"%option38) action Function(treatment38,doc38,key38) sensitive (can_afford26(option38[1]) and clock+option38[2]<1440) text_size 17
                if corrections38(doc38):
                    text "Выбери услугу до следующего действия." size 16
                    textbutton "Завершить приём" action SetVariable("visit38",()) text_size 17
                elif not slots38(doc38):
                    textbutton "Показать свободное время" action Function(search38,doc38) text_size 18
                else:
                    for date38,fee38 in slots38(doc38):
                        textbutton (("Сегодня · " if date38//1440==day else "")+slot_time38(date38)+(" · 1 000 ₽" if fee38 else " · бесплатно")) action Function(reserve38,doc38,date38,fee38) sensitive can_afford26(fee38) text_size 16 padding (9,3)
