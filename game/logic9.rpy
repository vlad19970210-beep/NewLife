default wardrobe9 = [-1,-1]
default cosmetic9 = 1
default past9 = []
default log9 = []
default cooldown9 = {}
default difficulty9 = 0
default arousal9 = 0
default external9 = {}
define opposed9 = (
    (2,3),     # 0 Bimbo
    (3,4,7),   # 1 Prep
    (4,0,5,6), # 2 Prude
    (0,1),     # 3 Punk
    (1,2),     # 4 Goth
    (2,1),     # 5 Slut
    (2,),      # 6 Domina
    (1,),      # 7 Alt
)
define reasons9 = dict(clothing="Одежда",shoes="Обувь",makeup="Макияж",hair="Волосы",body_mods="Пирсинг и татуировки",body="Тело",social="Окружение",drugs="Вещества",decay="Убывание",opposition="Противодействие")
define styles9 = {0:"Размазанный",1:"Без макияжа",2:"Лёгкий",3:"Яркий",4:"Густой",6:"Бимбо",7:"Готический"}
define tier_names9 = ("Неактивен","Тир 1 · Начинающий","Тир 2 · Выраженный","Тир 3 · Эталонный")
define arch_perks9 = (
    ("Бимбо-шарм: +2 к привлекательности в ярком макияже", "Чаевые в кафе и съёмки +25%, скидка 15% на Бимбо-вещи", "Чаевые и съёмки +50%, скидка 30%, +10 к настроению на вечеринках"),
    ("Преппи-лоск: +1 к репутации при знакомстве", "Доход с заказов +20%, скидка 15% на вещи Преппи, доступ к VIP-блейзеру", "Доход с заказов +35%, +200 ₽ к сменам, скидка 30%"),
    ("Скромность: +2 к воле и спокойствию на учёбе", "Учёба и заказы +20%, скидка 15% на скромные вещи", "Доход с заказов +35%, скидка 30%, +5 к настроению на службах и учёбе"),
    ("Бунтарский дух: +2 к выдержке на улице", "Съёмки и концерты +20%, скидка 15% на Панк-вещи", "Съёмки +35%, скидка 30%, +2 к популярности в творческих кругах"),
    ("Тёмная эстетика: готический макияж усиливает харизму", "Творческие подработки +20%, скидка 15% на Гот-вещи", "Творческие подработки +35%, скидка 30%, иммунитет к хандре вечером"),
    ("Соблазн: флирт и клубные образы быстрее растят выдержку", "Чаевые и ночные смены +25%, скидка 15% на откровенные вещи", "Чаевые и съёмки +50%, скидка 30%, +10 настроения на вечеринках"),
    ("Аура контроля: уверенность и убеждение в диалогах", "Доход со съёмок и флирт +25%, скидка 15% на стиль Роковой, доступ к VIP-корсету", "Доход +40%, +1 к росту отношений с NPC, скидка 30%"),
    ("Стримерский вайб: быстрый рост популярности и харизмы", "Съёмки на Арбате +20%, скидка 15% на Альт-вещи, доступ к VIP-топам Альт", "Съёмки +35%, +2 к популярности при общении, скидка 30%"),
)

# Full-set triad compatibility: (outfits, lingeries, stockings) per archetype index 0..7
define full_set_rules9 = (
    (("bimbo_glam","skirt","club_mini"), ("pink_basic","red_satin"), ("white_thigh","lace_garters")),
    (("office_pencil","trench","skirt","floral"), ("white_delicate","pink_basic","black_lace"), ("sheer_black","white_thigh")),
    (("floral","puffer","hoodie","jeans"), ("white_delicate","pink_basic"), ("none","white_thigh")),
    (("skirt","corset_mini","plaid","jeans","sport_crop"), ("black_lace","strappy_provocative"), ("fishnet",)),
    (("goth_lace","plaid","dress"), ("black_lace","strappy_provocative"), ("fishnet","sheer_black")),
    (("club_mini","corset_mini"), ("red_satin","strappy_provocative"), ("fishnet","lace_garters")),
    (("corset_mini","dress","skirt"), ("strappy_provocative","black_lace"), ("lace_garters","sheer_black")),
    (("goth_lace","plaid","hoodie","sport_crop"), ("black_lace","pink_basic"), ("fishnet","white_thigh","none")),
)

init python:
    def ensure_inclinations9():
        n=len(arch_names)
        if len(inclinations)==10 and n==8:
            inclinations[:] = inclinations[:6] + inclinations[8:10]
        while len(inclinations)<n:
            inclinations.append(0)
        if len(inclinations)>n:
            del inclinations[n:]

    def effective_inclination9(i):
        ensure_inclinations9()
        if i < 0 or i >= len(arch_names):
            return 0
        return inclinations[i] + outfit_arch_bonus_for171(i) * 2500

    def threshold9():
        return (12500,25000,37500,75000,150000)[difficulty9+2]

    def active9():
        ensure_inclinations9()
        eff = [effective_inclination9(i) for i in range(len(arch_names))]
        m = max(eff) if eff else 0
        return eff.index(m) if m >= threshold9() else -1

    def title9():
        i=active9()
        return arch_names[i] if i>=0 else "Нет активного"

    def archetype_index(key=None):
        ensure_inclinations9()
        if key is None:
            return active9()
        if isinstance(key, int):
            return key if 0 <= key < len(arch_names) else -1
        k = str(key)
        if k in arch_keys:
            return arch_keys.index(k)
        if k in arch_names:
            return arch_names.index(k)
        return -1

    def archetype_score(key=None):
        i = archetype_index(key)
        if i < 0: return 0
        return effective_inclination9(i) // 2500

    def archetype_tier(key=None):
        s = archetype_score(key)
        if s >= 75: return 3
        if s >= 40: return 2
        if s >= 15: return 1
        return 0

    def level9(i):
        return archetype_tier(i)

    def active_archetype_info():
        i = active9()
        if i < 0:
            return {
                "index": -1, "key": "", "name": "Нет активного", "color": "#91e3cc",
                "score": 0, "tier": 0, "tier_name": tier_names9[0],
                "perks": [], "next_perk": "Набери ≥15 очков (37.5k) любого архетипа для Тира 1.",
                "discount": 0,
            }
        t = archetype_tier(i)
        perks = list(arch_perks9[i][:t])
        next_pk = arch_perks9[i][t] if t < 3 else ""
        disc = 30 if t >= 3 else (15 if t >= 2 else 0)
        return {
            "index": i, "key": arch_keys[i], "name": arch_names[i], "color": arch_colors[i],
            "score": archetype_score(i), "tier": t, "tier_name": tier_names9[t],
            "perks": perks, "next_perk": next_pk, "discount": disc,
        }

    def check_full_set_bonus(r=None, market=False):
        cur = active_layers46() if r is None else r
        kind = "market_outfits" if market or (r is None and worn46) else pick_kind16(cur)
        ling = pick_lingerie16(cur)
        stock = pick_stockings16(cur)
        act = active9()
        matched = []
        for idx, (outs, lings, stocks) in enumerate(full_set_rules9):
            if kind in outs and ling in lings and lingerie_part171(cur[5]) in lings and stock in stocks:
                matched.append(idx)
        if not matched:
            return {
                "active": False, "matches_active_arch": False, "arch_idx": -1,
                "arch_name": "", "xp_mult": 1.0, "appearance_bonus": 0, "mood_bonus": 0,
                "label": "",
            }
        if act in matched:
            nm = arch_names[act]
            return {
                "active": True, "matches_active_arch": True, "arch_idx": act,
                "arch_name": nm, "xp_mult": 1.5, "appearance_bonus": 6, "mood_bonus": 4,
                "label": "Цельный сет «%s»: ×1.5 опыт архетипа, +6 внешность, +4 настроение" % nm,
            }
        pick = matched[0]
        nm = arch_names[pick]
        return {
            "active": True, "matches_active_arch": False, "arch_idx": pick,
            "arch_name": nm, "xp_mult": 1.25, "appearance_bonus": 3, "mood_bonus": 2,
            "label": "Гармоничный сет «%s»: ×1.25 опыт, +3 внешность, +2 настроение" % nm,
        }

    def location_dresscode_check(loc_key=None, r=None, market=False):
        raw_loc = place if loc_key is None else loc_key
        loc_map = {
            "club": ("club", "Клуб / Вечеринка"),
            "party": ("club", "Клуб / Вечеринка"),
            "office": ("office", "Офис / Коворкинг"),
            "Коворкинг": ("office", "Офис / Коворкинг"),
            "university": ("university", "Университет"),
            "cafe": ("cafe", "Кафе"),
            "Кафе": ("cafe", "Кафе"),
            "street": ("street", "Улица / Арбат"),
            "Арбат": ("street", "Улица / Арбат"),
            "ВДНХ": ("street", "Улица / ВДНХ"),
            "Парк": ("street", "Парк"),
            "Магазин": ("street", "Магазин"),
            "Квартира": ("home", "Квартира"),
        }
        code, loc_name = loc_map.get(raw_loc, ("street", str(raw_loc)))
        cur = active_layers46() if r is None else r
        kind = "market_outfits" if market or (r is None and worn46) else pick_kind16(cur)
        ling = pick_lingerie16(cur)
        stock = pick_stockings16(cur)
        act = active9()
        fset = check_full_set_bonus(r,market)

        if code == "home":
            return {"location": code, "loc_name": loc_name, "status": "ok", "status_ru": "Дома свободно", "color": "#91e3cc", "reaction": "Дома можно ходить в чём удобно.", "mood_mod": 0, "pay_mult": 1.0, "rep_mod": 0}

        if code == "club":
            if kind in ("club_mini","corset_mini","bimbo_glam","goth_lace","dress") or stock in ("fishnet","lace_garters"):
                bonus = 6 + (3 if fset["active"] else 0)
                return {"location": code, "loc_name": loc_name, "status": "ideal", "status_ru": "Идеально для клуба", "color": "#ff8cb8", "reaction": "Охранник на входе улыбается и пропускает без очереди: «Шикарный образ!»", "mood_mod": bonus, "pay_mult": 1.25, "rep_mod": 2}
            if kind in ("puffer","hoodie","sport_crop","trench"):
                return {"location": code, "loc_name": loc_name, "status": "warn", "status_ru": "Слишком закрыто", "color": "#ffb998", "reaction": "Фейсконтроль скептически оглядывает тебя: «У нас сегодня вечерний дресс-код».", "mood_mod": -4, "pay_mult": 0.9, "rep_mod": -1}
            return {"location": code, "loc_name": loc_name, "status": "ok", "status_ru": "Уместно", "color": "#a9d8ff", "reaction": "В клубе на тебя поглядывают с интересом.", "mood_mod": 2, "pay_mult": 1.0, "rep_mod": 0}

        if code == "office":
            if kind in ("office_pencil","trench") or (act == 1 and kind in ("skirt","dress")):
                return {"location": code, "loc_name": loc_name, "status": "ideal", "status_ru": "Деловой эталон", "color": "#7dd3fc", "reaction": "Администратор коворкинга одобрительно кивает: «Сразу видно профессионала».", "mood_mod": 4, "pay_mult": 1.2, "rep_mod": 2}
            if kind in ("club_mini","corset_mini","base"):
                return {"location": code, "loc_name": loc_name, "status": "warn", "status_ru": "Нарушение дресс-кода", "color": "#ffb998", "reaction": "Менеджер неловко отводит взгляд: «Для деловой встречи это слишком откровенно».", "mood_mod": -5, "pay_mult": 0.8, "rep_mod": -2}
            return {"location": code, "loc_name": loc_name, "status": "ok", "status_ru": "Уместно", "color": "#91e3cc", "reaction": "Спокойная рабочая обстановка — никто не отвлекается.", "mood_mod": 1, "pay_mult": 1.0, "rep_mod": 0}

        if code == "university":
            if kind in ("plaid","floral","hoodie","jeans","trench","office_pencil"):
                return {"location": code, "loc_name": loc_name, "status": "ideal", "status_ru": "Подходит для кампуса", "color": "#91e3cc", "reaction": "Студенты и преподаватель встречают тебя доброжелательно.", "mood_mod": 3, "pay_mult": 1.1, "rep_mod": 1}
            if kind in ("club_mini","corset_mini","base"):
                return {"location": code, "loc_name": loc_name, "status": "warn", "status_ru": "Слишком вызывающе", "color": "#ffb998", "reaction": "В коридоре шепчутся, а преподаватель делает строгое замечание о внешнем виде.", "mood_mod": -4, "pay_mult": 0.9, "rep_mod": -2}
            return {"location": code, "loc_name": loc_name, "status": "ok", "status_ru": "Уместно", "color": "#a9d8ff", "reaction": "Яркий образ привлекает взгляды в аудитории.", "mood_mod": 1, "pay_mult": 1.0, "rep_mod": 0}

        if code == "cafe":
            if kind in ("floral","skirt","dress","office_pencil","bimbo_glam","plaid"):
                return {"location": code, "loc_name": loc_name, "status": "ideal", "status_ru": "Привлекает гостей", "color": "#91e3cc", "reaction": "Гости за столиками улыбаются — в таком образе чаевые точно будут выше.", "mood_mod": 3, "pay_mult": 1.15, "rep_mod": 1}
            if kind in ("base","corset_mini"):
                return {"location": code, "loc_name": loc_name, "status": "warn", "status_ru": "Слишком смело", "color": "#ffb998", "reaction": "Старший бариста шепчет: «Посетители отвлекаются от меню, прикройся немного».", "mood_mod": -3, "pay_mult": 0.9, "rep_mod": -1}
            return {"location": code, "loc_name": loc_name, "status": "ok", "status_ru": "Уместно", "color": "#a9d8ff", "reaction": "Обычная спокойная смена в уютном кафе.", "mood_mod": 0, "pay_mult": 1.0, "rep_mod": 0}

        # street / park / arbat / vdnh
        if raw_loc == "Парк" and kind == "sport_crop":
            return {"location": code, "loc_name": loc_name, "status": "ideal", "status_ru": "Идеально для парка", "color": "#6ee7b7", "reaction": "Бегуны приветливо машут тебе — спортивный образ здесь как родной.", "mood_mod": 4, "pay_mult": 1.1, "rep_mod": 1}
        if kind in ("club_mini","corset_mini","bimbo_glam","goth_lace"):
            return {"location": code, "loc_name": loc_name, "status": "ideal", "status_ru": "Приковывает взгляды", "color": "#ffb5ce", "reaction": "Прохожие оборачиваются, а уличный фотограф просит сделать пару кадров.", "mood_mod": 3, "pay_mult": 1.15, "rep_mod": 1}
        return {"location": code, "loc_name": loc_name, "status": "ok", "status_ru": "Комфортно", "color": "#91e3cc", "reaction": "Лёгкая прогулка по Москве, люди смотрят с симпатией.", "mood_mod": 1, "pay_mult": 1.0, "rep_mod": 0}

    def archetype_pay_mult(job_kind="desk"):
        info = active_archetype_info()
        idx, t = info["index"], info["tier"]
        if t < 2: return 1.0
        if job_kind == "desk":
            if idx in (1, 2): return 1.35 if t >= 3 else 1.2
        elif job_kind == "tips":
            if idx in (0, 5): return 1.5 if t >= 3 else 1.25
            if idx == 6: return 1.35 if t >= 3 else 1.2
        elif job_kind == "gig":
            if idx in (0, 5): return 1.5 if t >= 3 else 1.25
            if idx == 6: return 1.4 if t >= 3 else 1.25
            if idx in (3, 4, 7): return 1.35 if t >= 3 else 1.2
        return 1.0

    def gap9():
        ensure_inclinations9()
        eff_max = max(effective_inclination9(i) for i in range(len(arch_names)))
        return max(0,min(eff_max-threshold9(),9*threshold9()))

    def effect9(name):
        i=active9()
        return 0 if i<0 else coeffs9[i].get(name,0)*(2+8*gap9()//(9*threshold9()))

    def mod9(k):
        return sum(effect9(code) for code in links9.get(k,()))

    def average9(i):
        return sum((row[i] if i < len(row) else 0) for row in past9)//7

    def withdrawal9():
        i=active9()
        avg=average9(i) if i>=0 else 0
        return max(0,100*(avg-inclinations[i])//avg) if avg else 0

    def record9(delta,reason):
        if any(delta):
            log9.append((day,clock,reason,tuple(delta)))
            if len(log9) > 200:
                del log9[:-200]

    def change9(delta,reason):
        ensure_inclinations9()
        n=len(arch_names)
        if len(delta)<n:
            delta=list(delta)+[0]*(n-len(delta))
        opp=[-sum(max(0,delta[j]-max(0,delta[i])) for j in opposed9[i]) for i in range(n)]
        record9(delta,reason)
        record9(opp,"Противодействие")
        for i in range(n):
            inclinations[i]=min(2000000,max(0,inclinations[i]+delta[i]+opp[i]))

    def event9(i,size,reason,cool=0,lose=False):
        if not lose and reason and cool>0:
            if reason in cooldown9 and day-cooldown9[reason]<cool: return
            cooldown9[reason]=day
        points=dict(tiny=250,small=1000,medium=5000,large=15000,huge=50000).get(size,size)
        delta=[0]*len(arch_names)
        delta[i]=max(1,points)*(-1 if lose else 1)
        change9(delta,reason)

    def inputs9():
        v=dict(external9)
        if alcohol10>0: v["alko"]=4 if alcohol10>=180 else 2
        v.update(clothingworntype='nude',shoeworntype='none',pcs_makeup=cosmetic9 if madeup else 1)
        for column,ix in enumerate(wardrobe9):
            if column==0 and worn46: continue
            if ix>=0 and ix<len(items9[column]) and items9[column][ix]:
                item=items9[column][ix]
                v[('clothingworntype','shoeworntype')[column]]=item[0]
                v.update(item[1])
        if (worn46 or (use13 and wardrobe9[0]<0)) and not hidden13: v.update(outfit13())
        if look[4]==5: v['pcs_haircol']=12
        if look[5]==1: v['short_hair']=True
        return v

    def rates9():
        v=inputs9()
        rows=state9(v)
        cvec=outfit_arch_vector171()
        if any(cvec):
            merged=False
            for idx,(cause,vec) in enumerate(rows):
                if cause=="clothing":
                    rows[idx]=(cause,[vec[j]+cvec[j] for j in range(len(arch_names))])
                    merged=True
                    break
            if not merged:
                rows.insert(0,("clothing",list(cvec)))
        return rows

    def roll9(num,den):
        return num//den+int(renpy.random.randint(1,den)<=num%den)

    def advance9(minutes):
        global mood,gl_will,arousal9
        if minutes<=0: return
        ensure_inclinations9()
        fset = check_full_set_bonus()
        for reason,vector in rates9():
            if any(vector):
                scaled = []
                for idx, x in enumerate(vector):
                    val = x * minutes
                    if val > 0 and fset["active"] and idx == fset["arch_idx"]:
                        val = int(round(val * fset["xp_mult"]))
                    scaled.append(val)
                change9(scaled,reasons9[reason])
        loss=[-min(n,minutes) for n in inclinations]
        record9(loss,"Убывание")
        for j in range(len(arch_names)): inclinations[j]+=loss[j]
        i=active9()
        if i<0: return
        w=withdrawal9()
        if w>40:
            if mood>10: mood=clamp(mood-5)
        elif w>20 and mood>25: mood=clamp(mood-10)
        gap,span=gap9(),9*threshold9()
        denom=30+90*gap//span
        num=minutes*(100*gap//span)
        if i in (0,2,5):
            c,target=(5010,150) if i==0 else ((5600,180) if i==5 else (4780,30))
            slow=c*6750//480000
            rate=slow+(c*6750//120000-slow)*gap//span
            amount=abs(target-arousal9)*rate*minutes//6750
            if i in (0,5) and arousal9<target: arousal9=min(target,arousal9+amount)
            if i==2 and arousal9>target: arousal9=max(target,arousal9-amount)
            if i==5 and mood<85: mood=clamp(mood+roll9(num,1800))
        if i in (1,7):
            if i==1 and gl_will>20: gl_will=max(0,gl_will-roll9(minutes,denom))
            if mood<82: mood=clamp(mood+roll9(num,1500))
        if i in (3,4,6) and gl_will<will_limit():
            gl_will=min(will_limit(),gl_will+roll9(minutes,denom))
        if i==4 and archetype_tier(4)<3:
            mood=clamp(mood-roll9(num,1500 if mood>20 else 6000))

    def apply_face9(code):
        global clock,madeup,cosmetic9,note
        mins={0:5,2:3,3:5,4:10,6:10,7:10}[code]
        madeup=True
        cosmetic9=code
        wear13[11]={6:136,7:138,3:137,4:141}.get(code,139)
        clock+=mins
        gl_tick('makeup',mins)
        note="Макияж — "+styles9[code]

    def score_text9(vec):
        return "    ".join("%s %+.2f"%(arch_names[j],x/250.) for j,x in enumerate(vec) if x and j<len(arch_names))

screen clothes9():
    modal True
    zorder 107
    style_prefix "edit"
    key "game_menu" action Hide("clothes9")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1190,670)
        vbox:
            spacing 10
            text "Гардероб и макияж   /   Архетипы (8)" size 24 bold True
            hbox:
                spacing 18
                for c,group in enumerate(("Одежда","Обувь")):
                    vbox:
                        spacing 4
                        xsize 365
                        text group color "#91e3cc" size 18
                        for j,item in enumerate(items9[c]):
                            if item:
                                textbutton (arch_names[j]+"  ·  "+item[0]) text_size 15 action Function(legacy13,c,j) sensitive wardrobe9[c]!=j
                        textbutton "Снять" text_size 15 action Function(legacy13,c,-1) sensitive wardrobe9[c]>=0
                vbox:
                    spacing 5
                    $ face=cosmetic9 if madeup else 1
                    text ("Макияж  ·  "+styles9[face]) color "#91e3cc" size 18
                    for code,nm in styles9.items():
                        if code!=1:
                            $ mins={0:5,2:3,3:5,4:10,6:10,7:10}[code]
                            textbutton (nm+"  ·  %d мин"%mins) text_size 15 sensitive (clock+mins<1440 and ((code==0 and face>1) or face<min(code,6))) action Function(apply_face9,code)
            text "За час до противодействия и естественного убывания" size 16 color "#91e3cc"
            for cause,vec in rates9():
                if any(vec):
                    text (reasons9[cause]+"    "+score_text9([60*x for x in vec])) size 14 xmaximum 1130
            textbutton "Готово" action Hide("clothes9")

default grave9 = False
default service9 = 0
define choices9 = (
    ("dance","Танцевать вызывающе",15,0),
    ("tan","Солярий",30,1000),
    ("practice","Тренировка по чирлидингу",90,0),
    ("grave","Посетить кладбище",0,0),
    ("crypt","Подойти к склепу",15,0),
    ("vigil","Всенощное бдение",30,0),
    ("liturgy","Божественная литургия",60,0),
    ("pcs_piercings_nose","Пирсинг носа",5,5300),
    ("pcs_piercings_navel","Пирсинг пупка",5,8750),
    ("pcs_tattoos_arm","Татуировка на руке",60,9200))

init python:
    def lock9(key,mins,cost):
        if clock+mins>=1440: return "Слишком поздно"
        if key=='crypt' and not grave9: return "Сначала посетить кладбище"
        if key in ('vigil','liturgy') and service9==day: return "Уже была сегодня"
        if key=='vigil' and not ((day-1)%7==5 and 19<=clock//60<=22): return "Сб с 19 до 23"
        if key=='liturgy' and not ((day-1)%7==6 and 9<=clock//60<12): return "Вс с 9 до 12"
        if key=='dance' and gl_last<5: return "Нужно 5 сил"
        if key in external9: return "Уже есть"
        if cost>money: return "Нужно %d ₽"%cost
        return ""

    def scene9(key,title,mins,cost):
        global clock,money,gl_tan,gl_last,sweat,mood,service9,arousal9,grave9,note
        if lock9(key,mins,cost): return
        money-=cost
        clock+=mins
        note=title+"."
        if key=='grave':
            grave9=True
            return
        if key=='dance':
            gl_last-=5
            sweat=clamp(sweat+8)
            gl_gain('dancero',renpy.random.randint(1,2))
            event9(5,'small',title)
            event9(0,'tiny',title)
        elif key=='tan':
            gl_tan=min(100,gl_tan+12)
            gl_gain('inhib',renpy.random.randint(0,2))
            event9(0,'tiny',title)
            worn=wardrobe9[:]
            global hidden13
            hidden13=True
            wardrobe9[:]=[-1,-1]
            gl_tick('',25)
            wardrobe9[:]=worn
            hidden13=False
            mins=5
        elif key=='practice':
            event9(1,'small',title)
        elif key in ('grave','crypt'):
            gl_tick("cheer12" if key=="practice" else "",mins)
            event9(4,'tiny' if key=='grave' else 'small',title,1)
            return
        elif key in ('vigil','liturgy'):
            service9=day
            service10(key)
            if key=='vigil': arousal9=max(0,min(150,arousal9+renpy.random.choice((-1,1))*renpy.random.randint(0,5)))
            mood=clamp(mood+(5 if key=='vigil' else 10)+(5 if active9()==2 else 0))
            event9(2,'small',title,1)
        elif key.startswith("pcs_"):
            external9[key]=1
            event9(3,'small' if key.endswith("nose") else 'tiny',title)
            event9(7,'small',title)
            if not key.endswith("navel"): event9(4,'tiny',title)
        gl_tick("cheer12" if key=="practice" else "",mins)

screen scenes9():
    modal True
    zorder 107
    style_prefix "edit"
    key "game_menu" action Hide("scenes9")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1050,666)
        vbox:
            spacing 7
            text ("События    /    %s    %02d:%02d    /    %d ₽"%(weekdays[(day-1)%7],clock//60,clock%60,money)) size 24 bold True
            for key,ttl,mins,cost in choices9:
                $ reason=lock9(key,mins,cost)
                hbox:
                    textbutton ttl xsize 550 text_size 18 sensitive (not reason) action [Function(scene9,key,ttl,mins,cost),Hide("scenes9")]
                    text (reason or ("%d мин"%mins+("   ·   %d ₽"%cost if cost else ""))) size 17 yalign 0.5
            textbutton "Назад" action Hide("scenes9")
