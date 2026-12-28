# Расширенные бытовые механики квартиры родителей (строго семейный быт, 100% совместимость сохранений).

default home_bath_lock = False
default home_bath_always_lock = False
default home_cooked = 0
default home_lunch_bag = 0
default home_alarm_weekday = 480
default home_alarm_weekend = 540
default home_sew_progress = 0
default home_sew_done = 0
default home_sew_gifts = 0
default home_alina_quiet = False
default home_alina_private_until = 0
default home_drawer_cash = 0
default home_drawer_notes = []
default home_decor = []
default home_texted_mom_day = 0
default home_late_pass_week = -1
default home_style_reacted = {}
default home_style_snapshot = ()
default home_routine_day = 0
default home_routine_marks = []
default home_knocked = {}
default home_freelance_day = 0
default home_freelance_count = 0
default home_shop_mom_week = -2
default home_guest_day = 0
default home_holiday_done = []
default home_clothes_mode = False
default home_sub = ""
default home_mirror_dest = "university"

define PARENTS_HOME_BGS = {
    "hall": "art/parents_home/bg_hall.webp",
    "mine": "art/parents_home/bg_mine.webp",
    "boys": "art/parents_home/bg_boys.webp",
    "kitchen": "art/parents_home/bg_kitchen.webp",
    "living": "art/parents_home/bg_living.webp",
    "parents": "art/parents_home/bg_parents.webp",
    "bath": "art/parents_home/bg_bath.webp",
    "stair": "art/parents_home/bg_stair.webp",
}

define HOME_MODAL_ACTIONS = ("mirror_hair","mirror_mk_2","mirror_mk_3","mirror_mk_6","mirror_mk_7","mirror_mk_off","mirror_home_toggle","pack_lunch","laptop_course","laptop_freelance","text_mom_late","mom_curfew_deal")

define HOME_DECOR_CATALOG = (
    ("lamp", "Тёплая настольная лампа", 950, "+2 сил к отдыху и +1 к настроению утром"),
    ("plants", "Комнатные растения на подоконник", 750, "+2 сил к отдыху и свежесть в комнате"),
    ("shelf", "Полка для книг и мелочей", 1200, "+2 сил к отдыху и порядок у стола"),
)

define HOME_MOM_CHORES = (
    ("Помыть пол в квартире", "Вымыла полы в коридоре и на кухне. В квартире пахнет свежестью."),
    ("Погладить бельё", "Перегладила стопку чистого белья и аккуратно сложила на полку."),
    ("Сходить за продуктами для дома", "Сбегала в ближайший магазин по маминому списку и разобрала пакеты."),
    ("Сходить в аптеку по списку", "Зашла в аптеку за витаминами и пластырем для домашней аптечки."),
)

define HOME_HOLIDAYS = {
    14: ("День рождения Миши", "Семья собралась за тортом со свечами. Миша загадал желание и показал всем свои новые рисунки."),
    28: ("Семейный вечер воспоминаний", "Достали старые фотоальбомы, пили чай с пирогом и долго смеялись над детскими снимками."),
    42: ("Праздничный ужин", "Накрыли большой стол в гостиной, Сергей сказал тёплый тост, а мама испекла фирменный пирог."),
}

init python:
    def parents_home_bg(room=None):
        if lease25 != 0 or place != "Квартира":
            return None
        key = room if room is not None else homeroom
        path = PARENTS_HOME_BGS.get(key)
        if path and renpy.loadable(path):
            return path
        return None

    def home_now_abs():
        return day * 1440 + clock

    def home_time_str(mins):
        return "%02d:%02d" % divmod(mins, 60)

    def home_alarm_next(next_day=None):
        d = (day + 1) if next_day is None else next_day
        is_wd = (d - 1) % 7 < 5
        return home_alarm_weekday if is_wd else home_alarm_weekend

    def home_curfew_limit():
        wk = (day - 1) // 7
        is_weekend_eve = (day - 1) % 7 in (4, 5, 6)
        if is_weekend_eve and home_late_pass_week == wk:
            return 1410  # 23:30 по договорённости с мамой
        return 1320      # 22:00 обычный режим

    def home_decor_bonus():
        return len(home_decor) * 2

    def home_weather_line():
        pool = (
            "Прохладно и ясно (+12°C) — лёгкая куртка или тренч подойдут отлично.",
            "Переменная облачность (+15°C) — комфортно в повседневном комплекте.",
            "Ветрено и пасмурно (+9°C) — лучше накинуть верхнюю одежду.",
            "Солнечно и тепло (+19°C) — можно выйти без тяжёлой куртки.",
            "Моросит дождь (+11°C) — пригодится закрытая обувь и куртка.",
        )
        return pool[(day * 3 + (day // 7)) % len(pool)]

    def home_mark_routine(step):
        global home_routine_day, home_routine_marks
        if home_routine_day != day:
            home_routine_day = day
            home_routine_marks = []
        if step not in home_routine_marks:
            home_routine_marks.append(step)

    def home_has_routine(step):
        return home_routine_day == day and step in home_routine_marks

    def home_bath_busy_who():
        if homeroom == "bath":
            return ""
        if weekday18():
            if 430 <= clock < 455:
                return "Сергей"
            if 490 <= clock < 510:
                return "Алина"
            if 1275 <= clock < 1295:
                return "Мама"
        else:
            if 545 <= clock < 570:
                return "Алина"
            if 585 <= clock < 605:
                return "Мама"
        return ""

    def home_room_needs_knock(room):
        if room not in ("parents", "boys"):
            return False
        if not kin_present(room):
            return False
        last_k = home_knocked.get(room, -9999)
        return home_now_abs() - last_k > 30

    def home_mom_idx():
        for i, p in enumerate(people11):
            if p[0] == "Мама":
                return i
        return 0

    def home_kin_idx(name):
        for i, p in enumerate(people11):
            if p[0] == name:
                return i
        return -1

    def home_mom_chore():
        return HOME_MOM_CHORES[(day - 1) % len(HOME_MOM_CHORES)]

    def home_mirror_wear():
        r = list(wear13)
        if not madeup:
            r[11] = -1
        return r

    def home_style_changed_text():
        global home_style_snapshot
        cur = (wear13[10], wear13[11], bool(madeup), mv3_face_piercing)
        prev = home_style_snapshot
        home_style_snapshot = cur
        if not prev or len(prev) != 4:
            return ""
        diffs = []
        if cur[0] != prev[0]:
            diffs.append("причёску")
        if cur[3] != prev[3] and cur[3]:
            diffs.append("пирсинг")
        elif cur[2] and (cur[1] != prev[1] or not prev[2]):
            diffs.append("макияж")
        return diffs[0] if diffs else ""

    def home_family_style_reaction(name):
        if home_style_reacted.get(name) == day:
            return ""
        home_style_reacted[name] = day
        changed = home_style_changed_text()
        if changed == "пирсинг":
            return {
                "Мама": "Мама внимательно смотрит на новый пирсинг: «Главное — обрабатывай, чтобы не воспалилось. Хотя смотрится смело».",
                "Сергей": "Сергей усмехается: «Новый пирсинг? Ну, молодёжная мода, лишь бы на парах не придирались».",
                "Алина": "Алина приглядывается к пирсингу: «Ого, тебе реально идёт! Очень аккуратно смотрится».",
                "Артём": "Артём ухмыляется: «Ничего себе, пирсинг! В школе бы точно все обернулись».",
                "Миша": "Миша удивлённо показывает пальцем: «У тебя блестяшка на лице! Красивая».",
            }.get(name, "")
        if changed == "причёску":
            return {
                "Мама": "Мама поправляет прядь: «Новая причёска тебя очень освежает».",
                "Сергей": "Сергей кивает: «Аккуратная укладка, сразу собранный вид».",
                "Алина": "Алина одобрительно кивает: «Классная укладка! Покажешь потом, как делала?».",
                "Артём": "Артём бросает взгляд: «О, причёску сменила? Неплохо».",
                "Миша": "Миша улыбается: «Ты как из кино с новой причёской!».",
            }.get(name, "")
        if changed == "макияж":
            return {
                "Мама": "Мама замечает макияж: «Аккуратно накрасилась, только вечером не забудь смыть перед сном».",
                "Сергей": "Сергей говорит коротко: «Выглядишь собранно, удачного дня».",
                "Алина": "Алина оценивает макияж: «Тон лёг ровно, мне нравится этот оттенок».",
                "Артём": "Артём усмехается: «Долго у зеркала стояла? Но вышло нормально».",
                "Миша": "Миша спрашивает: «Ты сегодня на праздник идёшь? Очень красиво».",
            }.get(name, "")
        # Реакция на активный архетип (8 актуальных архетипов: Bimbo, Prep, Prude, Punk, Goth, Slut, Domina, Alt)
        ai = active_archetype_info()
        akey = ai["key"] if ai else ""
        if not akey:
            return ""
        reactions = {
            "Мама": {
                "Prude": "Мама довольна: «Очень опрятный и скромный образ — приятно посмотреть».",
                "Prep": "Мама улыбается: «В таком виде хоть сразу на защиту диплома, очень аккуратно».",
                "Bimbo": "Мама качает головой с улыбкой: «Ярко и нарядно, только накинь что-нибудь потеплее на улицу».",
                "Punk": "Мама вздыхает: «Бунтарский стиль... Главное, чтобы тебе было удобно и не холодно».",
                "Goth": "Мама спрашивает: «Опять всё чёрное? Но сидит аккуратно, не спорю».",
                "Slut": "Мама хмурится: «Смелый наряд для города. Подумай, удобно ли будет в транспорте».",
                "Domina": "Мама удивляется: «Очень строгий и эффектный образ — прямо взрослая совсем».",
                "Alt": "Мама кивает: «Современный городской стиль, мне нравится, как всё сочетается».",
            },
            "Сергей": {
                "Prep": "Сергей одобрительно кивает: «Деловой вид — сразу видно, человек при деле».",
                "Prude": "Сергей говорит спокойно: «Сдержанно и по погоде, правильный выбор».",
                "Domina": "Сергей замечает: «Серьёзный стиль, с таким видом спорить не захочется».",
                "Alt": "Сергей кивает: «Удобная одежда на каждый день — практично».",
            },
            "Алина": {
                "Bimbo": "Алина смеётся: «Яркий образ! Если хочешь, могу одолжить заколку в тон».",
                "Prep": "Алина оценивает: «Очень чистый преппи-силуэт, прям журнальный лук».",
                "Goth": "Алина кивает: «Тёмная палитра тебе идёт, контрастно смотрится».",
                "Punk": "Алина ухмыляется: «Дерзко! Сразу видно характер».",
                "Alt": "Алина улыбается: «Классное сочетание вещей, очень в духе Москвы».",
            },
            "Артём": {
                "Punk": "Артём хмыкает: «Рокерский прикид, респект».",
                "Goth": "Артём подшучивает: «Ты сегодня в режиме тёмного кино? Но смотрится круто».",
                "Bimbo": "Артём усмехается: «Сразу видно, что ты долго собиралась перед зеркалом».",
                "Prep": "Артём подкалывает: «О, отличница на связи! Выглядишь как староста группы».",
            },
            "Миша": {
                "Bimbo": "Миша радостно говорит: «Я тебя нарисую в этом наряде, он самый яркий!».",
                "Goth": "Миша спрашивает: «Ты как героиня из комикса в чёрном! Можно нарисовать?».",
                "Prude": "Миша улыбается: «Ты сегодня такая уютная, давай потом порисуем вместе».",
            },
        }
        return reactions.get(name, {}).get(akey, "")

    def home_friend_candidates():
        res = []
        for i, p in enumerate(people11):
            if kin11(i):
                continue
            if met11[i] and rel11[i] >= 40 and i not in fights11:
                res.append(i)
        return res

    def home_mom_shop_item():
        # Подбираем существующую некупленную не-VIP вещь из raw15 без изменения индексов каталога.
        for j, r in enumerate(raw15):
            if j in owned15:
                continue
            if j in vip_items15:
                continue
            if r[1] in (0, 1, 2, 3, 6, 9) and 0 < r[4] <= 900:
                return j
        for j, r in enumerate(raw15):
            if j not in owned15 and j not in vip_items15 and r[1] in (0, 1, 2, 3, 6, 9):
                return j
        return -1

    def home_sub_rows():
        back_sub = ("home_sub_close", "← Назад в комнату", room_title(), "")
        if home_sub == "kitchen":
            hot_why = "" if home_cooked > 0 else "Сначала приготовить"
            snack_why = "На сегодня хватит" if home_done.get("snack_cnt_day") == day and home_done.get("snack_cnt", 0) >= 2 else ""
            tea_why = "На сегодня хватит" if home_done.get("tea_cnt_day") == day and home_done.get("tea_cnt", 0) >= 3 else ""
            coffee_why = "На сегодня хватит" if used10.get("coffee12", 0) >= hlimit12[3] else ""
            bag_why = "Уже собран" if home_lunch_bag > 0 or stock30("food_sandwich") else ("" if (food > 0 or home_cooked > 0) else "Нет продуктов")
            is_bfast = 420 <= clock < 570
            is_dinner = 1080 <= clock < 1230
            meal_slot = "bfast" if is_bfast else "dinner" if is_dinner else ""
            fam_k = kin_present("kitchen")
            meal_why = (
                "Завтрак 07:00–09:30, ужин 18:00–20:30" if not meal_slot else
                "На кухне сейчас никого из семьи" if not fam_k else
                "Уже ели вместе" if home_done.get("fam_" + meal_slot) == day else ""
            )
            meal_title = "Семейный завтрак" if is_bfast else "Семейный ужин"
            return [
                ("kitchen31","Холодильник и плита","Размер порции, готовка и дневник",""),
                ("eat_hot", "Поесть горячего (%d порц.)" % home_cooked, "25 мин  /  +60 сытости  /  +6 настроения", hot_why),
                ("snack_quick", "Быстрый перекус", "10 мин  /  +18 сытости", snack_why),
                ("drink_tea", "Заварить чай", "10 мин  /  +30 воды  /  −4 напряжения", tea_why),
                ("drink_coffee", "Сварить кофе", "15 мин  /  +10 сил  /  лимит кофе %d/%d" % (used10.get("coffee12", 0), hlimit12[3]), coffee_why),
                ("pack_lunch", "Собрать перекус и воду с собой", "10 мин  /  пригодится вне дома", bag_why),
                ("family_meal", meal_title, "35 мин  /  +55 сытости  /  разговор с семьёй", meal_why),
                back_sub,
            ]
        if home_sub == "desk":
            study_cnt = home_done.get("desk_study_cnt", 0) if home_done.get("desk_study_day") == day else 0
            study_why = "На сегодня хватит" if study_cnt >= 2 else ("Нужно 8 сил" if gl_last < 8 else "")
            refl_why = "Доступно вечером, с 20:00" if clock < 1200 else home_once("bed_reflect")
            alina_here = any(people11[i][0] == "Алина" for i in kin_present("mine"))
            priv_why = "Алины сейчас нет в комнате" if not alina_here else home_once("alina_privacy")
            rows = [
                ("desk_study", "Заниматься за столом", "50 мин  /  интеллект и подготовка к экзаменам", study_why),
                ("open_diary", "Открыть дневник и цели", "Перейти к записям (психология)", ""),
                ("bed_reflect", "Размышления перед сном", "15 мин  /  −6 напряжения  /  связь с желанием", refl_why),
                ("alina_quiet_toggle", "Тишина и свет с Алиной: " + ("договорились" if home_alina_quiet else "обычно"), "Спокойный вечерний режим в комнате", ""),
                ("alina_privacy", "Попросить Алину оставить комнату на час", "5 мин  /  уединиться для учёбы или отдыха", priv_why),
            ]
            if alina_here:
                rows.append(("alina_hair", "Посоветоваться с Алиной по укладке", "25 мин  /  волосы 100  /  уход и дружба", home_once("alina_hair")))
            rows.append(back_sub)
            return rows
        if home_sub == "living_extra":
            is_sun = (day - 1) % 7 == 6
            is_we = not weekday18()
            sun_why = "По воскресеньям, 17:00–21:00" if not (is_sun and 1020 <= clock <= 1260) else home_once("sun_dinner")
            fam_liv = kin_present("living")
            bg_why = "Нужны хотя бы двое из семьи в гостиной" if len(fam_liv) < 2 else home_once("board_games")
            sergei_home = any(kin_present(r) and any(people11[i][0] == "Сергей" for i in kin_present(r)) for r in ("living", "kitchen", "hall", "parents"))
            rep_why = "Сергей сейчас на работе" if not sergei_home else home_once("repair_sergei")
            mom_near = any(people11[i][0] == "Мама" for i in kin_present("kitchen") + kin_present("living") + kin_present("hall"))
            cookm_why = "Нужно 2 продукта" if food<2 else "Нет места для двух порций" if home_cooked>4 else "Мамы сейчас нет рядом" if not mom_near else home_once("cook_mom")
            walk_why = "По выходным, 10:00–18:00" if not (is_we and 600 <= clock <= 1080) else home_once("family_walk")
            cands = home_friend_candidates()
            guest_why = (
                "Нет близких друзей (нужна дружба от 40)" if not cands else
                "С 14:00 до 20:00" if not (840 <= clock <= 1200) else
                "Уже звали гостей сегодня" if home_guest_day == day else ""
            )
            rows = [
                ("tv_fun", "ТВ · Развлекательная передача", "30 мин  /  +7 настроения  /  семья рядом", home_once("tv")),
                ("tv_doc", "ТВ · Документальный фильм", "30 мин  /  +интеллект  /  семья рядом", home_once("tv")),
                ("sun_dinner", "Воскресный семейный ужин", "45 мин  /  +60 сытости  /  вся семья", sun_why),
                ("board_games", "Настольные игры с семьёй", "40 мин  /  +9 настроения  /  отношения", bg_why),
                ("repair_sergei", "Помочь Сергею с мелким ремонтом", "35 мин  /  навык и помощь по дому", rep_why),
                ("cook_mom", "Готовить вместе с мамой", "40 мин  /  −2 продукта, +2 порции", cookm_why),
                ("family_walk", "Семейная прогулка", "50 мин  /  +10 настроения  /  выходные", walk_why),
                ("invite_friend", "Пригласить друга в гости", "50 мин  /  чай в гостиной с согласия родителей", guest_why),
            ]
            if day in HOME_HOLIDAYS and day not in home_holiday_done:
                htitle, _ = HOME_HOLIDAYS[day]
                rows.insert(0, ("family_holiday", "Праздник · " + htitle, "1 ч  /  особый семейный вечер", ""))
            rows.append(back_sub)
            return rows
        return [back_sub]

    def home_extra_rows():
        # Добавляет компактные точки входа в обновлённые механики для текущей комнаты.
        rows = []
        if homeroom == "hall":
            rows.append(("home_mirror", "Зеркало и сборы у двери", "Образ v15, макияж, дресс-код и перекус", ""))
            mom_i = home_mom_idx()
            chore_title, _ = home_mom_chore()
            if any(people11[i][0] == "Мама" for i in kin_present("hall") + kin_present("kitchen") + kin_present("living")):
                rows.append(("mom_chore", "Поручение мамы · " + chore_title, "25 мин  /  в зачёт дел недели", home_once("mom_chore")))
                wk = (day - 1) // 7
                if (not weekday18()) and rel11[mom_i] >= 80 and wk >= home_shop_mom_week + 2 and home_mom_shop_item() >= 0:
                    rows.append(("mom_shopping", "Совместный шопинг с мамой", "1 ч  /  новая вещь в гардероб", ""))
            rows.append(("home_routine", "Чек-лист рутины", "Утренние и вечерние шаги на сегодня", ""))
        elif homeroom == "bath":
            rows.append(("bath_warm", "Тёплая ванна", "35 мин  /  снимает пот  /  +10 настр.  /  −8 напряж.", home_once("bath_warm")))
            rows.append(("bath_rinse", "Быстрое умывание", "10 мин  /  −25 пота  /  не смывает макияж", ""))
            unm_why = "" if (madeup or wear13[11] >= 0) else "Макияжа нет"
            rows.append(("bath_unmakeup", "Снять макияж", "5 мин  /  очистить лицо", unm_why))
            lock_state = "всегда закрыта" if home_bath_always_lock else ("закрыта" if home_bath_lock else "открыта")
            rows.append(("bath_lock_toggle", "Защёлка на дверь · " + lock_state, "Нажмите, чтобы переключить режим", ""))
        elif homeroom == "kitchen":
            rows.append(("home_sub_kitchen", "Плита, холодильник и семейный стол", "Готовка, перекус, чай/кофе, с собой (%d гор.)" % home_cooked, ""))
        elif homeroom == "mine":
            rows.append(("home_sub_desk", "Письменный стол и комната с Алиной", "Учёба, дневник, размышления, тишина", ""))
            rows.append(("home_laptop", "Ноутбук", "Курсы, домашний фриланс, банк, жильё, маме", ""))
            rows.append(("home_alarm", "Будильник, личный ящик и уют", "Подъём %s / %s  ·  декор %d/3" % (home_time_str(home_alarm_weekday), home_time_str(home_alarm_weekend), len(home_decor)), ""))
            rows.append(("home_routine", "Чек-лист рутины", "Порядок утренних и вечерних сборов", ""))
        elif homeroom == "living":
            rows.append(("home_sub_living_extra", "Телевизор, выходные и гости", "Выбор передачи, игры, ужин, помощь дома", ""))
        elif homeroom == "boys":
            if any(people11[i][0] in ("Артём", "Миша") for i in kin_present("boys")):
                rows.append(("bros_games", "Игры / футбол с Артёмом и Мишей", "35 мин  /  +8 настроения  /  отношения", home_once("bros_games")))
        # Подарить готовую вышивку любому присутствующему члену семьи
        if home_sew_gifts > 0 and kin_present(homeroom):
            who_i = kin_present(homeroom)[0]
            rows.append(("gift_sew_%d" % who_i, "Подарить вышивку · " + people11[who_i][0], "10 мин  /  готовая работа (%d шт.)" % home_sew_gifts, ""))
        return rows

    def home_action_minutes(key):
        if key.startswith("gift_sew_"):
            return 10
        return {
            "bath_warm": 35,
            "bath_rinse": 10,
            "bath_unmakeup": 5,
            "bath_lock_toggle": 0,
            "eat_hot": 25,
            "snack_quick": 10,
            "drink_tea": 10,
            "drink_coffee": 15,
            "pack_lunch": 10,
            "eat_bag": 10,
            "family_meal": 35,
            "desk_study": 50,
            "bed_reflect": 15,
            "alina_quiet_toggle": 0,
            "alina_privacy": 5,
            "alina_hair": 25,
            "laptop_course": 45,
            "laptop_freelance": 60,
            "tv_fun": 30,
            "tv_doc": 30,
            "sun_dinner": 45,
            "board_games": 40,
            "repair_sergei": 35,
            "cook_mom": 40,
            "family_walk": 50,
            "invite_friend": 50,
            "family_holiday": 60,
            "mom_chore": 25,
            "mom_shopping": 60,
            "bros_games": 35,
            "text_mom_late": 5,
            "mom_curfew_deal": 10,
            "mirror_hair": 10,
            "mirror_mk_2": 3,
            "mirror_mk_3": 5,
            "mirror_mk_6": 10,
            "mirror_mk_7": 10,
            "mirror_mk_off": 5,
            "mirror_home_toggle": 5,
            "knock_parents": 5,
            "knock_boys": 5,
        }.get(key, None)

    def home_handle_action(key):
        global food, fullness, mood, sweat, water, gl_last, gl_sleep, gl_hair, gl_skin, strain, madeup, cosmetic9, note, money
        global home_bath_lock, home_bath_always_lock, home_cooked, home_lunch_bag, home_sew_progress, home_sew_done, home_sew_gifts
        global home_alina_quiet, home_alina_private_until, home_texted_mom_day, home_late_pass_week, home_freelance_day, home_freelance_count
        global home_shop_mom_week, home_guest_day, home_clothes_mode, home_sub

        if key == "home_sub_close":
            home_sub = ""
            return True
        if key == "home_sub_kitchen":
            home_sub = "kitchen"
            note = "На кухне: плита, холодильник, чайник и семейный стол."
            return True
        if key == "home_sub_desk":
            home_sub = "desk"
            note = "Письменный стол у окна. Рядом учебники и тетради."
            return True
        if key == "home_sub_living_extra":
            home_sub = "living_extra"
            note = "Гостиная: телевизор, настольные игры и планы на выходные."
            return True

        if key == "knock_parents":
            home_knocked["parents"] = home_now_abs()
            note = "Я постучала в дверь родителей. «Заходи, открыто», — ответили изнутри. Теперь можно войти."
            return True
        if key == "knock_boys":
            home_knocked["boys"] = home_now_abs()
            note = "Я постучала в комнату братьев. «Да-да, заходи!» — крикнул Артём. Теперь можно войти."
            return True

        if key == "bath_warm":
            shower30()
            home_done["bath_warm"] = day
            sweat = 0
            gl_hair = 100
            madeup = False
            cosmetic9 = 1
            wear13[11] = -1
            mood = clamp(mood + 10)
            strain = clamp(strain - 8)
            home_mark_routine("wash")
            home_mark_routine("unmakeup")
            note = "Полежала в тёплой ванне с пеной. Усталость и напряжение заметно отступили."
            return True
        if key == "bath_rinse":
            sweat = max(0, sweat - 25)
            gl_skin = clamp(gl_skin + 3)
            home_mark_routine("wash")
            note = "Быстро умылась прохладной водой, аккуратно сохранив макияж."
            return True
        if key == "bath_unmakeup":
            madeup = False
            cosmetic9 = 1
            wear13[11] = -1
            gl_skin = clamp(gl_skin + 4)
            home_mark_routine("unmakeup")
            note = "Сняла макияж мицеллярной водой и умылась. Кожа дышит."
            return True
        if key == "bath_lock_toggle":
            if not home_bath_lock and not home_bath_always_lock:
                home_bath_lock = True
                note = "Закрыла ванную на защёлку на этот раз."
            elif home_bath_lock and not home_bath_always_lock:
                home_bath_always_lock = True
                note = "Включила привычку всегда закрывать дверь ванной на защёлку."
            else:
                home_bath_lock = False
                home_bath_always_lock = False
                note = "Отключила автоматическую защёлку в ванной."
            return True

        if key == "eat_hot":
            if home_cooked > 0:
                home_cooked -= 1
                track31("Горячее из семейного запаса",8,extra=max(0,fullness-40)//4)
                fullness = clamp(fullness + 60)
                mood = clamp(mood + 6)
                strain = clamp(strain - 3)
                home_mark_routine("bfast" if clock < 720 else "dinner")
                comp = [people11[i][0] for i in kin_present("kitchen")]
                if comp:
                    for i in kin_present("kitchen"):
                        change11(i, 1)
                    note = "Поела горячего вместе с семьёй (%s). Очень вкусно и тепло." % (", ".join(comp))
                else:
                    note = "Поела горячей домашней еды. Сразу стало спокойнее."
            return True
        if key == "snack_quick":
            cnt = home_done.get("snack_cnt", 0) if home_done.get("snack_cnt_day") == day else 0
            home_done["snack_cnt_day"] = day
            home_done["snack_cnt"] = cnt + 1
            track31("Перекус дома",5,extra=max(0,fullness+18-100)//4)
            fullness = clamp(fullness + 18)
            home_mark_routine("bfast" if clock < 720 else "dinner")
            note = "Быстро перекусила бутербродом с сыром и яблоком."
            return True
        if key == "drink_tea":
            cnt = home_done.get("tea_cnt", 0) if home_done.get("tea_cnt_day") == day else 0
            home_done["tea_cnt_day"] = day
            home_done["tea_cnt"] = cnt + 1
            water = clamp(water + 30)
            strain = clamp(strain - 4)
            mood = clamp(mood + 3)
            note = "Заварила ароматный чай и спокойно выпила кружку у окна."
            return True
        if key == "drink_coffee":
            used10["coffee12"] = used10.get("coffee12", 0) + 1
            consume12(3)
            track31("Кофе",1,False)
            gl_last = min(stam_limit(), gl_last + 10)
            gl_sleep = clamp(gl_sleep + 8)
            water = clamp(water + 10)
            note = "Сварила крепкий кофе дома. Бодрость и запас сил немного выросли."
            return True
        if key == "pack_lunch":
            if home_lunch_bag or stock30("food_sandwich"): return False
            if home_cooked > 0:
                home_cooked -= 1
                home_lunch_bag = 1
            elif food > 0:
                food -= 1
                home_lunch_bag = 1
            home_mark_routine("lunch")
            note = "Собрала с собой сэндвич и бутылку воды — пригодится на парах или в городе."
            return True
        if key == "eat_bag":
            if home_lunch_bag > 0:
                home_lunch_bag -= 1
                track31("Перекус с собой",5,extra=max(0,fullness+35-100)//4)
                fullness = clamp(fullness + 35)
                water = clamp(water + 35)
                mood = clamp(mood + 3)
                note = "Достала из сумки домашний перекус и воду. Отлично выручило в дороге."
            return True
        if key == "family_meal":
            slot = "bfast" if clock < 720 else "dinner"
            home_done["fam_" + slot] = day
            track31("Семейная трапеза",8,extra=max(0,fullness+55-100)//4)
            fullness = clamp(fullness + 55)
            mood = clamp(mood + 6)
            home_mark_routine(slot)
            who = kin_present("kitchen")
            for i in who:
                change11(i, 1)
            names = ", ".join(people11[i][0] for i in who)
            if slot == "bfast":
                note = "Семейный завтрак (%s). Обсудили расписание пар и планы на день." % names
            else:
                note = "Семейный ужин (%s). Рассказала про учёбу и новости недели." % names
            return True

        if key == "desk_study":
            cnt = home_done.get("desk_study_cnt", 0) if home_done.get("desk_study_day") == day else 0
            home_done["desk_study_day"] = day
            home_done["desk_study_cnt"] = cnt + 1
            gl_gain("intel", 10)
            gl_last = max(0, gl_last - 8)
            note = "Разобрала конспекты за письменным столом и подготовилась к ближайшим зачётам."
            return True
        if key == "bed_reflect":
            home_done["bed_reflect"] = day
            strain = clamp(strain - 6)
            mood = clamp(mood + 4)
            home_mark_routine("reflect")
            if wish18 >= 0 and wish18 < len(paths18):
                wname = paths18[wish18][0]
                line = "Вечерние размышления перед сном: держу фокус на цели «%s»." % wname
            else:
                line = "Вечерние размышления перед сном: день прошёл не зря, завтра сделаю шаг вперёд."
            journal18(line)
            home_drawer_notes.insert(0, (day, line))
            del home_drawer_notes[20:]
            note = line
            return True
        if key == "alina_quiet_toggle":
            home_alina_quiet = not home_alina_quiet
            note = "Договорилась с Алиной приглушать свет после 22:30." if home_alina_quiet else "Вернули обычный режим света в комнате с Алиной."
            return True
        if key == "alina_privacy":
            home_done["alina_privacy"] = day
            home_alina_private_until = home_now_abs() + 60
            note = "Алина кивнула и ушла на час в гостиную с наушниками. Комната полностью в моём распоряжении."
            return True
        if key == "alina_hair":
            home_done["alina_hair"] = day
            gl_hair = 100
            gl_gain("makupskl", 5)
            ai = home_kin_idx("Алина")
            if ai >= 0:
                change11(ai, 1)
            home_mark_routine("hair")
            note = "Алина показала удобный способ быстрой укладки. Волосы легли идеально."
            return True

        if key == "laptop_course":
            home_done["laptop_course"] = day
            gl_gain("intel", 6)
            gl_gain("compskl", 8)
            gl_last = max(0, gl_last - 8)
            note = "Прошла модуль онлайн-курса за ноутбуком (+интеллект и компьютерные навыки)."
            return True
        if key == "laptop_freelance":
            if home_freelance_day != day:
                home_freelance_day = day
                home_freelance_count = 0
            home_freelance_count += 1
            pay = max(120, int(round(desk_pay() * 0.75)))
            money += pay
            gl_last = max(0, gl_last - 15)
            gl_gain("compskl", 5)
            note = "Выполнила домашний фриланс-заказ с ноутбука (+%d ₽). В коворкинге платят больше, но для дома удобно." % pay
            return True

        if key == "tv_fun":
            home_done["tv"] = day
            mood = clamp(mood + 7)
            strain = clamp(strain - 3)
            who = kin_present("living")
            for i in who:
                change11(i, 1)
            note = "Посмотрела развлекательную передачу." + (" Рядом смеялись: " + ", ".join(people11[i][0] for i in who) + "." if who else "")
            return True
        if key == "tv_doc":
            home_done["tv"] = day
            gl_gain("intel", 6)
            mood = clamp(mood + 2)
            who = kin_present("living")
            for i in who:
                change11(i, 1)
            note = "Посмотрела документальный фильм." + (" Обсудили его с: " + ", ".join(people11[i][0] for i in who) + "." if who else "")
            return True
        if key == "sun_dinner":
            home_done["sun_dinner"] = day
            track31("Воскресный ужин",8,extra=max(0,fullness+60-100)//4)
            fullness = clamp(fullness + 60)
            mood = clamp(mood + 10)
            strain = clamp(strain - 5)
            home_mark_routine("dinner")
            for i in range(len(people11)):
                if kin11(i):
                    change11(i, 2)
            note = "Воскресный семейный ужин в полном составе. Тёплый разговор, домашний пирог и ощущение опоры."
            return True
        if key == "board_games":
            home_done["board_games"] = day
            gl_gain("gmbling",6)
            mood=clamp(mood+rating("gmbling")//25)
            mood = clamp(mood + 9)
            strain = clamp(strain - 5)
            who = kin_present("living")
            for i in who:
                change11(i, 1)
            note = "Сыграли партию в настольную игру в гостиной (%s). Вечер пролетел незаметно." % (", ".join(people11[i][0] for i in who))
            return True
        if key == "repair_sergei":
            home_done["repair_sergei"] = day
            gl_gain("hndiwrk", 8)
            gl_gain("mchanc",8)
            strain=clamp(strain-rating("mchanc")//25)
            week_home["help"] = week_home.get("help", 0) + 1
            si = home_kin_idx("Сергей")
            if si >= 0:
                change11(si, 1)
            home_mark_routine("chore")
            note = "Помогла Сергею подкрутить дверцу шкафа и починить розетку. «Руки откуда надо», — похвалил отчим."
            return True
        if key == "cook_mom":
            home_done["cook_mom"] = day
            if food<2 or home_cooked>4: return False
            food-=2
            home_cooked+=2
            week_home["chores"] = week_home.get("chores", 0) + 1
            mi = home_mom_idx()
            change11(mi, 2)
            mood = clamp(mood + 5)
            home_mark_routine("chore")
            note = "Приготовили ужин вместе с мамой (+2 горячие порции). Пока резали овощи, спокойно поговорили обо всём."
            return True
        if key == "family_walk":
            home_done["family_walk"] = day
            mood = clamp(mood + 10)
            strain = clamp(strain - 6)
            for i in range(len(people11)):
                if kin11(i):
                    change11(i, 1)
            note = "Вышли всей семьёй на прогулку по району. Свежий воздух и отличное настроение."
            return True
        if key == "invite_friend":
            cands = home_friend_candidates()
            if cands:
                fi = renpy.random.choice(cands)
                home_guest_day = day
                old_r = rel11[fi]
                change11(fi, 2)
                mood = clamp(mood + 8)
                report11(fi, "В гостях", "Заглянул(а) на чай в гостиную с согласия родителей. Посидели душевно и по-дружески.", old_r)
                note = "С разрешения родителей пригласила в гостиную: %s. Пили чай и болтали почти час." % people11[fi][0]
            return True
        if key == "family_holiday":
            htitle, hdesc = HOME_HOLIDAYS.get(day, ("Семейный праздник", "Провели тёплый праздничный вечер всей семьёй."))
            home_holiday_done.append(day)
            mood = clamp(mood + 14)
            strain = clamp(strain - 8)
            for i in range(len(people11)):
                if kin11(i):
                    change11(i, 2)
            journal18("Семейный праздник · " + htitle)
            note = htitle + ". " + hdesc
            return True

        if key == "mom_chore":
            home_done["mom_chore"] = day
            week_home["chores"] = week_home.get("chores", 0) + 1
            week_home["help"] = week_home.get("help", 0) + 1
            gl_gain("cleaning", 4)
            change11(home_mom_idx(), 1)
            home_mark_routine("chore")
            _, cdesc = home_mom_chore()
            note = cdesc + " Мама поблагодарила за помощь."
            return True
        if key == "mom_shopping":
            j = home_mom_shop_item()
            home_shop_mom_week = (day - 1) // 7
            change11(home_mom_idx(), 2)
            mood = clamp(mood + 9)
            if j >= 0:
                owned15.append(j)
                note = "Сходили с мамой за покупками! Она выбрала и подарила мне вещь: «%s» (добавлена в гардероб)." % raw15[j][0]
            else:
                note = "Прошлись с мамой по магазинам и выпили по чашке чая."
            return True
        if key == "bros_games":
            home_done["bros_games"] = day
            mood = clamp(mood + 8)
            gl_gain("gaming", 5)
            gl_gain("compgame",5)
            mood=clamp(mood+rating("compgame")//25)
            for nm in ("Артём", "Миша"):
                bi = home_kin_idx(nm)
                if bi >= 0:
                    change11(bi, 1)
            note = "Поиграла с Артёмом и Мишей в приставку и настольный футбол. Братья довольны."
            return True

        if key == "text_mom_late":
            home_texted_mom_day = day
            note = "Написала маме, что сегодня задержусь, но со мной всё в порядке. «Хорошо, только доберись аккуратно», — ответила она."
            return True
        if key == "mom_curfew_deal":
            home_late_pass_week = (day - 1) // 7
            change11(home_mom_idx(), 1)
            note = "Договорилась с мамой: на этих выходных можно вернуться до 23:30 без лишних переживаний."
            return True

        if key == "mirror_hair":
            gl_hair = 100
            home_mark_routine("hair")
            home_mark_routine("mirror")
            note = "Причесалась у зеркала в коридоре. Укладка выглядит аккуратно."
            return True
        if key in ("mirror_mk_2", "mirror_mk_3", "mirror_mk_6", "mirror_mk_7"):
            m_map = {
                "mirror_mk_2": (2, 139),
                "mirror_mk_3": (3, 137),
                "mirror_mk_6": (6, 136),
                "mirror_mk_7": (7, 138),
            }
            code, item_idx = m_map[key]
            if not change30("cosmetics",-min(3,code-1)): return False
            madeup = True
            cosmetic9 = code
            wear13[11] = item_idx
            home_mark_routine("hair")
            home_mark_routine("mirror")
            note = "Быстро подправила макияж у зеркала: %s." % styles9.get(code, "Лёгкий")
            return True
        if key == "mirror_mk_off":
            madeup = False
            cosmetic9 = 1
            wear13[11] = -1
            home_mark_routine("unmakeup")
            note = "Смыла макияж у зеркала."
            return True
        if key == "mirror_home_toggle":
            home_clothes_mode = not home_clothes_mode
            home_mark_routine("mirror")
            note = "Переоделась в уютную домашнюю одежду." if home_clothes_mode else "Сняла домашнюю одежду и собралась на выход."
            return True

        if key.startswith("gift_sew_") and key[9:].isdigit():
            who_i = int(key[9:])
            if home_sew_gifts > 0 and 0 <= who_i < len(people11):
                home_sew_gifts -= 1
                old_r = rel11[who_i]
                change11(who_i, 2)
                mood = clamp(mood + 6)
                report11(who_i, "Подарок своими руками", "Подарила готовую вышивку. В семье искренне обрадовались.", old_r)
                note = "Подарила %s свою готовую вышивку! Приятно видеть такую тёплую реакцию." % people11[who_i][0]
            return True

        return False

    def home_buy_decor(dkey):
        global note
        if dkey in home_decor:
            return
        for k, title, price, _ in HOME_DECOR_CATALOG:
            if k == dkey:
                if can_afford26(price):
                    spend_any26(price)
                    home_decor.append(k)
                    note = "Купила для комнаты: %s. Стало заметно уютнее." % title
                return

    def home_drawer_deposit(amt):
        global money, home_drawer_cash
        take = min(money, amt)
        if take > 0:
            money -= take
            home_drawer_cash += take

    def home_drawer_withdraw(amt):
        global money, home_drawer_cash
        take = min(home_drawer_cash, amt)
        if take > 0:
            home_drawer_cash -= take
            money += take

# ==============================================================================
# ЭКРАН 1: ЗЕРКАЛО И СБОРЫ У ДВЕРИ (КОРИДОР)
# ==============================================================================
screen home_mirror():
    modal True
    zorder 60
    style_prefix "dossier"
    add (parents_home_bg() or "art/ui/studio_bg_1280.webp")
    add Solid("#09131fa8")
    key "game_menu" action Return("back")
    $ _m_ai = active_archetype_info()
    $ _m_fs = check_full_set_bonus()
    $ _m_dc = location_dresscode_check(home_mirror_dest)
    frame:
        align (0.5, 0.5)
        xysize (1220, 680)
        padding (20, 16)
        vbox:
            spacing 10
            hbox:
                xfill True
                text "Зеркало и сборы у двери" size 26 bold True color "#f6f3ef"
                textbutton "Закрыть" xalign 1.0 action Return("back")
            hbox:
                spacing 18
                # Левая колонка: портрет v15
                frame:
                    xysize (300, 580)
                    padding (10, 10)
                    vbox:
                        spacing 6
                        xalign 0.5
                        fixed:
                            xysize (280, 495)
                            add hero_displayable16("studio", wear=home_mirror_wear()) xalign 0.5 yalign 0.5 fit "contain"
                        text ("%s (T%d)%s" % (_m_ai["name"], _m_ai["tier"], (" ★" if _m_fs["active"] else ""))) size 15 bold True color _m_ai["color"] xalign 0.5
                        text ("Волосы %d · Пот %d · %s" % (gl_hair, sweat, styles9.get(cosmetic9, "Без макияжа") if madeup else "Без макияжа")) size 13 color "#c4d6e2" xalign 0.5
                # Средняя колонка: быстрые сборы
                frame:
                    xysize (430, 580)
                    padding (14, 14)
                    vbox:
                        spacing 10
                        text "Быстрые сборы" size 20 bold True color "#91e3cc"
                        textbutton ("Причесаться (10 мин · волосы %d → 100)" % gl_hair) xfill True action Return("mirror_hair")
                        text ("Макияж · 3–10 мин · косметики %d"%stock30("cosmetics")) size 15 color "#c4d6e2"
                        hbox:
                            spacing 6
                            textbutton "Лёгкий" action Return("mirror_mk_2") sensitive (stock30("cosmetics")>=1) text_size 15
                            textbutton "Яркий" action Return("mirror_mk_3") sensitive (stock30("cosmetics")>=2) text_size 15
                            textbutton "Бимбо" action Return("mirror_mk_6") sensitive (stock30("cosmetics")>=3) text_size 15
                            textbutton "Гот" action Return("mirror_mk_7") sensitive (stock30("cosmetics")>=3) text_size 15
                        textbutton "Снять макияж (5 мин)" xfill True sensitive (madeup or wear13[11] >= 0) action Return("mirror_mk_off")
                        null height 4
                        text "Сохранённые комплекты:" size 15 color "#c4d6e2"
                        hbox:
                            spacing 8
                            for fi in range(3):
                                textbutton ("Комплект %d" % (fi + 1)) sensitive (favorites13[fi] is not None) action [Function(restore13, fi), Function(home_mark_routine, "mirror")] text_size 15
                        textbutton ("Одежда: " + ("домашняя → переодеться на выход" if home_clothes_mode else "уличная → надеть домашнюю")) xfill True action Return("mirror_home_toggle") text_size 15
                        textbutton ("Перекус и вода с собой: " + ("уже в сумке" if home_lunch_bag > 0 else "собрать (10 мин)")) xfill True sensitive (home_lunch_bag == 0 and not stock30("food_sandwich") and (food > 0 or home_cooked > 0)) action Return("pack_lunch") text_size 15
                        textbutton "Открыть полную примерочную" xfill True action Show("closet13") text_color "#91e3cc"
                # Правая колонка: куда идёшь, погода и дресс-код
                frame:
                    xysize (410, 580)
                    padding (14, 14)
                    vbox:
                        spacing 10
                        text "Куда собираешься?" size 20 bold True color "#91e3cc"
                        text home_weather_line() size 15 color "#e6dec8" xmaximum 380
                        hbox:
                            spacing 6
                            for dk, dnm in (("university", "Универ"), ("cafe", "Кафе"), ("office", "Офис"), ("street", "Улица"), ("club", "Клуб")):
                                textbutton dnm selected (home_mirror_dest == dk) action SetVariable("home_mirror_dest", dk) text_size 14 padding (10, 6)
                        frame:
                            xfill True
                            padding (12, 10)
                            vbox:
                                spacing 6
                                text ("Дресс-код · " + _m_dc["loc_name"]) size 16 bold True color "#f6f3ef"
                                text _m_dc["status_ru"] size 17 bold True color _m_dc["color"]
                                text _m_dc["reaction"] size 15 color "#dce7ef" xmaximum 360
                                if _m_fs["active"]:
                                    text _m_fs["label"] size 14 color "#ffe08a" xmaximum 360
                        null height 8
                        text "Подсказка:" size 15 bold True color "#91e3cc"
                        text "Верхняя одежда и обувь подбираются в Примерочной; здесь можно быстро сверить дресс-код и переключиться на сохранённый комплект." size 14 color "#b8cbd8" xmaximum 375

# ==============================================================================
# ЭКРАН 2: НОУТБУК (МОЯ КОМНАТА)
# ==============================================================================
screen home_laptop():
    modal True
    zorder 60
    style_prefix "dossier"
    add (parents_home_bg() or "art/ui/studio_bg_1280.webp")
    add Solid("#09131fa8")
    key "game_menu" action Return("back")
    $ _fl_cnt = home_freelance_count if home_freelance_day == day else 0
    $ _fl_pay = max(120, int(round(desk_pay() * 0.75)))
    $ _fl_why = "Лимит на сегодня (2/2) — больше заказов в коворкинге" if _fl_cnt >= 2 else ("Нужно 15 сил" if gl_last < 15 else "")
    $ _cr_why = home_once("laptop_course") or ("Нужно 8 сил" if gl_last < 8 else "")
    $ _mom_i = home_mom_idx()
    $ _wk = (day - 1) // 7
    $ _curf_why = "Уже согласовано на эти выходные" if home_late_pass_week == _wk else ("Нужны отношения с мамой от 75" if rel11[_mom_i] < 75 else "")
    frame:
        align (0.5, 0.5)
        xysize (940, 620)
        padding (22, 18)
        vbox:
            spacing 14
            hbox:
                xfill True
                text "Ноутбук — учёба, дела и связь" size 26 bold True color "#f6f3ef"
                textbutton "Закрыть" xalign 1.0 action Return("back")
            frame:
                xfill True
                padding (14, 12)
                vbox:
                    spacing 8
                    text "Учёба и подработка из дома" size 19 bold True color "#91e3cc"
                    textbutton ("Онлайн-курс · 45 мин · +интеллект и компьютер" + (" (" + _cr_why + ")" if _cr_why else "")) xfill True sensitive (not _cr_why) action Return("laptop_course")
                    textbutton ("Домашний фриланс · 1 ч · +%d ₽ · %d/2 сегодня" % (_fl_pay, _fl_cnt) + (" (" + _fl_why + ")" if _fl_why else "")) xfill True sensitive (not _fl_why) action Return("laptop_freelance")
                    text "В коворкинге ставка выше и до 4 заказов в день — ноутбук выручает, когда нужно остаться дома." size 14 color "#b4c8d6"
            frame:
                xfill True
                padding (14, 12)
                vbox:
                    spacing 8
                    text "Сервисы" size 19 bold True color "#91e3cc"
                    hbox:
                        spacing 12
                        textbutton "Банк и карьера" action Return("economy26")
                        textbutton "Поиск жилья" action Return("housing25")
                        textbutton "Дневник и психология" action Return("mind")
            frame:
                xfill True
                padding (14, 12)
                vbox:
                    spacing 8
                    text ("Мессенджер · Мама (отношения %d)" % rel11[_mom_i]) size 19 bold True color "#f7cf9f"
                    textbutton ("Предупредить, что задержусь сегодня" + (" (уже написала)" if home_texted_mom_day == day else " (5 мин)")) xfill True sensitive (home_texted_mom_day != day) action Return("text_mom_late")
                    textbutton ("Договориться на возврат до 23:30 в выходные" + (" (" + _curf_why + ")" if _curf_why else " (10 мин)")) xfill True sensitive (not _curf_why) action Return("mom_curfew_deal")

# ==============================================================================
# ЭКРАН 3: БУДИЛЬНИК, ЛИЧНЫЙ ЯЩИК И УЮТ КОМНАТЫ
# ==============================================================================
screen home_alarm():
    modal True
    zorder 60
    style_prefix "dossier"
    add (parents_home_bg() or "art/ui/studio_bg_1280.webp")
    add Solid("#09131fa8")
    key "game_menu" action Return("back")
    frame:
        align (0.5, 0.5)
        xysize (1060, 650)
        padding (22, 18)
        vbox:
            spacing 14
            hbox:
                xfill True
                text "Будильник, личный ящик и уют комнаты" size 26 bold True color "#f6f3ef"
                textbutton "Закрыть" xalign 1.0 action Return("back")
            frame:
                xfill True
                padding (14, 12)
                vbox:
                    spacing 8
                    text ("Будильник · Будни: %s   |   Выходные: %s" % (home_time_str(home_alarm_weekday), home_time_str(home_alarm_weekend))) size 19 bold True color "#91e3cc"
                    hbox:
                        spacing 8
                        text "Будни:" size 16 yalign 0.5 xsize 100
                        for m in (390, 420, 450, 480, 510, 540):
                            textbutton home_time_str(m) selected (home_alarm_weekday == m) action [SetVariable("home_alarm_weekday", m), Function(home_mark_routine, "alarm")] text_size 15 padding (10, 6)
                    hbox:
                        spacing 8
                        text "Выходные:" size 16 yalign 0.5 xsize 100
                        for m in (480, 510, 540, 570, 600, 630):
                            textbutton home_time_str(m) selected (home_alarm_weekend == m) action [SetVariable("home_alarm_weekend", m), Function(home_mark_routine, "alarm")] text_size 15 padding (10, 6)
            hbox:
                spacing 14
                frame:
                    xysize (500, 390)
                    padding (14, 12)
                    vbox:
                        spacing 8
                        text ("Личный запирающийся ящик · %d ₽" % home_drawer_cash) size 19 bold True color "#f7cf9f"
                        text ("На руках: %d ₽" % money) size 15 color "#b8cbd8"
                        hbox:
                            spacing 8
                            textbutton "+200 ₽" sensitive (money >= 200) action Function(home_drawer_deposit, 200) text_size 15
                            textbutton "+500 ₽" sensitive (money >= 500) action Function(home_drawer_deposit, 500) text_size 15
                            textbutton "−200 ₽" sensitive (home_drawer_cash >= 200) action Function(home_drawer_withdraw, 200) text_size 15
                            textbutton "Забрать всё" sensitive (home_drawer_cash > 0) action Function(home_drawer_withdraw, home_drawer_cash) text_size 15
                        null height 4
                        text "Последние записи из личного блокнота:" size 15 color "#91e3cc"
                        if not home_drawer_notes:
                            text "Пока пусто. Записи появляются после вечерних размышлений за столом." size 14 color "#9fb2c2" xmaximum 460
                        else:
                            for nday, ntxt in home_drawer_notes[:4]:
                                text ("День %d · %s" % (nday, ntxt)) size 13 color "#dce7ef" xmaximum 460
                frame:
                    xysize (500, 390)
                    padding (14, 12)
                    vbox:
                        spacing 10
                        text ("Уют комнаты · бонус отдыха +%d сил" % home_decor_bonus()) size 19 bold True color "#91e3cc"
                        for dk, dtitle, dprice, ddesc in HOME_DECOR_CATALOG:
                            $ _owned_d = dk in home_decor
                            vbox:
                                spacing 3
                                hbox:
                                    xfill True
                                    text dtitle size 16 bold True color ("#adffe1" if _owned_d else "#f6f3ef")
                                    if _owned_d:
                                        text "Установлено" size 15 color "#91e3cc" xalign 1.0
                                    else:
                                        textbutton ("%d ₽" % dprice) xalign 1.0 sensitive can_afford26(dprice) action Function(home_buy_decor, dk) text_size 14 padding (10, 5)
                                text ddesc size 13 color "#b4c8d6"

# ==============================================================================
# ЭКРАН 4: ОПЦИОНАЛЬНЫЙ ЧЕК-ЛИСТ УТРЕННЕЙ И ВЕЧЕРНЕЙ РУТИНЫ
# ==============================================================================
screen home_routine():
    modal True
    zorder 60
    style_prefix "dossier"
    add (parents_home_bg() or "art/ui/studio_bg_1280.webp")
    add Solid("#09131fa8")
    key "game_menu" action Return("back")
    frame:
        align (0.5, 0.5)
        xysize (860, 560)
        padding (22, 18)
        vbox:
            spacing 14
            hbox:
                xfill True
                text "Чек-лист рутины · День [day]" size 26 bold True color "#f6f3ef"
                textbutton "Закрыть" xalign 1.0 action Return("back")
            text "Необязательная памятка для порядка сборов — все действия выполняются в комнатах со своими затратами времени и сил." size 15 color "#b8cbd8"
            hbox:
                spacing 16
                frame:
                    xysize (400, 380)
                    padding (14, 14)
                    vbox:
                        spacing 10
                        text "Утро" size 20 bold True color "#91e3cc"
                        for sk, slbl in (("wash", "Душ / ванна / умывание"), ("hair", "Причёска и макияж"), ("bfast", "Завтрак на кухне"), ("mirror", "Проверить образ у зеркала"), ("lunch", "Собрать перекус с собой")):
                            $ _done = home_has_routine(sk)
                            text (("[✓] " if _done else "[ ] ") + slbl) size 16 color ("#91e3cc" if _done else "#dce7ef")
                frame:
                    xysize (400, 380)
                    padding (14, 14)
                    vbox:
                        spacing 10
                        text "Вечер" size 20 bold True color "#f7cf9f"
                        for sk, slbl in (("dinner", "Ужин дома"), ("chore", "Домашнее дело / поручение"), ("unmakeup", "Снять макияж перед сном"), ("reflect", "Размышления перед сном"), ("alarm", "Проверить будильник")):
                            $ _done = home_has_routine(sk)
                            text (("[✓] " if _done else "[ ] ") + slbl) size 16 color ("#91e3cc" if _done else "#dce7ef")
