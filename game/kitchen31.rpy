# Girl Life vp 0.17: kit_din, food, hourly_events, body. The last column
# is the game variable fat, not grams or dietary calories.
define portions31 = (
    ("Лёгкая",20,10,40,4),
    ("Обычная",25,15,60,8),
    ("Большая",30,20,100,14))
define cafe_fat31 = (4,8,8,6,12,0,2,3,0,1,6)
default warm31 = {}
default trash31 = 0
default balance31 = 0
default buffer31 = None
default closed31 = -1
default eaten31 = []
default yesterday31 = ""
default kitchen_note31 = ""
default kitchen_ready31 = False

init python:
    def setup_kitchen31():
        global kitchen_ready31
        if kitchen_ready31: return
        if not stock30("dish_plates") and not dirty30 and "home" not in warm31:
            change30("dish_plates",1)
        if not stock30("dish_soap"): change30("dish_soap",10)
        kitchen_ready31=True

    config.after_load_callbacks.append(setup_kitchen31)

    def endurance31():
        return rating("vital") if buffer31 is None else buffer31

    def track31(name,points,portion=True,counted=False,extra=0):
        global balance31,intake12
        if portion and not counted: intake12+=1
        balance31+=points+extra
        eaten31.insert(0,(clock,name,points,extra))
        del eaten31[30:]

    def restore31(name,sat,drink,hp,joy,points,portion=True):
        global fullness,health,water,mood
        # NewLife caps fullness at 100. Convert overflow before it is lost.
        extra=max(0,fullness+sat-100)//4 if sat else 0
        track31(name,points,portion,extra=extra)
        fullness=clamp(fullness+sat)
        health=clamp(health+hp)
        water=clamp(water+drink)
        mood=clamp(mood+joy)

    def food_tick31(key,mins):
        global balance31,fullness
        if mins<=0: return
        if key in ("run","dance","cheer12","sport31","rope31"):
            # Exercise tier costs are scaled to the length of the activity.
            if key in ("sport31","rope31"): balance31-=3 if key=="sport31" else 2
            if key in ("run","dance","cheer12"): balance31-=2
            balance31-=sum(renpy.random.randint(1,6)//6 for _ in range(mins//5))
        for _ in range(max(0,clock//60-(clock-mins)//60)):
            v=endurance31()
            if fullness<=10+v//20 and balance31>2+v//20:
                balance31-=2
                fullness=clamp(fullness+6)
            elif fullness<=25+v//10 and balance31>0:
                balance31-=1
                fullness=clamp(fullness+3)
            elif fullness==0:
                balance31-=1
                fullness=8

    def settle_food31(previous_mass):
        global mass12,buffer31,balance31,closed31,yesterday31
        if closed31>=day: return
        closed31=day
        v=endurance31()
        buffer31=v+int(v<rating("vital"))-int(v>rating("vital"))
        before=balance31
        shift=1 if before>20+buffer31//10 else -1 if before<-(5+buffer31//10) else 0
        # Keep the existing NewLife scale and exempt states. Replace only
        # the previous meal-count contribution and update the recorded weight.
        if not expecting12 and day-birth12>42:
            mass12=max(-3.0,min(5.0,previous_mass+shift*.025))
            if trend12 and trend12[0][0]==day-1:
                row=trend12[0]
                trend12[0]=row[:5]+(weight12(),)+row[6:]
        balance31=0 if shift else int(before/4)
        yesterday31="Вчера · баланс %+d   ·   изменение массы от питания %+.3f кг"%(before,mass12-previous_mass)
        eaten31.clear()

    def kitchen_here31(site):
        if site=="dorm": return place=="Кампус" and cp_room=="kitchen" and cp_student()
        return site=="home" and place==home25()

    def cook_block31(site):
        if site in warm31: return "Сначала съешь готовую порцию"
        if food<1: return "Нет обычных продуктов"
        if site=="home" and not stock30("dish_plates"):
            return "Вымой посуду" if dirty30 else "Купи тарелки в отделе «Для дома»"
        return ""

    def recipes31(site):
        if not kitchen_here31(site): return {}
        rows={}
        def add(key,caption,n):
            if clock+n<1440: rows[key]=(caption+" · %d мин"%n,n)
        if site in warm31:
            i=warm31[site]
            add("serve","Съесть · "+portions31[i][0].lower()+" порция",portions31[i][2])
        elif not cook_block31(site):
            for i,(name,prep,eat,sat,points) in enumerate(portions31):
                add("now%d"%i,"Приготовить и съесть · "+name.lower(),prep+eat)
                add("later%d"%i,"Оставить на потом · "+name.lower(),prep)
        if site=="home" and home_cooked: add("family","Поесть из семейного запаса",15)
        if stock30("food_diet"): add("diet","Диетическое блюдо",20)
        if stock30("food_biscuits"): add("cookie","Печенье к чаю",5)
        if food and not stock30("food_sandwich") and not home_lunch_bag: add("pack","Сделать бутерброд с собой",5)
        if site=="home" and dirty30 and stock30("dish_soap"): add("clean","Вымыть посуду",3*dirty30)
        if site=="home" and dirty30 and stock30("tech_dishwasher") and stock30("dish_soap")>=dirty30:
            rows["machine"]=("Посудомойка · сразу · средство × %d"%dirty30,0)
        if trash31>3: add("trash","Вынести мусор",3)
        return rows

    def kitchen_act31(site,key):
        global kitchen_note31,food,trash31,dirty30,mood,home_cooked
        row=recipes31(site).get(key)
        if not row: return
        caption,mins=row
        if mins: effort26(mins,"kitchen31")
        kitchen_note31=caption
        if key in ("clean","machine"):
            dishes30(key=="machine")
            return
        if key=="trash":
            trash31=0
            return
        if key=="pack":
            food-=1
            change30("food_sandwich",1)
            return
        if key in ("cookie","diet"):
            item="food_diet" if key=="diet" else "food_biscuits"
            change30(item,-1)
            meal30(item)
        else:
            if key=="family":
                home_cooked-=1
                i=1
            elif key=="serve":
                i=warm31.pop(site)
                if site=="home": dirty30+=1
            else:
                i=int(key[-1])
                food-=1
                trash31+=1
                mood=clamp(mood-5)
                if site=="home":
                    change30("dish_plates",-1)
                    home_mark_routine("chore")
                if key.startswith("later"):
                    warm31[site]=i
                    return
                if site=="home": dirty30+=1
            name,prep,eat,sat,points=portions31[i]
            restore31(name+" порция",sat,sat,10,10,points)
        if site=="home": home_mark_routine("bfast" if clock<720 else "dinner")

screen kitchen31(site):
    default diary31=False
    style_prefix "edit"
    key "game_menu" action Return("exit")
    add Solid("#0d1722")
    text ("Домашняя кухня" if site=="home" else "Кухня общежития") pos (38,27) size 30 bold True
    text ("%02d:%02d    ·    Сытость %d    ·    Вода %d    ·    Настроение %d"%(clock//60,clock%60,fullness,water,mood)) pos (420,35) size 18
    textbutton "Назад" action Return("exit") pos (1100,24)
    frame:
        pos (36,90)
        xysize (605,545)
        padding (21,19)
        vbox:
            spacing 11
            text "Холодильник" size 23 bold True color "#91e3cc"
            text ("Продукты × %d   ·   Диетические блюда × %d"%(food,stock30("food_diet"))) size 18
            text ("Готовая порция · "+(portions31[warm31[site]][0].lower() if site in warm31 else "нет")) size 18
            if site=="home":
                text ("Семейный запас × %d   ·   Тарелки %d чист. / %d грязн."%(home_cooked,stock30("dish_plates"),dirty30)) size 17
            else:
                text "В общежитии посуда общая." size 17
            text ("Мусор × %d   ·   Приёмов пищи сегодня %d"%(trash31,intake12)) size 17
            text "Питательность" size 22 bold True color "#91e3cc"
            for title31,prep31,eat31,sat31,points31 in portions31:
                text ("%s   ·   сытость +%d   ·   вода +%d   ·   баланс +%d"%(title31,sat31,sat31,points31)) size 16
            text "Диетическая   ·   сытость +50   ·   вода +50   ·   баланс +1" size 16
            text ("Баланс %+d   ·   Вес %.3f кг"%(balance31,weight12())) size 20 color "#efc388"
            text "Баланс в игровых единицах. Избыток сытости повышает его, голод и тренировки снижают." size 16 xmaximum 550 color "#bacdda"
            if yesterday31:
                text yesterday31 size 15 xmaximum 550
    frame:
        pos (655,90)
        xysize (589,545)
        padding (19,17)
        vbox:
            spacing 9
            hbox:
                spacing 12
                textbutton "Действия" action SetScreenVariable("diary31",False) selected (not diary31) text_size 18
                textbutton "Питание за день" action SetScreenVariable("diary31",True) selected diary31 text_size 18
            hbox:
                viewport id "meals31":
                    mousewheel True
                    draggable True
                    xysize (530,453)
                    vbox:
                        spacing 6
                        if diary31:
                            if not eaten31:
                                text "Сегодня записей ещё нет." size 18
                            for moment31,name31,value31,excess31 in eaten31:
                                text ("%02d:%02d   %s   %+d"%(moment31//60,moment31%60,name31,value31)+("   ·   избыток +%d"%excess31 if excess31 else "")) size 16 xmaximum 510
                        else:
                            if cook_block31(site):
                                text cook_block31(site) size 17 color "#efc388"
                            for action31,row31 in recipes31(site).items():
                                textbutton row31[0] action Function(kitchen_act31,site,action31) xsize 514 text_size 17 padding (10,8)
                            if dirty30 and not stock30("dish_soap") and site=="home":
                                text "Для мытья посуды нужно средство." size 16
                            elif site=="home" and stock30("tech_dishwasher") and dirty30>stock30("dish_soap"):
                                text ("Для посудомойки нужно доз средства: %d"%dirty30) size 16
                            if clock>=1437:
                                text "До полуночи не успеть." size 16
                vbar value YScrollValue("meals31") xsize 10 ysize 453 unscrollable "hide" base_bar Solid("#354959") thumb Solid("#91e3cc")
    text kitchen_note31 pos (42,659) size 18 color "#efc388" xmaximum 1160
