define config.name = "Новая жизнь"
define config.version = "0.43.0-pavlovsk"
define build.name = "NewLife"
define config.save_directory = "NewLife-Moscow-017"
define config.screen_width = 1280
define config.screen_height = 720
define config.has_sound = False
define config.has_music = False
define config.has_voice = False
define config.developer = False

default day = 1
default clock = 480
default money = 800
default food = 5
default health = 90
default fullness = 70
default mood = 60
default sweat = 25
default place = "Квартира"
default homeroom = "mine"
default home_done = {}
default home_late = 0
default class_day = 0
default week_home = {"chores":0,"help":0,"late":0,"class":0,"skip":0}
default shifts = 0
default paid = 0
default note = ""
define places = ("Квартира", "Кафе", "Магазин", "Парк", "Арбат", "ВДНХ", "Коворкинг")+tuple(x[0] for x in venues24)+extras25
define weekdays = ("Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс")
define descriptions = ("Коридор квартиры родителей. Несколько дверей ведут в комнаты, входная — на лестницу.", "Звенит колокольчик над дверью. На доске висит график смен.", "У кассы пахнет свежим хлебом. Беру продукты на несколько дней.", "От пруда тянет прохладой. Здесь можно немного выдохнуть.", "На Арбате играет скрипач. В открытом окне кто-то подпевает.", "Смотрю на брызги фонтана «Дружба народов». Над павильонами собираются тучи.", "В коворкинге у Чистых прудов нашлось место у окна. На столе лежит пароль от Wi-Fi.")+tuple(x[1] for x in venues24)+blurbs25

init python:
    def clamp(v):
        return min(100, max(0, v))

    def due():
        return (day - 1) // 7 * 3500 + extra_paid25 - paid

    def room_title():
        return {"hall":"Коридор","stair":"Лестничная клетка","mine":"Моя комната","kitchen":"Кухня","living":"Гостиная","parents":"Комната родителей","boys":"Комната братьев","bath":"Ванная"}.get(homeroom,"Коридор")

    def here_title():
        if place=="Квартира":
            return "Дом родителей  ·  "+room_title()+"    /    "+districts[0]
        return place+"    /    "+districts[places.index(place)]

    def map_house_line(i):
        if i==0:
            return "Живу с родителями" if lease25==0 else "Дом родителей · без аренды"
        if i==lease25:
            return "Мой дом"
        if i in (4,5): return property_line39(i)
        if i in deeds26:
            return "В собственности · переезд через «Жильё»"
        return "Аренда · %d ₽ в неделю · раздел «Жильё»"%(7*rentals25[i][2])

    def weekday18():
        return (day-1)%7<5

    def week_score():
        w=week_home
        return w.get("chores",0)+w.get("help",0)+w.get("class",0)*2-w.get("late",0)-w.get("skip",0)*2

    def week_pay():
        score=week_score()
        return 1800 if score>=6 else 1200 if score>=2 else 600

    def week_line():
        pay=week_pay()
        score=week_score()
        if score>=6: return "Мама оставляет %d ₽. «Неделя спокойная. Так и держи»."%pay
        if score>=2: return "Мама даёт %d ₽ на неделю. «На дорогу и тетради хватит»."%pay
        return "Мама даёт только %d ₽. «Пары и дом сами себя не сделают»."%pay

    def mark_late18():
        if home_done.get("late_mark")==day: return
        home_done["late_mark"]=day
        week_home["late"]=week_home.get("late",0)+1

    def home_once(key):
        return "Уже сегодня" if home_done.get(key)==day else ""

    def family_rows():
        if home_sub:
            return home_sub_rows()
        back=("room_hall","В коридор","К дверям комнат","")
        if homeroom=="hall":
            bath_busy = home_bath_busy_who()
            bath_why = ("Занято · " + bath_busy) if bath_busy else ""
            p_row = ("knock_parents","Постучать · Комната родителей","5 мин  /  "+kin_blurb("parents"),"") if home_room_needs_knock("parents") else ("room_parents","Комната родителей",kin_blurb("parents"),"")
            b_row = ("knock_boys","Постучать · Комната братьев","5 мин  /  "+kin_blurb("boys"),"") if home_room_needs_knock("boys") else ("room_boys","Комната братьев",kin_blurb("boys"),"")
            rows=[("room_mine","Моя комната","Общая с Алиной · "+kin_blurb("mine"),""),
                  b_row,
                  ("room_kitchen","Кухня",kin_blurb("kitchen"),""),
                  ("room_living","Гостиная",kin_blurb("living"),""),
                  p_row,
                  ("room_bath","Ванная","Душ, ванна и стирка",bath_why),
                  ("room_stair","На лестничную клетку","Выход из квартиры","")]
        elif homeroom=="stair":
            rows=[("room_hall","Вернуться в квартиру","",""),
                  ("yard","Выйти во двор","Дальше — карта Москвы","")]
        elif homeroom=="mine":
            rows=[("rest","Отдохнуть на кровати","1 ч   /   +%d сил"%(25+home_decor_bonus()),""),
                  ("sleep","Лечь спать","До %s. Рядом кровать Алины"%home_time_str(home_alarm_next()),""),
                  ("sew","Вышивать","30 мин   /   проект %d/4"%home_sew_progress,home_once("sew")),
                  back]
        elif homeroom=="kitchen":
            rows=[("kitchen31","Холодильник и плита","Продукты × %d · меню и питание"%food,""),
                  ("table","Накрыть на стол","20 мин",home_once("table") or ("" if 1020<=clock<1200 else "К ужину, с 17:00")),
                  ("dishes","Помыть посуду","20 мин",home_once("dishes")),
                  back]
        elif homeroom=="living":
            rows=[("tv","Смотреть телевизор","30 мин   /   настроение",home_once("tv")),
                  ("sofa","Прилечь на диване","30 мин   /   +10 сил",""),
                  back]
        elif homeroom=="bath":
            rows=[("wash","Принять душ","30 мин   /   смывает пот",""),
                  ("laundry","Постирать","5 мин · в машине" if stock30("tech_washing_machine") and stock30("laundry_soap") else "30 мин",home_once("laundry")),
                  back]
        elif homeroom=="parents":
            rows=[("readhome","Полистать книги","20 мин",home_once("readhome") or ("Кто-то из родителей здесь" if kin_present("parents") else "")),
                  back]
        else:
            rows=[back]
        if homeroom in ("hall","mine"):
            rows.insert(0,("university27","Университет","Расписание и поступление",""))
        for i in kin_present(homeroom):
            name=people11[i][0]
            rows.insert(0,("kin%d"%i,"Поговорить · "+name,people11[i][2].split("·",1)[-1].strip(),""))
            if name=="Мама" and (day-1)%7==6 and home_done.get("week_talk")!=day:
                rows.insert(0,("week_talk","Итоги недели","Мама подводит воскресенье",""))
            if name=="Мама" and home_late==day and home_done.get("mom_worry")!=day:
                rows.insert(0,("mom_worry","Выслушать маму","Она волновалась, что меня не было",""))
            if name=="Артём" and homeroom=="boys":
                rows.append(("hw","Помочь Артёму с уроками","40 мин",home_once("hw")))
            if name=="Миша" and clock<510:
                rows.append(("bag","Собрать Мише рюкзак","15 мин",home_once("bag")))
            elif name=="Миша":
                rows.append(("playkid","Поиграть с Мишей","20 мин   /   рисунок или конструктор",home_once("playkid")))
            if name=="Алина" and homeroom=="mine":
                rows.append(("shelf","Разобрать общую полку","20 мин",home_once("shelf")))
            if name=="Сергей":
                rows.append(("advice","Попросить совета у Сергея","20 мин",home_once("advice")))
        rows.extend(home_extra_rows())
        if homeroom=="hall" and due():
            rows.append(("pay","Погасить долг","До 3 500 ₽ за платёж","Нет денег" if not funds26() else ""))
        return rows

    def regular_actions():
        # Код, действие, результат, причина блокировки.
        if place=="Квартира":
            return family_rows()
        if place in (rentals25[4][0],site39()) and place!=home25():
            return [("estate39","Загородная недвижимость","Покупка, работы и отдых","")]+rows25()
        if place!=home25():
            if places.index(place)>=24: return rows25()
            if places.index(place)>=7: return local24()
        if place == home25():
            return ([("estate39","Дом и участок","Комнаты и работы","")] if lease25>=4 else [])+[
                ("kitchen31","Холодильник и плита","Продукты × %d · меню и питание"%food,""),
                ("wash","Принять душ","30 мин   /   смывает пот",""),
                ("rest","Отдохнуть","1 ч   /   +25 сил",""),
                ("sleep","Лечь спать","До 08:00 следующего дня",""),
                ("pay","Погасить долг","До 3 500 ₽ за платёж","Долгов нет" if not due() else ("Нет денег" if not funds26() else ""))]
        if place == "Кафе":
            study_block=u_required() and clock<840
            open_shift=(840 if u_required() else 540)<=clock<=960
            reason = ("Смена Roadhouse в разделе «Вакансии»" if "city_cafe_waitress" in hired29 or days29.get("city_cafe_waitress")==day else "Подработка после пар, с 14:00" if study_block else
                      "Начало с 09:00 до 16:00" if not open_shift else
                      "Нужно 35 сил" if gl_last < 35 else "Сытость от 25" if fullness < 25 else
                      "Нужен душ" if sweat > 80 else "Настроение от 15" if mood < 15 else "")
            return [("work","Выйти на смену","4 ч   /   +%d ₽" % (1200 if shifts >= 3 else 900),reason),
                    ("lunch","Заказать обед","30 мин   /   220 ₽   /   +65 сытости","Мало денег" if not can_afford26(220) else "")]
        if place == "Магазин":
            return [("browse30","Открыть магазин","Отделы и корзина","" if open30() else "Открыто 08:00–21:00")]
        if place == "Коворкинг":
            return [("desk","Разобрать заказы","1 ч   /   +250 ₽","На сегодня заказы закончились" if used10.get("desk",0)>=4 else "Нужно 15 сил" if gl_last < 15 else "")]
        if place in ("ВДНХ","Арбат"):
            return [("walk","Прогуляться","1 ч   /   отдых на воздухе","")]
        return [("walk","Пройтись у пруда","1 ч   /   отдых на воздухе",""),
                ("sit","Посидеть на скамейке","30 мин   /   +10 сил","")]

    def act(key,bycar=False):
        global day, clock, money, food, gl_last, gl_sleep, fullness, mood, sweat, health, place, shifts, paid, note, strain
        global gigs, last_job, album, album2_28, exhibition28, water, madeup, tab, homeroom, home_done, home_late, class_day, home_sub, home_bath_lock, home_clothes_mode, home_sew_progress, home_sew_done, home_sew_gifts
        if key.startswith("mirror_mk_") and key[-1].isdigit() and stock30("cosmetics")<min(3,int(key[-1])-1):
            note="Не хватает косметики."
            return
        if key in ("wine25","table25"):
            special25(key)
            return
        travel=(drive_time40(key) if bycar else trip24(key)) if key in places else 0
        if bycar and not depart40(key): return
        if key in places:
            if key == place or clock+travel>=1440:
                return
            tab = 0
            place = key
            room35()
            home_sub = ""
            if key=="Квартира":
                homeroom="hall"
                if clock+travel>=home_curfew_limit():
                    home_late=day
                    if home_texted_mom_day!=day:
                        mark_late18()
            dcheck = location_dresscode_check("Квартира" if place==home25() else "club" if venue25() and venue25()[1] in ("club","private") else place)
            mood = clamp(mood + dcheck["mood_mod"])
            note = descriptions[places.index(place)] + (" " + dcheck["reaction"] if place != home25() else "")
            rain30()
        elif key=="pav_sleep43":
            if node41[0]!="HotelRoom" or not occupied43(): return
        elif key=="dorm_sleep":
            if cp_room!="room" or place!="Кампус" or not cp_student(): return
        elif key == "drink":
            pass
        elif key == "wait":
            note = "Посидела полчаса, собираясь с мыслями."
        else:
            if key not in HOME_MODAL_ACTIONS and not any(k == key and not reason for k,title,info,reason in options_here()):
                return
            if key.startswith("room_"):
                home_sub = ""
                homeroom={"room_hall":"hall","room_mine":"mine","room_kitchen":"kitchen","room_living":"living","room_parents":"parents","room_boys":"boys","room_bath":"bath","room_stair":"stair"}[key]
                if homeroom=="bath" and home_bath_always_lock:
                    home_bath_lock = True
                elif homeroom!="bath" and not home_bath_always_lock:
                    home_bath_lock = False
                note={"hall":"Коридор квартиры родителей. "+kin_blurb("hall")+".",
                      "mine":"Моя комната. Две кровати: моя и Алины. "+kin_blurb("mine")+".",
                      "kitchen":"Кухня. На плите чайник, на столе семейная скатерть. "+kin_blurb("kitchen")+".",
                      "living":"Гостиная. Диван напротив телевизора. "+kin_blurb("living")+".",
                      "parents":"Комната мамы и отчима. "+kin_blurb("parents")+".",
                      "boys":"Комната Артёма и Миши. Две кровати, рюкзаки у двери. "+kin_blurb("boys")+".",
                      "bath":"Ванная. На полке мамины баночки и моё полотенце.",
                      "stair":"Лестничная клетка. Пахнет подъездом. Дальше можно выйти во двор."}[homeroom]
                return
        if key in ("home_sub_close","home_sub_kitchen","home_sub_desk","home_sub_living_extra"):
            home_handle_action(key)
            return
        minutes = dict(makeup=3,pav_sleep43=0,dorm_sleep=0,run=60,study=60,party=120,drink=0,gig=120,desk=60,work=240,rest=60,walk=60,pay=0,sleep=0,table=20,dishes=20,laundry=30,tv=30,sofa=30,sew=30,readhome=20,hw=40,playkid=20,bag=15,shelf=20,advice=20,mom_worry=10,yard=0,week_talk=20,snap2=30,exhibit28=120).get(key,30)
        _hm = home_action_minutes(key)
        if _hm is not None:
            minutes = _hm
        if key.startswith("kin") and key[3:].isdigit():
            minutes=15
        if key=="guest25":
            guest=guest25()
            minutes=20
        if key=="laundry" and stock30("tech_washing_machine") and stock30("laundry_soap"): minutes=5
        if travel: minutes=travel
        if key=="enjoy25": minutes=venue25()[4]
        if key=="stay25":
            spend_any26(venue25()[5])
            minutes=0
        if key=="visit24": minutes=60
        if key.startswith("set"):
            minutes = 0
        before10=snap10()
        clock += minutes
        water = clamp(water - minutes//30*4)
        extra(key)
        fullness = clamp(fullness - minutes // 30 * 3)
        sweat = clamp(sweat + sweat30(minutes // 30 * 2))
        if key in places and not bycar:
            gl_last = max(0,gl_last - travel_cost())
        if key == "gig":
            dcheck = location_dresscode_check("Квартира" if place==home25() else "club" if venue25() and venue25()[1] in ("club","private") else place)
            pay = int(round((gig_pay() + (appearance()*2+rating("photoskl") if place=="Арбат" else 0)) * archetype_pay_mult("gig") * dcheck["pay_mult"]))
            money += pay
            gigs += 1
            last_job = day
            gl_last -= 18
            mood = clamp(mood + dcheck["mood_mod"] + check_full_set_bonus()["mood_bonus"])
            note = current_job()[3] + " Получила %d ₽. %s" % (pay, dcheck["reaction"])
        elif key == "desk":
            money += desk_pay()
            gl_last -= 15
            note = "Разобрала заявки для местной студии. Мне перевели %d ₽." % desk_pay()
        elif key == "snap":
            album = album + (place,)
            note = "Сохранила снимок. В альбоме %d из 3." % len(album)
            if len(album) == 3:
                bonus=750+rating("observ")
                money += bonus
                note = "Собрала три снимка Москвы. Редакция районного журнала купила серию за %d ₽! Открылась глава 2 альбома: Смотровая, Парящий мост и Набережная." % bonus
        elif key == "snap2":
            album2_28 = album2_28 + (place,)
            gl_gain("photoskl", 18)
            note = "Снимок для главы 2 сохранён (%d из 3)." % len(album2_28)
            if len(album2_28) == 3:
                bonus2 = 1600 + rating("observ") * 2 + rating("photoskl")
                money += bonus2
                note = "Глава 2 альбома собрана! Гонорар %d ₽. Илья ждёт на Арбате, чтобы открыть совместную фотовыставку." % bonus2
        elif key == "exhibit28":
            exhibition28 = True
            money += 2500
            mood = clamp(mood + 12)
            circle11(3, 8, 6)
            if not met11[5]:
                met11[5] = True
                rel11[5] = 20
            old_i = rel11[5]
            change11(5, 8)
            gl_gain("photoskl", 35)
            report11(5, "Фотовыставка на Арбате", "Совместная выставка «Моя Москва» собрала полный зал. Гонорар +2 500 ₽, известность +6.", old_i)
            note = "Выставка «Моя Москва» на Арбате прошла при полном зале! Гонорар +2 500 ₽, творчество +8, известность +6."
        elif key == "work":
            renpy.store.cafe_day29=day
            tips = cafe_tips()
            dcheck = location_dresscode_check("cafe")
            career_bonus = 200 if active9()==1 and archetype_tier(1)>=3 else 0
            wage = (1200 if shifts >= 3 else 900) + tips + career_bonus
            shifts += 1
            money += wage
            gl_last -= 35
            mood = clamp(mood - 10 + dcheck["mood_mod"])
            note = "Смена закончилась. Заработала %d ₽ (чаевые %d ₽). %s" % (wage, tips, dcheck["reaction"])
            if shifts == 3:
                note += " Теперь я постоянная сменщица. Ставка выросла до 1 200 ₽ плюс чаевые."
        elif key=="lunch":
            spend_any26(220)
            track31("Обед в кафе",8,counted=True,extra=max(0,fullness+65-100)//4)
            fullness=clamp(fullness+65)
            note="Пообедала в кафе."
        elif key == "wash":
            room35()
            shower30()
            madeup = False
            wear13[11]=-1
            sweat = 0
            home_mark_routine("wash")
            note = "Смыла с себя городскую пыль."
        elif key in ("rest","sit"):
            _dbonus = home_decor_bonus() if (key == "rest" and place == "Квартира" and homeroom == "mine") else 0
            gl_last = min(stam_limit(),gl_last + (25+_dbonus+rating("cleaning")//10 if key == "rest" else 10+rating("bushcraft")//10))
            note = "Удалось немного передохнуть." + (" В комнате уютно и спокойно." if _dbonus else "")
        elif key == "walk":
            mood = clamp(mood + 30//(1+used10.get("walk",0)))
            gl_last = max(0,gl_last - 5)
            note = "Свернула с привычного маршрута. Нашла отличное место для прогулок."
        elif key == "pay":
            amount = min(funds26(),due(),3500)
            spend_any26(amount)
            paid += amount
            note = "Перевела хозяйке %d ₽." % amount
        elif key.startswith("kin") and key[3:].isdigit():
            who=int(key[3:])
            if who in kin_present(homeroom):
                old=rel11[who]
                change11(who,1)
                mood=clamp(mood+3)
                report11(who,"Дома",kin_line(people11[who][0]),old)
        elif key=="yard":
            note="Дверь подъезда открыта. Куда идти дальше — на карте Москвы."
        elif key in ("table","dishes","laundry","tv","sofa","sew","readhome","hw","playkid","bag","shelf","advice","mom_worry"):
            home_done[key]=day
            if key in ("table","dishes","laundry"):
                week_home["chores"]=week_home.get("chores",0)+1
                home_mark_routine("chore")
            if key in ("hw","bag","playkid","shelf"):
                week_home["help"]=week_home.get("help",0)+1
            if key=="table":
                names=[people11[i][0] for i in kin_present("kitchen")]
                note="Накрыла на стол."+(" Сели: "+", ".join(names)+"." if names else " Пока одна.")
                for i in kin_present("kitchen"): change11(i,1)
                mood=clamp(mood+3)
            elif key=="dishes":
                dishes30()
                note="Помыла посуду." if not dirty30 else "Помогла семье с посудой. Для своих тарелок нужно средство."
                for i in kin_present("kitchen"):
                    if people11[i][0]=="Мама": change11(i,1)
            elif key=="laundry":
                clean301()
                used_powder30=change30("laundry_soap",-1)
                note="Постирала и развесила вещи на сушилке." + (" Порошок −1." if used_powder30 else "")
            elif key=="tv":
                names=[people11[i][0] for i in kin_present("living")]
                note="Смотрела телевизор."+(" Рядом "+", ".join(names)+"." if names else "")
                mood=clamp(mood+5)
            elif key=="sofa":
                gl_last=min(stam_limit(),gl_last+10)
                note="Подремала на диване."
            elif key=="sew":
                gl_gain("sewng",6)
                home_sew_progress += 1
                if home_sew_progress >= 4:
                    home_sew_progress = 0
                    home_sew_done += 1
                    home_sew_gifts += 1
                    mood = clamp(mood + 8)
                    note = "Вышивка полностью готова! Получилась аккуратная работа — можно подарить кому-то из семьи."
                else:
                    note = "Продвинулась в вышивке (%d/4). На пяльцах всё чётче виден узор." % home_sew_progress
                for i in kin_present("mine"):
                    if people11[i][0]=="Алина": change11(i,1)
            elif key=="readhome":
                gl_gain("intel",4)
                note="Полистала книги в комнате родителей."
            elif key=="hw":
                gl_gain("intel",8)
                note="Разобрали с Артёмом задачу. Он дописал сам."
                for i in kin_present("boys"):
                    if people11[i][0]=="Артём": change11(i,1)
            elif key=="playkid":
                gl_gain("thiefskls",5)
                strain=clamp(strain-rating("thiefskls")//25)
                mood=clamp(mood+6)
                note="Миша строил из конструктора дом и оставил мне башню."
                for i in kin_present(homeroom):
                    if people11[i][0]=="Миша": change11(i,1)
            elif key=="bag":
                note="Сложила Мише в рюкзак тетради и яблоко."
                for i in kin_present(homeroom):
                    if people11[i][0]=="Миша": change11(i,1)
            elif key=="shelf":
                note="Разложили с Алиной книги: её стопка слева, моя справа."
                for i in kin_present("mine"):
                    if people11[i][0]=="Алина": change11(i,1)
            elif key=="advice":
                mood=clamp(mood+2)
                note="Сергей выслушал и сказал разобраться с деньгами до выходных, а не в последний вечер."
                for i in kin_present(homeroom):
                    if people11[i][0]=="Сергей": change11(i,1)
            elif key=="mom_worry":
                if home_texted_mom_day == day - 1:
                    strain=clamp(strain+1)
                    note="Мама кивает: «Хорошо, что вчера написала, я меньше волновалась. Но всё равно старайся приходить пораньше»."
                else:
                    strain=clamp(strain+4)
                    note="Мама ждала. Просит в следующий раз написать или позвонить, если задерживаюсь."
                for i in kin_present(homeroom):
                    if people11[i][0]=="Мама": change11(i,1)
        elif key=="week_talk":
            home_done["week_talk"]=day
            if week_score()>=6:
                mood=clamp(mood+4)
                note="Мама улыбается. «Вижу, что ты и учишься, и дома не пропадаешь». Деньги будут в понедельник."
                for i in kin_present(homeroom):
                    if people11[i][0]=="Мама": change11(i,1)
            elif week_score()>=2:
                note="Мама кивает. «Нормальная неделя. Деньги дам утром в понедельник»."
            else:
                strain=clamp(strain+3)
                note="Мама говорит спокойно и строго. «Пары пропущены, по дому тихо. Так дальше не выйдет»."
        else:
            home_handle_action(key)
        if key=="guest25": nearby25(guest)
        if key=="enjoy25": enjoy25()
        gl_tick("party" if key=="enjoy25" and venue25()[1] in ("club","private") else key,minutes,before10)
        public11(key)
        if travel:
            arrival24()
            outside301()
            if bycar:
                note=("За рулём · %d мин · осталось %d л. "%(travel,fuel40))+("Нужен ремонт. " if wreck40 else "")+note
                receipt40("Поездка · %s · %d мин · −1 л."%(place,travel))
        if key=="visit24": visit24()
        h_ms=sync_housing_milestones28()
        if h_ms: note=(note+" "+h_ms).strip()
        if key in ("sleep","stay25","dorm_sleep","pav_sleep43") or clock >= 1440:
            previous=place
            nightly27=rent26(lease25)
            evening_note=note
            note = "Я проснулась на своей кровати. Рядом вторая — Алины." if lease25==0 and key=="sleep" else "Я проснулась дома." if key == "sleep" else "Уже полночь. Я вернулась в комнату и уснула. Утром снова за дела."
            if key=="dorm_sleep": note="Утро в общежитии."
            elif key in ("stay25","pav_sleep43"): note="Утро в отеле."
            elif key=="enjoy25": note=evening_note+" Утром я дома."
            water = clamp(water - 15)
            madeup = False
            wear13[11]=-1
            tab = 0
            past9.pop(0)
            past9.append(tuple(inclinations))
            if lease25==0 and u_required() and class_day!=day:
                week_home["skip"]=week_home.get("skip",0)+1
            if lease25==0 and not (key=="sleep" and previous=="Квартира"):
                mark_late18()
            clear301()
            day += 1
            if u_weekday()==0: offers40.clear()
            u_advance()
            clock = home_alarm_next(day) if (lease25==0 and key=="sleep") else 480
            home_sub = ""
            home_bath_lock = home_bath_always_lock
            home_clothes_mode = False
            morning37()
            complete39()
            reader_day38()
            expire38()
            power35()
            bill33()
            renew35()
            place = previous if key in ("stay25","dorm_sleep","pav_sleep43") else home25()
            if lease25==0 and key not in ("stay25","dorm_sleep","pav_sleep43"):
                homeroom="mine"
            if lease25==0:
                talked=home_done.get("mom_worry")==day-1
                if not (key=="sleep" and previous=="Квартира"):
                    home_late=day
                    note+=" Мама ждала и волновалась."
                elif home_late==day-1 and not talked:
                    home_late=day
            if (day-1)%7==0:
                if lease25==0:
                    money+=week_pay()
                    if home_done.get("week_talk")==day-1:
                        note+=" Мама оставляет %d ₽, как договаривались в воскресенье."%week_pay()
                    else:
                        note+=" "+week_line()
                        if week_score()<2: strain=clamp(strain+3)
                        elif week_score()>=6: mood=clamp(mood+3)
                week_home["chores"]=week_home["help"]=week_home["late"]=week_home["class"]=week_home["skip"]=0
            health=clamp(health+(3+rating("medcn")//20 if water>0 and fullness>0 else -4))
            # Аренда списывается до ночных расчётов, чтобы due() не считал новый счёт долгом.
            settle25(nightly27)
            before_night=snap10()
            gl_reset()
            fullness = clamp(fullness - 15)
            sweat = clamp(sweat + 10)
            rollover11()
            previous_mass31=mass12
            night10(before_night)
            settle_food31(previous_mass31)
            cityday24()
            morning23()
            household_day27()
            note+=" "+bodymsg
            if bioPhase()==0: note+=" "+care_status301()
            if key=="stay25":
                sweat=0
                if places.index(place)==35: restore31("Завтрак в отеле",45,0,0,0,4)
            elif key=="sleep":
                mood=clamp(mood+rentals25[lease25][4]+(len(home_decor)+(2 if home_alina_quiet else 0) if lease25==0 else 0))
                if lease25==0:
                    if clock < 450:
                        gl_sleep = clamp(gl_sleep - 5)
                    elif clock >= 540:
                        gl_sleep = clamp(gl_sleep + 3)
            tick26()
            if not food and money < 220 and fullness < 35:
                food = 1
                note += " Соседка оставила мне завтрак."

label start:
    call screen editor
    $ settle()
    $ seed_reader38()
    $ setup_kitchen31()
    jump daily

label daily:
    $ renpy.retain_after_load()
    call screen city
    if _return=="kitchen31":
        jump home_kitchen31
    if _return in ("bag30","browse30"):
        $ cart30.clear()
        $ receipt30=""
        call screen shop30(_return=="browse30" and open30())
        if _return=="kitchen31":
            jump home_kitchen31
        if _return=="travel":
            $ act("Магазин")
            call screen shop30(open30())
        $ cart30.clear()
        jump daily
    if _return=="university27":
        jump university27
    if _return in ("economy26","estate39"):
        call screen economy26(6 if _return=="estate39" else 0)
        if _return=="garage40":
            jump garage_loop40
        if _return in places:
            $ act(_return)
        if _return!="rent":
            jump daily
        call screen housing25
        if _return!="back25":
            $ move25(_return)
        jump daily
    if _return=="housing25":
        call screen housing25
        if _return!="back25":
            $ move25(_return)
        jump daily
    if _return=="dating25":
        call screen dating25
        if _return!="back25":
            $ selected11=_return
            $ socialpage=1
            jump social_loop
        jump daily
    if _return=="shop25":
        call screen boutique25
        jump daily
    if _return=="table25":
        $ act("table25")
        if open_date20():
            $ mindpage=2
            jump mind_loop
        jump daily
    if _return=="map24":
        jump route_map40
    if _return=="news24":
        call screen news24
        jump daily
    if _return=="near24":
        $ selected11=nearby24
        $ socialpage=0
        jump social_loop
    if _return == "body12":
        jump body_loop
    if _return == "social":
        $ socialpage=0
        jump social_loop
    if _return == "mind":
        jump mind_loop
    if _return == "academy":
        jump academy_loop
    if _return == "open_diary":
        $ mindpage = 0
        jump mind_loop
    if _return == "home_mirror":
        call screen home_mirror
        if _return and _return != "back":
            $ act(_return)
        jump daily
    if _return == "home_laptop":
        call screen home_laptop
        if _return == "economy26":
            call screen economy26
            if _return=="garage40":
                jump garage_loop40
            if _return in places:
                $ act(_return)
            if _return == "rent":
                call screen housing25
                if _return != "back25":
                    $ move25(_return)
        elif _return == "housing25":
            call screen housing25
            if _return != "back25":
                $ move25(_return)
        elif _return == "mind":
            jump mind_loop
        elif _return and _return != "back":
            $ act(_return)
        jump daily
    if _return == "home_alarm":
        call screen home_alarm
        jump daily
    if _return == "home_routine":
        call screen home_routine
        jump daily
    $ act(_return)
    jump daily

label academy_loop:
    call screen academy
    if _return == "back":
        jump daily
    $ academy_action(*_return)
    jump academy_loop

label mind_loop:
    call screen mind10
    if _return=="back":
        jump daily
    $ decide10(_return)
    jump mind_loop

label social_loop:
    call screen social11
    if _return=="back":
        jump daily
    if _return=="mind":
        $ mindpage=2
        jump mind_loop
    if isinstance(_return, tuple) and _return[0]=="goto_npc":
        $ act(_return[1])
        jump social_loop
    if isinstance(_return, tuple) and _return[0]=="mail23":
        $ respond23(_return[1],_return[2])
        if open_date20() and _return[2]=="date":
            $ mindpage=2
            jump mind_loop
        jump social_loop
    $ socialact(selected11,_return)
    jump social_loop

label body_loop:
    call screen body12
    if _return=="back":
        jump daily
    if _return=="people":
        $ socialpage=0
        jump social_loop
    if _return=="dating":
        $ mindpage=2
        jump mind_loop
    $ bodyact(_return)
    jump body_loop


label home_kitchen31:
    $ room35()
    $ kitchen_note31=""
    call screen kitchen31("home")
    jump daily
