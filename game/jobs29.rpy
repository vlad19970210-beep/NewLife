# Girl Life 0.9.9.2 vp 0.17, jobs_list. Keep the original job IDs in saves.
# Caption, Moscow destination, weekdays (Mon=1), inclusive arrival,
# exclusive cutoff, shift length, rate, hiring minutes, requirement.
define j29 = {
    "city_diner_dishwasher": ("Мытьё посуды", "Кафе", "1234567",360,1380,60,70,5,"Закусочная · без опыта"),
    "city_diner_floor_washer": ("Полы в закусочной","Кафе","1234567",360,600,60,70,5,"Отработай 3 смены на посуде"),
    "city_office_cleaner": ("Уборка офиса","Бизнес-центр","1234567",420,1320,60,65,0,"Уборка офисных помещений"),
    "city_office_toilet_cleaner": ("Санузлы офиса","Бизнес-центр","1234567",420,1320,60,65,0,"Отработай 8 смен на уборке офиса"),
    "city_cafe_waitress": ("Официантка","Кафе","23456",660,720,480,600,10,"Roadhouse · чаевые сразу после работы"),
    "city_diner_secretary": ("Секретарь закусочной","Кафе","12345",540,600,420,1250,3,"Покажи диплом Анатолию Борисовичу"),
    "pav_factory": ("Текстильная фабрика","Бизнес-центр","12345",420,480,480,150,10,"Третий прогул — увольнение и потеря начислений. Будильник на утро лучше поставить на 06:30."),
    "pav_tour_guide": ("Экскурсовод","Парк","1234567",480,720,480,1000,30,"Летняя работа с 1 июня по 31 августа"),
    "pav_clinic_cleaner": ("Уборка клиники","Коворкинг","1234567",840,1260,60,100,20,"Опыт уборки за смену от 1 до 3"),
    "pav_barbershop_cleaner": ("Уборка парикмахерской","Магазин","1234567",480,1080,60,125,5,"Опыт уборки за смену от 1 до 2"),
    "pav_hotel_maid": ("Уборка в отеле","Отель «Фонари»","1234567",960,1020,150,375,16,"Зарплату выдаёт ресепшен"),
    "pav_train_cleaner": ("Уборка вокзала","ВДНХ","1234567",0,1440,128,250,15,"Приём с 08 до 17. Оплата после уборки трёх зон."),
}
define regular29 = ("city_cafe_waitress","city_diner_secretary","pav_factory")
define station29 = ("Зал ожидания","Мужской туалет","Женский туалет")
default hired29 = {}
default days29 = {}
default count29 = {}
default misses29 = {}
default wages29 = {}
default zones29 = {}
default course29 = -1
default lesson29 = 0
default checked29 = 0
default cafe_day29 = 0

init python:
    def contract29():
        return next((k for k in regular29 if k in hired29),None)

    def schedule29(k):
        if k=="pav_factory" and years<18: return 900,960,240
        return j29[k][3:6]

    def duty29(k,d):
        return str((d-1)%7+1) in j29[k][2] and (k!="pav_tour_guide" or 6<=u_date(d).month<=8)

    def wage29(k):
        return j29[k][6]*schedule29(k)[2]//60 if k=="pav_factory" else j29[k][6]

    def settle29(k,deduct=0):
        global bank26
        total=max(0,wages29.pop(k,0)-deduct)
        bank26+=total
        if total: record26(j29[k][0]+" · на счёт +%d ₽."%total)
        return total

    def morning29():
        global checked29,note
        if checked29>=day: return
        checked29=day
        mail_morning37()
        k=contract29()
        if k and hired29[k]<day-1 and duty29(k,day-1) and days29.get(k,0)<day-1:
            misses29[k]=misses29.get(k,0)+1
            if k=="pav_factory":
                if misses29[k]>=3:
                    del hired29[k]
                    lost=wages29.pop(k,0)
                    record26("Фабрика · увольнение за третий прогул. Аннулировано %d ₽."%lost)
                else:
                    record26("Фабрика · пропуск %d из 3. При третьем сгорят начисления."%misses29[k])
                note+=" "+result26
        if u_date().day==25:
            for job in regular29:
                if settle29(job): note+=" "+result26

    def lock29(k):
        # Called from both the screen and dispatcher. No changes during prediction.
        if k==maid36: return hotel_lock36("work")
        if k not in j29: return "Неизвестная вакансия"
        if open_date20(): return "Заверши встречу"
        if place!=j29[k][1]: return "Нужно приехать на место"
        start,end,length=schedule29(k)
        if k=="pav_tour_guide" and not duty29(k,day): return "Только летом"
        if k in ("city_diner_dishwasher","city_diner_floor_washer") and "city_diner_secretary" in hired29:
            return "Ты уже секретарь закусочной"
        if k not in hired29:
            if k in regular29 and (contract29() or employer26>=0): return "У тебя уже есть основной договор"
            if k=="city_diner_floor_washer" and count29.get("city_diner_dishwasher",0)<3: return "Нужно 3 смены на посуде"
            if k=="city_office_toilet_cleaner" and (count29.get("city_office_cleaner",0)<8 or "city_office_cleaner" not in hired29): return "Нужно 8 смен в офисе и действующий договор на уборку"
            if k=="city_diner_secretary":
                if course29!=11: return "Нужен диплом секретаря"
                if not duty29(k,day): return "Приём в будни"
            if k=="pav_train_cleaner" and not 480<=clock<1020: return "Приём с 08:00 до 17:00"
            if k=="pav_clinic_cleaner" and not 840<=clock<1320: return "Приём с 14:00 до 22:00"
            if clock+j29[k][7]>=1440: return "Слишком поздно"
            return ""
        if days29.get(k)==day or (k=="city_cafe_waitress" and cafe_day29==day): return "Сегодня смена уже была"
        if not duty29(k,day): return "Сегодня выходной"
        if not start<=clock<end: return "Сейчас нет приёма на смену"
        if k=="pav_train_cleaner":
            length=5+sum(n for i,n in enumerate((61,31,31)) if zones29.get(i)!=day)
        if clock+length>=1440: return "До полуночи не успеть"
        return ""

    def job_action29(k,part=None):
        global money
        if k==maid36:
            if part is None: hotel36_action("work")
            return
        if lock29(k): return
        name,loc,wd,lo,hi,minutes,rate,hire,hint=j29[k]
        if k not in hired29:
            if part is not None: return
            if hire: effort26(hire,"job29")
            hired29[k]=day
            misses29[k]=0
            record26(name+" · принята на работу.")
            return
        minutes=schedule29(k)[2]
        if k=="pav_train_cleaner":
            if part not in (0,1,2) or zones29.get(part)==day: return
            zones29[part]=day
            effort26((61,31,31)[part],"job29")
            gl_gain("cleaning",renpy.random.randint(0,2))
            if not all(zones29.get(i)==day for i in range(3)):
                record26("Вокзал · "+station29[part]+". Оплата после уборки всех зон.")
                return
            minutes=5
        elif part is not None: return
        effort26(minutes,"job29")
        days29[k]=day
        count29[k]=count29.get(k,0)+1
        if k in ("city_office_toilet_cleaner","pav_clinic_cleaner","pav_barbershop_cleaner"):
            gl_gain("cleaning",renpy.random.randint(1,2 if k=="pav_barbershop_cleaner" else 3))
        if k=="pav_tour_guide": gl_gain("humint",renpy.random.randint(0,2))
        if k not in regular29:
            money+=rate
            record26(name+" · наличными +%d ₽."%rate)
            return
        pay=wage29(k)
        wages29[k]=wages29.get(k,0)+pay
        msg="%s · начислено %d ₽ к выплате 25-го."%(name,pay)
        if k=="city_cafe_waitress":
            tips=sum(renpy.random.randint(1,125) for _ in range(4))+appearance()-100+rating("servng")
            if tips<100: tips=110-renpy.random.randint(0,20)
            if tips>500: tips=510-renpy.random.randint(0,20)
            money+=tips
            if rating("servng")<100: gl_gain("servng",1)
            if rating("vital")<30: gl_gain("vital",1)
            msg+=" Чаевые +%d ₽."%tips
        record26(msg)

    def leave29(k):
        if k not in hired29 or clock+20>=1440: return
        if k==maid36:
            if open_date20(): return
            del hired29[k]
            record26("Отель · договор расторгнут. Зарплату можно забрать на ресепшене.")
            return
        fee=wage29(k) if k=="pav_factory" else 0
        paid_out=settle29(k,fee)
        del hired29[k]
        if k in regular29: effort26(20 if k=="city_diner_secretary" else 5,"job29")
        record26("%s · увольнение. На счёт +%d ₽."%(j29[k][0],paid_out))

    def train29(source41=False):
        global course29,lesson29
        if source41:
            if node41!=("city_commcenter","secretarialschool"): return
        elif place!="Коворкинг": return
        if course29>=11 or lesson29==day or open_date20(): return
        if course29<0:
            if not spend_any26(15000): return
            course29=0
            record26("Секретарское дело · курс оплачен, −15 000 ₽.")
            return
        n=15 if course29==10 else 120
        if clock+n>=1440: return
        effort26(n,"job29")
        lesson29=day
        course29+=1
        record26("Диплом секретаря получен." if course29==11 else "Занятий пройдено %d из 10."%course29)

    def route29(loc):
        if loc!=place and loc in places and clock+trip24(loc)<1440 and not open_date20():
            act(loc)
            record26("Ты на месте · "+place)

screen vacancies29(chosen29):
    hbox:
        spacing 26
        vbox:
            spacing 3
            for key29,row29 in j29.items():
                textbutton (row29[0]+("   ✓" if key29 in hired29 else "")) action SetScreenVariable("chosen29",key29) selected (chosen29==key29) xsize 350 padding (11,3) text_size 17
            textbutton "Доставка почты" action SetScreenVariable("chosen29","mail") selected (chosen29=="mail") xsize 350 padding (11,3) text_size 17
            textbutton "Курсы секретарей" action SetScreenVariable("chosen29","course") selected (chosen29=="course") xsize 350 padding (11,3) text_size 17
        vbox:
            spacing 10
            $ dest29="ВДНХ" if chosen29=="mail" else "Коворкинг" if chosen29=="course" else j29[chosen29][1]
            text ("%s   ·   %s   ·   %s"%(weekdays[u_weekday()],u_date().strftime("%d.%m"),place)) size 18 color "#efc388"
            if chosen29=="mail":
                use mail37
            elif chosen29==maid36:
                use hotel36
            elif chosen29=="course":
                text "Секретарское дело" size 23 bold True color "#91e3cc"
                text "10 занятий по 2 часа, одно в день. Диплом можно забрать со следующего дня после последнего занятия." size 18 xmaximum 670
                text ("Диплом получен" if course29==11 else "Занятий пройдено %d из 10"%course29 if course29>=0 else "Стоимость курса 15 000 ₽") size 18
                if place==dest29 and course29<11:
                    if lesson29==day:
                        text "Приходи завтра." size 17
                    else:
                        textbutton ("Оплатить курс" if course29<0 else "Получить диплом · 15 мин" if course29==10 else "Посетить занятие · 2 ч") action Function(train29) sensitive (not open_date20() and (can_afford26(15000) if course29<0 else clock+(15 if course29==10 else 120)<1440)) text_size 18
            else:
                $ info29=j29[chosen29]
                $ start29,end29,length29=schedule29(chosen29)
                $ why29=lock29(chosen29)
                $ active29=chosen29 in hired29
                $ fixed29=chosen29 in regular29
                text (info29[0]+"   ·   "+("Основная работа" if fixed29 else "Подработка")) size 22 bold True color "#91e3cc"
                text info29[8] size 17 xmaximum 680
                text ("%s   ·   прийти с %02d:00 до %02d:00   ·   %d мин"%({"12345":"Пн–Пт","23456":"Вт–Сб"}.get(info29[2],"Ежедневно"),start29//60,end29//60,length29)) size 18
                text ("%d ₽ за смену"%wage29(chosen29)+("  ·  150 ₽/ч" if chosen29=="pav_factory" else "")+("  ·  на счёт 25-го числа" if fixed29 else "  ·  сразу наличными")) size 18 color "#91e3cc"
                text ("Смен %d"%count29.get(chosen29,0)+("   ·   Пропуски %d   ·   К выплате %d ₽"%(misses29.get(chosen29,0),wages29.get(chosen29,0)) if fixed29 else "")) size 17
                if place==dest29:
                    if why29:
                        text why29 size 17 color "#efc388" xmaximum 685
                    elif not active29:
                        textbutton ("Устроиться"+(" · %d мин"%info29[7] if info29[7] else "")) action Function(job_action29,chosen29) text_size 18
                    elif chosen29=="pav_train_cleaner":
                        for part29,title29 in enumerate(station29):
                            textbutton (title29+("   ✓" if zones29.get(part29)==day else " · 60 мин" if part29==0 else " · 30 мин")) action Function(job_action29,chosen29,part29) sensitive (zones29.get(part29)!=day) text_size 16 padding (8,4)
                    else:
                        textbutton "Начать смену" action Function(job_action29,chosen29) text_size 18
                if active29:
                    textbutton "Уволиться" action Confirm(("При уходе удержат до %d ₽ из начислений. Уволиться?"%wage29(chosen29) if chosen29=="pav_factory" else "Уволиться с этой работы?"),Function(leave29,chosen29)) sensitive (clock+20<1440) text_size 16
            if place!=dest29:
                textbutton ("Поехать · %s · %d мин"%(dest29,trip24(dest29))) action Function(route29,dest29) sensitive (clock+trip24(dest29)<1440 and not open_date20()) text_size 18
