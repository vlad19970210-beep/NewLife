# exercise: matrixdata indices 0..5. Store five independent immutable rows.
define moves34 = (
    ("push","Отжимания",3,("stren",)),
    ("press","Пресс",3,("vital",)),
    ("skipping_rope","Скакалка",3,("agil","react")),
    ("book_yoga","Йога",2,("sprt","agil")),
    ("hula_hoop","Обруч",2,("agil","react")),
    ("butt","Приседания",2,("stren","butt_tr")))
default routines34 = [(0,0,0,0,0,0) for _ in range(5)]
default names34 = ["Стандартная %d"%(i+1) for i in range(5)]
default push_record34 = 0
default last_push34 = 0

init python:
    def attire34():
        # NewLife's catalog has no PCloStyle2 or PPanSport flag.
        if worn46 or not use13 or hidden13: return 0
        def worn(slot,title):
            j=wear13[slot]
            return j is not None and 0<=j<len(raw15) and raw15[j][0]==title
        if not worn(1,"Фитнес кроп-топ") or not worn(2,"Леггинсы спортивные") or wear13[3]>=0:
            return 0
        return 1+int(worn(5,"Спортивный"))+int(worn(8,"Кеды"))

    def ready34():
        if place!=home25() and not room_ready39(11): return "Для тренировки вернись домой."
        if gl_last<stam_limit()//5: return "Сил меньше 20% от максимума. Нужно отдохнуть."
        if fullness<5: return "Перед тренировкой нужно поесть."
        if water<5: return "Перед тренировкой нужно попить."
        if not attire34(): return "Надень «Фитнес кроп-топ» и «Леггинсы спортивные» в гардеробе."
        return ""

    def reserve34(i):
        return (5*(10-attire34())+2)//(2 if moves34[i][2]==3 else 3)

    def totals34(row):
        return 5*sum(row),sum(n*reserve34(i) for i,n in enumerate(row))

    def problem34(row,program=False):
        if len(row)!=6 or any(type(n)!=int or n<0 or n>4 for n in row): return "Проверь длительность."
        if not any(row): return "Выбери длительность хотя бы одного упражнения."
        reason=ready34()
        if reason: return reason
        for i,n in enumerate(row):
            k=moves34[i][0]
            if n and k in sports33 and not stock30(k): return "Нужно купить: "+kit30[k]+"."
        mins,cost=totals34(row)
        if clock+mins>=1440: return "До полуночи не успеть."
        if gl_last<cost+int(program): return "Нужно сил: %d."%(cost+int(program))
        return ""

    def single34(i,n):
        return tuple(n if j==i else 0 for j in range(6))

    def exercise_options33(k):
        i=next((i for i,m in enumerate(moves34) if m[0]==k),None)
        if i is None: return []
        return [n for n in range(1,5) if not problem34(single34(i,n))]

    def exercise33(k,blocks):
        if blocks not in exercise_options33(k): return
        i=next(i for i,m in enumerate(moves34) if m[0]==k)
        perform34(i,blocks)

    def yoga34(blocks):
        global gl_will,gl_will_count,gl_will_bonus,yoga_day33,yoga_blocks33
        if yoga_day33!=day:
            yoga_day33,yoga_blocks33=day,0
        before=gl_will
        for j in range(min(blocks,4-yoga_blocks33)):
            gl_will=min(will_limit(),gl_will+renpy.random.randint(1,2))
            yoga_blocks33+=1
            if yoga_blocks33==4:
                gl_will_count+=1
                if gl_will_count>=20:
                    gl_will_count-=20
                    gl_will_bonus+=1
        return gl_will-before

    def perform34(i,blocks):
        # Apply tier costs once. gl_tick already handles food balance, sleep and wear.
        global clock,water,fullness,gl_last,sweat,mood,receipt30,last_push34,push_record34
        k,title,tier,skills=moves34[i]
        high=tier==3
        base_cost=5*(10-attire34())
        before=snap10()
        roll=renpy.random.randint
        clock+=5*blocks
        start=gl_last
        mood=clamp(mood+5)
        for j in range(blocks):
            for skill in skills:
                points=(roll(1,2) if len(skills)==1 else roll(0,1)) if high else roll(1,3)//3
                gl_gain(skill,points)
            gl_last-=(base_cost+roll(1,2))//2 if high else (base_cost+roll(0,2))//3
            fullness=max(0,fullness-(1 if high else roll(2,4)//3))
            water=max(0,water-(2 if high else 1+roll(1,3)//3))
            mood=clamp(mood+roll(1,3)//3)
            sweat=clamp(sweat+sweat30(5 if high else 3+roll(1,3)//3))
        receipt30="%s · %d мин · затрачено сил: %d"%(title,5*blocks,start-gl_last)
        if k=="book_yoga": receipt30+=" · Воля +%d"%yoga34(blocks)
        if k=="push":
            energy=min(fullness,200-fullness)
            last_push34=max(10*(rating("stren")+rating("vital")+gl_sleep+energy)//33+roll(-10,10),roll(1,5))
            receipt30+=" · Повторов: %d · Прежний рекорд: %d"%(last_push34,push_record34)
            if last_push34>push_record34:
                push_record34=last_push34
                receipt30+=" · Новый рекорд!"
        gl_tick("rope31" if high else "sport31",5*blocks,before)

    def set_move34(index,i,n):
        if index not in range(5) or i not in range(6) or n not in range(5): return
        k=moves34[i][0]
        if n and k in sports33 and not stock30(k): return
        row=routines34[index]
        routines34[index]=row[:i]+(n,)+row[i+1:]

    def name34(index,title):
        names34[index]=" ".join(title.split())[:22] or "Стандартная %d"%(index+1)

    def rename34(index):
        title=renpy.input("Название программы. Пустая строка вернёт стандартное имя.",default=names34[index],length=22,exclude="[]{}")
        name34(index,title)

    def start34(index):
        global receipt30
        row=routines34[index]
        reason=problem34(row,True)
        if reason:
            receipt30=reason
            return
        for i,n in enumerate(row):
            if n:
                perform34(i,n)
                break
        renpy.set_screen_variable("queue34",tuple((j,v) for j,v in enumerate(row) if v and j>i))

    def next34():
        global receipt30
        pending=renpy.get_screen_variable("queue34")
        if not pending: return
        i,n=pending[0]
        # QSP auto1..5 continue even after the initial 20% gate is crossed.
        k=moves34[i][0]
        if (place!=home25() and not room_ready39(11)) or not attire34() or (k in sports33 and not stock30(k)) or clock+5*n>=1440 or gl_last<reserve34(i)*n:
            receipt30="Продолжение недоступно. Проверь время, форму и запас сил."
            return
        perform34(i,n)
        renpy.set_screen_variable("queue34",pending[1:])

screen training34(page34,index34,pending34):
    $ program34=page34=="plans"
    $ row34=routines34[index34]
    $ duration34,cost34=totals34(row34)
    $ warn34=problem34(row34,True) if program34 else ready34()
    vbox:
        spacing 6
        hbox:
            spacing 14
            text ("Силы %d / %d   ·   Сытость %d   ·   Вода %d   ·   Воля %d / %d   ·   Бонус формы %d"%(gl_last,stam_limit(),fullness,water,gl_will,will_limit(),attire34())) size 17 color "#91e3cc"
        if pending34:
            text ("Выполняется программа «%s»"%names34[index34]) size 21
            for j34,n34 in pending34:
                text ("%s · %d мин"%(moves34[j34][1],n34*5)) size 18
            hbox:
                spacing 18
                textbutton "Следующее упражнение" action Function(next34) text_size 19
                textbutton "Завершить досрочно" action SetScreenVariable("queue34",()) text_size 19
        else:
            if program34:
                hbox:
                    spacing 10
                    for slot34 in range(5):
                        textbutton ("№ %d"%(slot34+1)) action SetScreenVariable("slot_index34",slot34) selected (slot34==index34) text_size 16 padding (12,3)
                    text names34[index34] yalign 0.5 size 17 xmaximum 310
                    textbutton "Переименовать" action Function(renpy.invoke_in_new_context,rename34,index34) text_size 16 padding (10,3)
                    text ("Всего %d мин · %d сил"%(duration34,cost34)) size 16 color "#efc388" yalign 0.5
            for idx34,m34 in enumerate(moves34):
                $ key34=m34[0]
                $ missing34=key34 in sports33 and not stock30(key34)
                hbox:
                    spacing 12
                    text m34[1] xsize 155 size 18 yalign 0.5
                    for count34 in range(0 if program34 else 1,5):
                        $ enabled34=(not count34 or not missing34) if program34 else not problem34(single34(idx34,count34))
                        textbutton ("%d мин"%(count34*5) if count34 else "Пропуск") action (Function(set_move34,index34,idx34,count34) if program34 else Function(exercise33,key34,count34)) selected (program34 and count34==row34[idx34]) sensitive enabled34 text_size 16 xsize 90 padding (6,3)
                    text ("Нет инвентаря" if missing34 else "До %d сил за 5 мин"%reserve34(idx34)) size 16 yalign 0.5 color "#bacdda"
                    if program34:
                        text ("%d мин"%(row34[idx34]*5)) size 16 color "#91e3cc" yalign 0.5
            hbox:
                spacing 14
                if program34:
                    textbutton "Начать программу" action Function(start34,index34) sensitive (not warn34) text_size 17 padding (10,4)
                text (warn34 or ("Настройки сохраняются автоматически." if program34 else "Рекорд отжиманий: %d   ·   Йога с восстановлением воли: ещё %d мин"%(push_record34,20-5*(yoga_blocks33 if yoga_day33==day else 0)))) size 16 color "#efc388" yalign 0.5 xmaximum 845
