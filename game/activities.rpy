default water = 80
default tab = 0
default outfit = 0
default madeup = False
default tried = 0
default party = 0
define pages = ("Место","Занятия","Уход","Общение")
define clothing = (("Базовый образ",0),("Платье с разрезом",35),("Мини и каблуки",55),("Клубный образ",75))

init python:
    def desk_pay():
        base_pay = 150+2*rating("intel")+rating("compskl")
        dcheck = location_dresscode_check("office")
        return int(round(base_pay * archetype_pay_mult("desk") * dcheck["pay_mult"]))

    def travel_cost():
        return 3+(max(0,5-rating("heels")//10) if outfit==2 and not worn46 else 0)

    def options_here():
        cur_tab = min(tab, 3)
        if cur_tab==1:
            cost=max(8, 25-rating("run")//10)
            return [
                ("run","Пробежка","1 ч   /   −%d сил"%cost,"Нужен отдых" if gl_last<cost else "Мало воды" if water<20 else "Нужно поесть" if fullness<15 else ""),
                ("study","Почитать книгу","1 ч   /   опыт интеллекта",""),
                ("think","Тренировать волю","30 мин   /   опыт воли",""),
                ("dance","Репетиция танца","30 мин   /   современные танцы","Нужно 10 сил" if gl_last<10 else ""),
                ("party","Вечеринка 18+","2 ч   /   настроение и выдержка","С 18:00 до 21:30" if not 1080<=clock<=1290 else "Уже была сегодня" if party==day else "")]
        if cur_tab==2:
            return [
                ("heels","Походка на каблуках","30 мин   /   −5 сил","Нужно 5 сил" if gl_last<5 else ""),
                ("makeup","Сделать макияж","3 мин   /   косметика ×1",mk_reason30()),
                ("care","Уход за кожей","30 мин   /   кожа +15","Сегодня уже был уход" if tried==day else "")]
        if cur_tab==3:
            return [("talk","Завести разговор","30 мин   /   общение",""),
                    ("speech","Выступить перед группой","30 мин   /   выступление на публике",""),
                    ("flirt","Начать флирт",hint21(),"Нужна выдержка 45" if rating("inhib")<45 else "")]
        rows=[]
        for k,title,info,why in local_options():
            if k in ("work","gig","desk") and water<20: why="Вода от 20"
            if k=="work": info="4 ч   /   %d ₽ + чаевые"%(1200 if shifts>=3 else 900)
            if k=="desk": info="1 ч   /   +%d ₽   /   осталось %d"%(desk_pay(),max(0,4-used10.get("desk",0)))
            if k=="gig" and place=="Арбат": info="2 ч   /   +%d ₽"%(gig_pay()+appearance()*2+rating("photoskl"))
            rows.append((k,title,info,why))
        if len(album)>=3 and place in ALBUM2_SPOTS28 and place not in album2_28:
            rows.append(("snap2","Снять кадр для выставки","30 мин   /   Альбом (глава 2)",""))
        if len(album2_28)>=3 and not exhibition28 and place=="Арбат":
            rows.append(("exhibit28","Открыть фотовыставку с Ильёй","2 ч   /   +2 500 ₽ и известность","С 12:00 до 21:00" if not 720<=clock<=1260 else ""))
        if place!="Квартира" and home_lunch_bag>0:
            rows.append(("eat_bag","Перекусить из сумки","10 мин   /   +35 сытости и воды",""))
        if place!="Квартира" and lease25==0 and clock>=1200 and home_texted_mom_day!=day:
            rows.append(("text_mom_late","Написать маме о задержке","5 мин   /   смягчит опоздание",""))
        return rows

    def extra(key):
        global use13,worn46
        global water,gl_last,sweat,note,madeup,tried,outfit,party,mood,cosmetic9
        if key=="drink":
            water=100
            note="Попила воды."
        elif key=="run":
            rcost=max(8, 25-rating("run")//10)
            gl_last-=rcost
            sweat=clamp(sweat+sweat30(12))
            water=clamp(water-12)
            dcheck=location_dresscode_check("Парк")
            mood=clamp(mood+dcheck["mood_mod"]+check_full_set_bonus()["mood_bonus"])
            note="Пробежала круг в парке. "+dcheck["reaction"]
        elif key=="heels":
            gl_last-=5
            note="Тренирую походку. На каблуках теперь легче сохранять равновесие."
        elif key=="makeup":
            change30(mk_stock30(),-1)
            madeup=True
            cosmetic9=2
            wear13[11]=139
            note="Макияж продержится до душа или сна."
        elif key=="care":
            tried=day
            note="Уделила полчаса уходу за кожей."
        elif key.startswith("set"):
            worn46=0
            use13=False
            wardrobe9[0]=-1
            outfit=int(key[-1])
            note="Выбрала образ «%s». Расход сил на дорогу — %d."%(clothing[outfit][0],travel_cost())
        elif key=="party":
            party=day
            gl_gain("inhib",90)
            dcheck=location_dresscode_check("club")
            t_bonus = 10 if active9() in (0,5) and archetype_tier()>=3 else 0
            mood=clamp(mood+15+t_bonus+dcheck["mood_mod"]+check_full_set_bonus()["mood_bonus"]+sum(rating(k) for k in ("danc","dancero","dancpol"))//20)
            note="Вечер в клубе (выдержка %d). %s"%(rating("inhib"), dcheck["reaction"])
        elif key=="flirt":
            mood=clamp(mood+15)
            note="Я первой подошла познакомиться. Мы обменялись номерами."
            flirt21()
        elif key=="talk":
            mood=clamp(mood+5+rating("humint")//10)
            note="Разговорились с прохожей. Оказалось, мы любим одни и те же книги."
        elif key=="speech":
            note="Прочитала рассказ вслух и ответила на вопросы слушателей."
        elif key=="dance":
            gl_last-=10
            note="Выучила новую связку движений."
        elif key=="study":
            extra_xp = 10 if active9() in (1,2) and archetype_tier()>=2 else 0
            gl_gain("intel",rating("chess")//3 + extra_xp)
            if active9()==1: event9(1,"tiny","Самообучение")
            dcheck=location_dresscode_check("university")
            note="Закончила главу и выписала самое интересное. "+dcheck["reaction"]
        elif key=="think":
            note="Выполнила план без отвлечений."
