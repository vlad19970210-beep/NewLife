# Source: item_stock_db (vp 0.17). Item ID, title, pack size, limit, price.
define shelves30 = {
    "food": (
        ('food_basic', 'Обычная еда', 1, 0, 80),
        ('food_diet', 'Диетическая еда', 1, 0, 80),
        ('food_biscuits', 'Печенье к чаю', 10, 0, 400),
        ('food_water', 'Бутылка воды', 1, 1, 100),
        ('food_sandwich', 'Бутерброд', 1, 1, 100),
    ),
    "beauty": (
        ('cosmetics', 'Косметика', 50, 0, 1300),
        ('moisturiser', 'Увлажняющий крем', 30, 0, 2100),
        ('deodorant', 'Дезодорант', 40, 0, 200),
        ('tampons', 'Тампоны', 20, 0, 400),
        ('sanitary_pads', 'Прокладки', 20, 0, 100),
        ('shampoo', 'Шампунь', 30, 0, 250),
        ('makeup_wipes', 'Салфетки для снятия макияжа', 10, 0, 50),
        ('travel_makeup', 'Дорожный набор для макияжа', 10, 0, 700),
        ('mouthwash', 'Ополаскиватель для рта', 20, 0, 150),
        ('comb', 'Расчёска', 1, 1, 150),
        ('travel_mirror', 'Карманное зеркальце', 1, 1, 1150),
    ),
    "hardware": (
        ('dish_soap', 'Средство для мытья посуды', 20, 0, 500),
        ('laundry_soap', 'Стиральный порошок', 30, 0, 500),
        ('dish_plates', 'Тарелки', 5, 0, 450),
        ('sewing_fabric', 'Ткань', 5, 0, 250),
        ('sewing_kit', 'Швейный набор', 1, 1, 500),
        ('umbrella', 'Зонт', 1, 1, 1000),
        ('desk', 'Письменный стол', 1, 1, 10000),
    ),
    "tech": (
        ('tech_tv', 'Маленький телевизор', 1, 1, 15000),
        ('plasma_tv', 'Большой плазменный телевизор', 1, 1, 30000),
        ('tech_computer', 'Компьютер', 1, 1, 40000),
        ('tech_game_ds', 'Компьютерная игра "Dead Sunset"', 1, 1, 800),
        ('tech_dishwasher', 'Посудомоечная машина', 1, 1, 28000),
        ('tech_washing_machine', 'Стиральная машина', 1, 1, 30000),
        ('tech_camera', 'Фотоаппарат', 1, 1, 20000),
        ('tech_webcam', 'Веб-камера', 1, 1, 2000),
    ),
    "sports": (
        ('skipping_rope', 'Скакалка', 1, 1, 500),
        ('hula_hoop', 'Обруч', 1, 1, 1500),
        ('book_yoga', 'Книга по йоге', 1, 1, 1500),
        ('refill_bottle', 'Многоразовая бутылка для воды', 1, 1, 1000),
    ),
    "kiosk": (
        ('mag_fashion', 'Журнал мод', 1, 1, 150),
        ('mag_computer', 'Компьютерный журнал', 1, 1, 150),
        ('mag_biography', 'Биографический журнал', 1, 1, 150),
        ('mag_cooking', 'Кулинарный журнал', 1, 1, 150),
        ('mag_knitting', 'Журнал по вязанию', 1, 1, 150),
        ('mag_fitness', 'Журнал о фитнесе', 1, 1, 150),
    ),
    "market": (
        ('dish_soap', 'Средство для мытья посуды', 10, 0, 225),
        ('laundry_soap', 'Стиральный порошок', 15, 0, 225),
        ('dish_plates', 'Тарелки', 5, 0, 400),
        ('cosmetics', 'Косметика', 25, 0, 600),
        ('tampons', 'Тампоны', 10, 0, 175),
        ('sanitary_pads', 'Прокладки', 10, 0, 40),
        ('umbrella', 'Зонт', 1, 1, 1000),
        # Append to preserve saved cart30 indices (umbrella stays at 6).
        ('razor', 'Бритвы', 10, 0, 100),
    ),
}

define aisle30 = dict(food="Продукты",beauty="Уход",hardware="Для дома",tech="Техника",sports="Спорт",kiosk="Киоск",market="Рынок")
# Aliases access the original campus stock directly, even on rollback/load.
define shared30 = dict(food_biscuits="Печенье",food_water="Вода",food_sandwich="Бутерброд",shampoo="Шампунь",tampons="Тампоны",sanitary_pads="Прокладки")
define kit30 = {r[0]:r[1] for rows in shelves30.values() for r in rows}
default inventory30 = {}
default cart30 = {}
default bottle30 = 0
default cream30 = 0
default creams30 = (0,0)
default deo30 = 0
default receipt30 = ""
default dirty30 = 0

init python:
    def stock30(key):
        if key=="food_basic": return food
        if key in shared30: return cp_stock.get(shared30[key],0)
        return inventory30.get(key,0)

    def change30(key,n):
        global food
        if key not in kit30 or stock30(key)+n<0: return False
        if key=="food_basic": food+=n
        elif key in shared30: cp_stock[shared30[key]]=stock30(key)+n
        else: inventory30[key]=stock30(key)+n
        return True

    def open30():
        return place=="Магазин" and 480<=clock<1260

    def total30():
        return sum(shelves30[s][i][4]*n for (s,i),n in cart30.items())

    def pending30(key):
        return sum(shelves30[s][i][2]*n for (s,i),n in cart30.items() if shelves30[s][i][0]==key)

    def adjust30(s,i,n):
        global receipt30
        if not open30() or s not in shelves30 or i not in range(len(shelves30[s])) or n not in (-1,1): return
        key,name,qty,cap,price=shelves30[s][i]
        if n>0 and cap and stock30(key)+pending30(key)+qty>cap: return
        new=cart30.get((s,i),0)+n
        if new>0: cart30[(s,i)]=new
        else: cart30.pop((s,i),None)
        receipt30=""

    def pay30():
        global receipt30
        if not cart30 or not open30(): return
        # Validate all rows together, including shared limits across departments.
        additions={}
        for (s,i),n in cart30.items():
            if s not in shelves30 or i not in range(len(shelves30[s])) or type(n)!=int or n<=0: return
            key,name,qty,cap,price=shelves30[s][i]
            additions[key]=additions.get(key,0)+qty*n
            if cap and stock30(key)+additions[key]>cap:
                receipt30="Проверь лимит · "+name
                return
        cost=total30()
        if not spend_any26(cost):
            receipt30="Не хватает %d ₽."%(cost-funds26())
            return
        for key,n in additions.items(): change30(key,n)
        receipt30="Покупка · %d уп. на %d ₽. Товары в инвентаре."%(sum(cart30.values()),cost)
        record26(receipt30)
        cart30.clear()

    def now30():
        return day*1440+clock

    def sweat30(n):
        if n<=0 or deo30<=now30(): return n
        return renpy.random.randint(n//3,2*(n+1)//3)

    def rain30():
        global madeup,cosmetic9,note
        if madeup and "дождь" in home_weather_line().lower():
            if stock30("umbrella"):
                note+=" Зонт защитил макияж от дождя."
            else:
                madeup,cosmetic9,wear13[11]=False,1,-1
                note+=" Дождь смыл макияж."

    def mk_stock30():
        return "cosmetics" if place==home25() else "travel_makeup"

    def mk_reason30():
        if place!=home25() and not stock30("travel_mirror"): return "Нужно карманное зеркало"
        if not stock30(mk_stock30()): return "Нет косметики" if place==home25() else "Нужен дорожный набор"
        return ""

    def plate30():
        global dirty30
        if change30("dish_plates",-1): dirty30+=1

    def dishes30(machine=False):
        global dirty30,mood
        if machine and not stock30("tech_dishwasher"): return
        if dirty30 and change30("dish_soap",-dirty30 if machine else -1):
            if not machine: mood=clamp(mood-5)
            change30("dish_plates",dirty30)
            dirty30=0

    def shower30():
        global deo30,gl_hair
        deo30=0
        if change30("shampoo",-1): gl_hair=100

    def meal30(key):
        global fullness,health,water,mood
        f,w,h,m={"food_water":(0,50,0,0),"food_sandwich":(40,60,10,0),"food_biscuits":(20,0,10,1),"food_diet":(50,50,20,2)}[key]
        if key=="food_water":
            water=clamp(water+w)
        else:
            restore31(kit30[key],f,w,h,m,{"food_sandwich":5,"food_biscuits":6,"food_diet":1}[key])

    def homeitem30(k):
        return (k.startswith("tech_") and k!="tech_camera") or k in ("razor","food_basic","food_diet","dish_soap","laundry_soap","dish_plates","desk","plasma_tv","sewing_fabric","sewing_kit","cosmetics","shampoo")

    def choices30(k):
        # Each tuple is caption, minutes, units consumed, action ID.
        if k not in kit30 or stock30(k)<1 or (homeitem30(k) and place!=home25()): return []
        if k in devices33 or k in sports33: return quick33(k)
        rows=[]
        def opt(title,n,units=0,mode=""):
            if clock+n<1440 and units<=stock30(k): rows.append((title,n,units,mode))
        if k=="razor":
            if shave_menu45==3:
                if leg_length45()>=4: opt("Побрить ноги",5,blades45(),"legs")
                opt("Никогда не бриться",0,0,"off")
            else: opt("Только ноги",0,0,"enable")
        elif k in care301:
            if not reason301(k): opt("Использовать",2)
        elif k in ("laundry_soap","tech_washing_machine"):
            if wash_plan301("home"): opt("Включить машину",5)
        elif k in ("food_diet","food_biscuits","food_water","food_sandwich"):
            opt("Выпить" if k=="food_water" else "Съесть",dict(food_diet=20,food_biscuits=5,food_water=1,food_sandwich=5)[k],1)
        elif k=="food_basic" and not cook_block31("home"): opt("Приготовить и съесть",40,1)
        elif k=="refill_bottle":
            if bottle30: opt("Пить · осталось %d/4"%bottle30,1,0,"sip")
            if bottle30<4 and place==home25(): opt("Наполнить",1,0,"fill")
        elif k.startswith("mag_"): opt("Прочитать",30,1)
        elif k=="moisturiser" and cream30<=now30(): opt("Нанести крем",5,1)
        elif k=="deodorant" and deo30<=now30(): opt("Нанести",1,1)
        elif k=="makeup_wipes" and madeup: opt("Снять макияж",5,1)
        elif k=="comb": opt("Причесаться",2)
        elif k=="mouthwash": opt("Прополоскать рот",1,1)
        elif k=="cosmetics" or (k=="travel_makeup" and stock30("travel_mirror")):
            for level,n,qty,title in ((2,3,1,"Лёгкий"),(3,5,2,"Стрелки"),(6,10,3,"Глянец")):
                if not madeup or cosmetic9<level: opt(title,n,qty,level)
        elif k=="dish_soap" and dirty30: opt("Вымыть посуду",dirty30*3,1)
        elif k=="tech_dishwasher" and dirty30 and stock30("dish_soap")>=dirty30: opt("Загрузить",0)
        return rows

    def use30(k,mode=""):
        global receipt30,dirty30,gl_skin,gl_teeth,gl_hair,sweat,fullness,mood,water
        global madeup,cosmetic9,bottle30,cream30,creams30,deo30
        global shave_menu45,shaved_at45,arousal9
        row=next((x for x in choices30(k) if x[3]==mode),None)
        if not row: return
        if k in sports33: return exercise33(k,1)
        if k in devices33: return media_action33(shortcuts33[k])
        if k=="food_basic":
            kitchen_act31("home","now1")
            receipt30=kitchen_note31
            return
        if k in care301: return care_action301(k)
        if k in ("tech_washing_machine","laundry_soap"): return wash301("home")
        if k.startswith("mag_") and not allow_read38(False): return
        title,n,qty,_=row
        if qty and k!="dish_soap" and not change30(k,-qty): return
        if n: effort26(n,"inventory30")
        receipt30="%s · %s · %d мин"%(kit30[k],title,n)
        if k=="razor":
            if mode=="legs":
                shaved_at45=now30()
                arousal9=min(150,arousal9+5)
            else: shave_menu45=3 if mode=="enable" else 0
        elif k.startswith("food_"): meal30(k)
        elif mode=="fill": bottle30=4
        elif mode=="sip":
            bottle30-=1
            meal30("food_water")
        elif k.startswith("mag_"):
            mood=clamp(mood+5)
            if k=="mag_computer": gl_gain("compskl",1)
            if k=="mag_fashion": gl_gain("makupskl",1)
            if k=="mag_knitting": gl_gain("sewng",renpy.random.randint(1,3))
        elif k=="moisturiser":
            cream30=now30()+600
            creams30=(day,1 if creams30[0]!=day else creams30[1]+1)
            if creams30[1]<=2: gl_skin=clamp(gl_skin+2)
        elif k=="deodorant":
            deo30=now30()+1440
            sweat=max(0,sweat-2)
        elif k=="makeup_wipes":
            madeup,cosmetic9,wear13[11]=False,1,-1
        elif k in ("cosmetics","travel_makeup"):
            madeup,cosmetic9,wear13[11]=True,mode,{2:139,3:137,6:136}[mode]
            gl_gain("makupskl",renpy.random.randint(1,3))
        elif k=="mouthwash": gl_teeth=100
        elif k=="comb": gl_hair=100
        elif k in ("dish_soap","tech_dishwasher"):
            dishes30(k=="tech_dishwasher")

init python:
    def hint30(k):
        if homeitem30(k) and place!=home25(): return "Дома"
        if k in sports33: return ready34() or "Не хватает времени или сил"
        if k=="tech_dishwasher" and dirty30: return "Нужно доз средства: %d"%dirty30
        if k in devices33: return block33(shortcuts33[k])
        if k=="moisturiser" and cream30>now30(): return "Ещё %d мин до следующего применения"%(cream30-now30())
        if k=="food_basic": return cook_block31("home") or "Слишком поздно"
        if k in care301: return reason301(k)
        if k in ("tech_washing_machine","laundry_soap"):
            if not dirty_count301(): return "Нет грязных вещей"
            if not machine301(): return "Нужны машина и порошок"
            return "До полуночи не успеть"
        return dict(shampoo="Расходуется в душе",
            travel_makeup="Нужно зеркальце или снять макияж",travel_mirror="Для дорожного набора",
            tech_game_ds="Нужен компьютер",tech_webcam="Нужен компьютер",cosmetics="Проверь остаток или сними макияж",
            dish_soap="Нет грязной посуды",dish_plates="Используются при еде",sewing_kit="Открой «Шитьё» вверху списка",
            sewing_fabric="Открой «Шитьё» вверху списка",umbrella="Защищает макияж от дождя",makeup_wipes="Макияж уже снят",
            tech_dishwasher="Нужны средство и грязная посуда",laundry_soap="Для стирки",tech_washing_machine="Для стирки с порошком",
            deodorant="До душа или конца действия",moisturiser="Повторно через 10 часов",refill_bottle="Наполни дома").get(k,"Нужно время или силы")

screen shop30(browse=False):
    style_prefix "edit"
    default slot_index34=0
    default closetpage46=0
    default queue34=()
    default active_device35=""
    default page33="media"
    default doc38=0
    default section30="food" if browse else "bag"
    key "game_menu" action Return("exit")
    add Solid("#0d1722")
    text "Покупки и вещи" pos (38,27) size 30 bold True
    text ("%s   ·   %02d:%02d      Наличные %d ₽     Счёт %d ₽"%(place,clock//60,clock%60,money,bank26)) pos (360,36) size 18
    textbutton "К игре" pos (1100,24) action Return("exit")
    hbox:
        pos (38,91)
        spacing 8
        textbutton "Инвентарь" action SetScreenVariable("section30","bag") selected (section30=="bag") text_size 17 padding (12,10)
        if size46 and not open30():
            textbutton "Одежда" action SetScreenVariable("section30","wardrobe46") text_size 17 padding (10,10)
        textbutton "Быт" action SetScreenVariable("section30","house") selected (section30=="house") text_size 17 padding (10,10)
        if place==home25():
            textbutton "Кухня" action Return("kitchen31") text_size 17 padding (10,10)
        if open30():
            for s30,label30 in aisle30.items():
                textbutton label30 action SetScreenVariable("section30",s30) selected (section30==s30) text_size 17 padding (12,10)
            textbutton ("Корзина · %d"%sum(cart30.values())) action SetScreenVariable("section30","cart") selected (section30=="cart") text_size 17 padding (12,10)
        elif place!="Магазин":
            textbutton ("В магазин · %d мин"%trip24("Магазин")) action Return("travel") sensitive (clock+trip24("Магазин")<1440 and not open_date20()) text_size 17
        if not open30():
            text "Магазин открыт с 08:00 до 21:00" size 17 yalign 0.5
    frame:
        pos (36,153)
        xysize (1208,423)
        padding (18,16)
        if section30=="wardrobe46":
            use wardrobe46(closetpage46)
        elif section30=="owned44":
            use owned_view44
        elif section30=="goods44":
            use stock_view44
        elif section30=="clinic":
            use clinic38(doc38)
        elif section30=="books":
            use books37
        elif section30=="equipment":
            use equipment33(page33,slot_index34,queue34,active_device35)
        elif section30=="sewing":
            use sewing32
        elif section30=="house":
            use household301
        else:
            vbox:
                spacing 10
                if section30=="bag":
                    fixed:
                        xysize (1130,24)
                        textbutton "Покупки" xpos 410 action SetScreenVariable("section30","goods44") text_size 17 padding (10,2)
                        textbutton "Клиника" xpos 1015 action SetScreenVariable("section30","clinic") text_size 17 padding (10,2)
                        textbutton "Книги" xpos 920 action SetScreenVariable("section30","books") text_size 17 padding (10,2)
                        textbutton "Техника и спорт" xpos 545 action [SetScreenVariable("section30","equipment"),SetScreenVariable("active_device35",""),SetScreenVariable("queue34",())] text_size 17 padding (10,2)
                        textbutton "Шитьё и продажа" xpos 740 action SetScreenVariable("section30","sewing") text_size 17 padding (10,2)
                        text ("Сытость %d · вода %d · грязных тарелок %d"%(fullness,water,dirty30)) size 19 color "#91e3cc"
                else:
                    fixed:
                        xysize (1130,24)
                        for heading30,left30 in (("Товар",0),("В упаковке",377),("Цена",523),("В наличии",658),("В корзине",830),("Сумма",1000)):
                            text heading30 xpos left30 size 17 color "#91e3cc"
                hbox:
                    viewport id "goodsList30":
                        xysize (1148,348)
                        mousewheel True
                        draggable True
                        vbox:
                            spacing 5
                            if section30=="bag":
                                if not any(stock30(x) for x in kit30):
                                    text "Запасов пока нет." size 19
                                for item30,title30 in kit30.items():
                                    if stock30(item30):
                                        hbox:
                                            xysize (1120,43)
                                            text title30 size 18 xsize 370 yalign 0.5
                                            text ("× %d"%stock30(item30)) xsize 100 size 18 yalign 0.5 color "#efc388"
                                            $ opts30=choices30(item30)
                                            if not opts30:
                                                text hint30(item30) size 16 color "#bacdda" yalign 0.5
                                            else:
                                                for name30,mins30,units30,mode30 in opts30:
                                                    textbutton (name30+(" · %d мин"%mins30 if mins30 else " · сразу")+(" ×%d"%units30 if units30>1 else "")) action Function(use30,item30,mode30) text_size 16 padding (9,7) yalign 0.5
                            else:
                                $ rows30=list(cart30) if section30=="cart" else [(section30,i) for i in range(len(shelves30[section30]))]
                                if not rows30:
                                    text "Корзина пуста. Выбери отдел и добавь товары." size 18
                                for sectionkey30,index30 in rows30:
                                    $ code30,caption30,qty30,limit30,price30=shelves30[sectionkey30][index30]
                                    $ packs30=cart30.get((sectionkey30,index30),0)
                                    fixed:
                                        xysize (1130,44)
                                        text (caption30+(" · "+aisle30[sectionkey30] if section30=="cart" else "")) size 17 xmaximum 368 yalign 0.5
                                        text str(qty30) size 18 xpos 377 yalign 0.5
                                        text ("%d ₽"%price30) size 18 xpos 523 yalign 0.5 color "#efc388"
                                        text ("%d"%stock30(code30)+(" / 1" if limit30 else "")) size 18 xpos 658 yalign 0.5
                                        textbutton "−" action Function(adjust30,sectionkey30,index30,-1) sensitive (packs30>0) text_size 21 padding (16,6) xpos 805
                                        text str(packs30) xpos 878 xanchor 0.5 size 20 yalign 0.5
                                        textbutton "+" action Function(adjust30,sectionkey30,index30,1) sensitive (not limit30 or stock30(code30)+pending30(code30)<limit30) text_size 21 padding (16,6) xpos 905
                                        if packs30:
                                            text ("%d ₽"%(packs30*price30)) xpos 1000 size 16 yalign 0.5
                    vbar value YScrollValue("goodsList30") xsize 10 ysize 348 unscrollable "hide" base_bar Solid("#354959") thumb Solid("#91e3cc")
    if cart30:
        hbox:
            pos (40,590)
            spacing 20
            text ("Итого %d ₽"%total30()) size 22 yalign 0.5
            textbutton "Оплатить" action Function(pay30) sensitive (open30() and can_afford26(total30())) text_size 18
            textbutton "Очистить" action Function(cart30.clear) text_size 18
            if total30()>funds26():
                text ("Не хватает %d ₽"%(total30()-funds26())) size 17 yalign 0.5 color "#efc388"
    text receipt30 pos (40,660) size 18 color "#efd2a8" xmaximum 1180
