default water = 80
default tab = 0
default outfit = 0
default madeup = False
default tried = 0
default party = 0
define pages = ("Место","Занятия","Уход","Гардероб","Общение")
define clothing = (("Базовый образ",0),("Платье с разрезом",35),("Мини и каблуки",55),("Клубный образ",75))

init python:
    def desk_pay():
        base_pay = 150+2*rating("intel")+rating("compskl")
        dcheck = location_dresscode_check("office")
        return int(round(base_pay * archetype_pay_mult("desk") * dcheck["pay_mult"]))

    def travel_cost():
        return 3+feet25//35+(max(0,5-rating("heels")//10) if shoes25() else 0)

    def options_here():
        return [(k,title,info,blocked25(k) or why) for k,title,info,why in raw_options25()]

    def raw_options25():
        if tab==1:
            cost=max(8, int(round((25-rating("run")//10) * (0.7 if active9()==6 and archetype_tier(6)>=2 else 1.0))))
            return [
                ("run","Пробежка","1 ч   /   −%d сил"%cost,"Нужен отдых" if gl_last<cost else "Мало воды" if water<20 else "Нужно поесть" if fullness<15 else ""),
                ("study","Почитать книгу","1 ч   /   опыт интеллекта",""),
                ("think","Тренировать волю","30 мин   /   опыт воли",""),
                ("dance","Репетиция танца","30 мин   /   современные танцы","Нужно 10 сил" if gl_last<10 else "")]
        if tab==2:
            return [
                ("heels","Походка на каблуках","30 мин   /   −5 сил","Нужно 5 сил" if gl_last<5 else ""),
                ("makeup","Сделать макияж","30 мин   /   привлекательность",""),
                ("care","Уход за кожей","30 мин   /   кожа +15","Сегодня уже был уход" if tried==day else "")]
        if tab==3:
            rows=[]
            for i,(name,limit) in enumerate(clothing):
                req=max(0,limit-gl_fit)
                rows.append(("set%d"%i,name,"Выдержка от %d"%req if req else "Без ограничений","На мне" if not use13 and wardrobe9[0]<0 and outfit==i else "Нужна выдержка %d"%req if rating("inhib")<req else ""))
            rows.append(("party","Вечеринка 18+","2 ч   /   настроение и выдержка","С 18:00 до 21:30" if not 1080<=clock<=1290 else "Уже была сегодня" if party==day else ""))
            return rows
        if tab==4:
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
        return rows

    def extra(key):
        global use13
        global water,gl_last,sweat,note,madeup,tried,outfit,party,mood,cosmetic9
        if key=="drink":
            renpy.store.bladder25=clamp(bladder25+(100-water)//3)
            water=100
            note="Попила воды."
        elif key=="run":
            rcost=max(8, int(round((25-rating("run")//10) * (0.7 if active9()==6 and archetype_tier(6)>=2 else 1.0))))
            gl_last-=rcost
            event9(6,"small","Пробежка")
            if active9()==6 and archetype_tier(6)>=3:
                mood=clamp(mood+5)
            dcheck=location_dresscode_check("Парк")
            mood=clamp(mood+dcheck["mood_mod"]+check_full_set_bonus()["mood_bonus"])
            note="Пробежала круг в парке. "+dcheck["reaction"]
        elif key=="heels":
            gl_last-=5
            note="Тренирую походку. На каблуках теперь легче сохранять равновесие."
        elif key=="makeup":
            madeup=True
            cosmetic9=2
            wear13[11]=139
            note="Макияж продержится до душа или сна."
        elif key=="care":
            tried=day
            note="Уделила полчаса уходу за кожей."
        elif key.startswith("set"):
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
            extra_xp = 10 if active9() in (2,7) and archetype_tier()>=2 else 0
            gl_gain("intel",rating("chess")//3 + extra_xp)
            if active9()==7: event9(7,"tiny","Самообучение")
            dcheck=location_dresscode_check("university")
            note="Закончила главу и выписала самое интересное. "+dcheck["reaction"]
        elif key=="think":
            note="Выполнила план без отвлечений."
