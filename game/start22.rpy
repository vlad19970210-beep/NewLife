# The persistent slots contain JSON scalars only, never references to live saves.
default persistent.nl22_slots = {}
default sandbox22 = False
default plan22 = {}
default draft22 = {}
default custom22 = False
default mode22 = False
default neutral22 = False
default base_mood22 = 55
default base_will22 = 75

init python:
    def lock22():
        set_build16("medium")
        set_shape16("wide_hips")
        set_height16("168")

    def fresh22():
        global neutral22, inclinations, plan22, look, persona
        neutral22 = True
        persona = None
        inclinations = [0]*len(arch_names)
        lock22()
        set_hair16("chestnut")
        set_hairstyle16("long_straight")
        look[6] = 0
        set_outfit16("jeans")
        plan22 = defaults22()

    def pages22():
        # key, title, lower bound, upper bound, neutral value
        pages = [("Основа", [(k,gl_names[k],0 if k in gl_attr[8:] else 1,50 if k=="stren_plus" else 100,0 if k in gl_attr[8:] else 40) for k in gl_attr])]
        for j in range(0,len(gl_skill),10):
            pages.append(("Навыки · %d"%(j//10+1),[(k,gl_names[k],0,100,0) for k in gl_skill[j:j+10]]))
        pages += [
            ("Самочувствие", [
                ("health","Здоровье",0,100,90),("water","Вода",0,100,80),("fullness","Сытость",0,100,70),
                ("gl_sleep","Бодрость",0,100,100),("sweat","Пот",0,100,25),("gl_pain","Боль",0,100,0),
                ("fatigue12","Усталость",0,100,0),("recovery12","Восстановление",0,100,100),
                ("cycle12","День цикла",1,phases12[0],7)]),
            ("Уход",[(k,t,0,100,v) for k,t,v in (("gl_skin","Кожа",75),("gl_hair","Волосы",75),("gl_teeth","Зубы",75),("gl_tan","Загар",0),("drive25","Либидо",50))]),
            ("Психология",[(k,t,0,100,v) for k,t,v in (
                ("mood","Настроение",55),("base_mood22","Фоновое настроение",55),("strain","Стресс",20),
                ("confidence18","Уверенность",50),("outlook18","Оптимизм",50),("burnout18","Выгорание",0),
                ("lonely18","Одиночество",15),("boundaries18","Личные границы",50),("faith10","Вера",60))]),
            ("Характер",[("nature.%d"%i,row[0],0,2,1) for i,row in enumerate(features10)]+[("belief","Религиозность",0,1,0)]+[("preference18.%d"%i,t,0,14,0) for i,t in enumerate(interests18)]),
            ("Страхи",[("fear18.%d"%i,row[0],0,100,15) for i,row in enumerate(worries18)]),
            ("Привычки",[("habits.%d"%i,t,0,100,0) for i,t in enumerate(habit12)]),
            ("Опыт и деньги",[
                ("money","Кошелёк, ₽",0,99999999,800),("bank26","Счёт, ₽",0,99999999,0),("reserve26","Накопления, ₽",0,99999999,0),
                ("food","Порции еды",0,999,2),("dates10","Свидания",0,999,0),("close10","Близость",0,999,0),
                ("shifts","Смен в кафе",0,9999,0),("gigs","Заказы",0,9999,0),("base_will22","Запас воли",50,150,75)]),
            ("Склонности",[("inclinations.%d"%i,t,0,2000000,0) for i,t in enumerate(arch_names)])]
        pages.insert(6,("Тело",[
            ("mass12","Изменение жировой массы", -30,50,0),
            ("muscle12","Прирост мышц",0,50,0)]))
        for half in range(2):
            pages.insert(-1,("Районы · %d"%(half+1),[("area.%d"%i,zones24[i][0],-100,100,0) for i in range(half*6,half*6+6)]))
        return pages

    def defaults22():
        return {k:v for name,rows in pages22() for k,t,a,b,v in rows}

    def current22():
        data = {}
        for k in defaults22():
            if k in ("mass12","muscle12"):
                data[k]=round(getattr(renpy.store,k)*10)
            elif k.startswith("area."):
                data[k]=reputation28(int(k.split(".")[1]))[2]
            elif k in gl_level:
                data[k]=base(k)
            elif "." in k:
                name,i=k.split(".")
                data[k]=getattr(renpy.store,name)[int(i)]
            else:
                data[k]=int(getattr(renpy.store,k))
        return data

    def apply22(data, initial=False):
        global gl_last, gl_will, past9, neutral22
        old = {} if initial else current22()
        for name,rows in pages22():
            for k,t,a,b,v in rows:
                n=max(a,min(b,int(data.get(k,v))))
                if old.get(k)==n: continue
                if k in ("mass12","muscle12"):
                    setattr(renpy.store,k,n/10.0)
                elif k.startswith("area."):
                    z=int(k.split(".")[1])
                    if n or not initial:
                        fame,reliable,style,rumour=reputation28(z)
                        local28[z]=(fame,reliable,n,rumour)
                        signed28[z]=True
                elif k in gl_attr or k in gl_skill:
                    set_base(k,n)
                    gl_points[k]=0
                    gl_used[k]=day
                elif "." in k:
                    key,i=k.split(".")
                    getattr(renpy.store,key)[int(i)]=n
                else:
                    setattr(renpy.store,k,bool(n) if k=="belief" else n)
        if initial:
            past9=[tuple(inclinations)]*7
        gl_last=stam_limit() if initial else min(gl_last,stam_limit())
        gl_will=will_limit() if initial else min(gl_will,will_limit())

    def begin22(live=False):
        global draft22,mode22
        draft22=current22() if live else dict(plan22)
        mode22=sandbox22

    def accept22(live):
        global plan22,custom22,sandbox22,draft22
        if live:
            if not sandbox22: return
            apply22(draft22)
            renpy.notify("Параметры обновлены")
        else:
            plan22=dict(draft22)
            custom22=plan22!=defaults22()
            sandbox22=mode22
        draft22={}

    def adjust22(k,lo,hi,delta):
        draft22[k]=min(hi,max(lo,draft22[k]+delta))

    def shown22(k,n):
        if k in ("mass12","muscle12"): return "%+.1f кг"%(n/10.0)
        if k.startswith("nature."): return features10[int(k[-1])][1][n]
        if k=="belief": return "Да" if n else "Нет"
        if k.startswith("inclinations."): return "%g"%(n/2500.0)
        return str(n)

    def visual_keys22():
        return ("hero","years","hair_id","hair_style","eye_color","lip_shape","skin_tone","start_outfit","start_lingerie","start_stockings","start_stockings_manual","start_makeup","look")

    def save22(i):
        import json
        data={k:getattr(renpy.store,k) for k in visual_keys22()}
        slots=dict(persistent.nl22_slots or {})
        slots[str(i)]=json.dumps([1,data,plan22,sandbox22],ensure_ascii=False)
        persistent.nl22_slots=slots
        renpy.save_persistent()
        renpy.notify("Сохранён набор %d"%i)

    def load22(i):
        global plan22,sandbox22,custom22,creator_tab,creator_face_zoom,creator_show_lingerie
        import json
        version,vis,data,mode=json.loads(persistent.nl22_slots[str(i)])
        data.setdefault("drive25",50)
        if version!=1 or set(data)!=set(defaults22()):
            renpy.notify("Набор от другой версии редактора")
            return
        for k in visual_keys22():
            setattr(renpy.store,k,list(vis[k]) if k=="look" else vis.get(k,False))
        lock22()
        plan22=dict(data)
        sandbox22=bool(mode)
        custom22=plan22!=defaults22()
        creator_face_zoom=False
        creator_show_lingerie=start_outfit=="base"
        creator_tab=0
        renpy.notify("Загружен набор %d"%i)

screen workshop22(live=False):
    modal True
    zorder 250
    style_prefix "edit"
    default pg22=0
    key "game_menu" action Hide("workshop22")
    add Solid("#0d1722")
    $ sections22=pages22()
    text ("Песочница" if live else "Свободная настройка") pos (38,24) size 30 bold True color "#91e3cc"
    text ("Изменения вступят в силу после применения." if live else "Изменяй базовые значения. Итоговые навыки зависят и от характеристик.") pos (40,71) size 17 color "#adc6d0"
    if not live:
        textbutton ("Песочница · вкл" if mode22 else "Песочница · выкл") pos (1000,30) action ToggleVariable("mode22") selected mode22
    vbox:
        pos (38,112)
        spacing 3
        for j22,section22 in enumerate(sections22):
            textbutton section22[0] action SetScreenVariable("pg22",j22) selected (pg22==j22) xsize 246 ysize 29 text_size 16 padding (12,4)
    frame:
        pos (304,112)
        xysize (940,502)
        padding (18,14)
        vbox:
            spacing 6
            for key22,label22,lo22,hi22,val22 in sections22[pg22][1]:
                $ n22=draft22[key22]
                $ small22=2500 if key22.startswith("inclinations.") else 1
                $ big22=small22*10 if hi22<1000000 or small22>1 else 1000
                fixed:
                    xysize (904,39)
                    text label22 size 17 yalign 0.5 xmaximum 295
                    for u22,delta22 in enumerate((-big22,-small22,small22,big22)):
                        if hi22>=10 or abs(delta22)==small22:
                            textbutton (("%+d"%(delta22//small22)).replace("-","−")) action Function(adjust22,key22,lo22,hi22,delta22) sensitive (n22>lo22 if delta22<0 else n22<hi22) xpos (300,380,660,740)[u22] xsize 74 text_size 16 padding (9,8)
                    text shown22(key22,n22) pos (556,19) anchor (0.5,0.5) size 16 color "#91e3cc"
                    textbutton "Сброс" action SetDict(draft22,key22,val22) xpos 821 text_size 15 padding (9,8)
            if sections22[pg22][0].startswith("Районы"):
                text "Мнение об одежде от −100 до +100. Слухи о личной жизни учитываются отдельно." size 16 color "#efd2a8"
            if sections22[pg22][0]=="Тело":
                text "Шаг 1 = 100 г. Изменения влияют на вес и состав тела, силуэт остаётся единым." size 16 color "#efd2a8"
            text ("Активация от %g очков. При равенстве действует первый в списке."%(threshold9()/2500.0) if pg22==len(sections22)-1 else "«Сброс» возвращает стартовое значение строки.") size 15 color "#adc6d0"
    text ("Песочница доступна в анкете во время игры." if mode22 else "Для обычной игры оставь песочницу выключенной.") pos (40,654) size 17
    textbutton "С нуля" pos (726,643) action SetVariable("draft22",defaults22())
    textbutton "Отмена" pos (869,643) action Hide("workshop22")
    textbutton "Применить" pos (1040,643) background "#256258" action [Function(accept22,live),Hide("workshop22")]
