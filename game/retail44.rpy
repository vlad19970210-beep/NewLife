default basket44 = {}
default street44 = ("city_residential","")
default queue44 = 0
default vitamin_day44 = -1
default balm_until44 = 0
default lipkoef44 = 0
default lip_gain44 = 0
default preziktype = 0
default therapistFuckedPussyStage = 0
default pcs_knows_nipplecream = 0

init python:
    carts44=(("city_pharmacy","cart"),("pav_pharmacy","cart"),("kiosk","cart"),("city_market","wares"))
    city_shop44=("city_pharmacy","shop")
    city_queue44=("city_pharmacy","start")
    pav_shop44=("pav_pharmacy","start")
    counter44=("kiosk","counter")
    home_street44=("city_residential","")
    press_sites44={home_street44:1380,("city_center",""):1320,("city_industrial",""):1380,("pav_residential",""):1380}

    def catalog44():
        if node41==wares45:
            rows=shelves30["market"]
            return {rows[i][0]:rows[i][1:] for i in (0,1,2,3,7,4,5,6)}
        if node41 not in carts44: return {}
        if node41[0]=="kiosk": return press44
        if node41[0]=="pav_pharmacy" and not 480<=clock<1260: return {}
        skip={"normal_condoms" if preziktype==0 else "equipped_condoms"}
        if therapistFuckedPussyStage>=2: skip.add("contraceptive_pill")
        if not pcs_knows_nipplecream: skip.add("nipple_cream")
        return {k:v for k,v in chemist44.items() if k not in skip}

    def have44(key):
        return stock30(key) if key in kit30 else goods43.get(key,0)

    def adjust44(key,delta):
        catalog=catalog44()
        if key not in catalog or open_date20() or delta not in (-10,-1,1,10): return
        title,size,limit,price=catalog[key]
        amount=max(0,basket44.get(key,0)+delta)
        if limit: amount=min(amount,max(0,(limit-have44(key))//size))
        if amount: basket44[key]=amount
        else: basket44.pop(key,None)

    def total44():
        catalog=catalog44()
        cost=0
        for key,num in basket44.items():
            if key not in catalog or num<=0: return 0
            name,size,limit,price=catalog[key]
            if limit and have44(key)+size*num>limit: return 0
            cost+=price*num
        return cost

    def buy44(expected):
        global note41
        cost=total44()
        if not cost or cost!=expected or open_date20() or not spend_any26(cost): return
        catalog=catalog44()
        for key,num in basket44.items():
            amount=catalog[key][1]*num
            if key in kit30: change30(key,amount)
            else: goods43[key]=have44(key)+amount
        note41="Покупка · %d уп. · −%d ₽"%(sum(basket44.values()),cost)
        record26(note41)
        basket44.clear()

    def retail_options44(link):
        def row(code,title,dest=None,n=0,fee=0,ok=True):
            link("retail_"+code,title,dest,n,fee,ok)
        if node41==home_street44: row("city","Круглосуточная аптека",city_queue44,5)
        if node41==("pav_commercial","") and 480<=clock<1260:
            row("pav","Аптека Павловска",pav_shop44,1)
        if node41 in press_sites44 and 480<=clock<press_sites44[node41]:
            row("press","Киоск",("kiosk","start"),int(node41[0]!="pav_residential"))
        if node41 in (city_shop44,city_queue44): row("exit","Выйти из аптеки",home_street44,5)
        if node41==city_queue44:
            row("wait","Встать в очередь",city_shop44,ok=clock+4*queue44<1440)
        if node41==pav_shop44: row("exit","Уйти из аптеки",("pav_commercial",""))
        if node41 in (city_shop44,pav_shop44,counter44):
            row("open","Купить товары",(node41[0],"cart"))
        if node41[0]=="kiosk" and node41 not in carts44:
            row("exit","Уйти от киоска",street44,1)
            if node41==counter44:
                row("snack","Купить перекус",None,5,100)
                row("water","Купить воды",None,5,40)
                if not goods43.get("newspaper"): row("paper","Купить газету",None,5,100)
            else: row("line","Стоять в очереди",counter44,20)
        if node41 in carts44 and node41!=wares45:
            if node41[0]=="city_pharmacy": row("city","Закрыть корзину",city_queue44,5)
            elif node41[0]=="pav_pharmacy": row("close","Закрыть корзину",pav_shop44 if catalog44() else ("pav_commercial",""))
            else: row("close","Закрыть корзину",counter44)
        if node41[0]=="HotelRoom" and occupied43() and can_vitamin44():
            row("vitamin","Принять витамины",None,2)

    def water44():
        global alcohol10
        alcohol10=max(0,alcohol10-60)
        restore31("Вода",0,25 if water>=100 else 50,10,0,0,False)

    def retail_action44(code,target,n,price):
        global node41,note41,pending41,street44,queue44
        if code=="vitamin":
            care44("vitamins")
            note41=receipt30
            return
        if code=="wait": n=renpy.random.randint(1,4)*queue44
        if clock+n>=1440 or not spend_any26(price): return
        if n: effort26(n,"inventory30")
        if code in ("close","open","city"): basket44.clear()
        if code=="city":
            queue44=renpy.random.randint(1,15)
            if queue44>5: target=city_shop44
            else: note41="В очереди · %d"%queue44
        if code=="press":
            street44=node41
            if not 840<=clock<1020: target=counter44
        if code in ("water","snack","paper"):
            if code=="water": water44()
            elif code=="snack": restore31("Перекус",20,0,10,5,6)
            else: goods43["newspaper"]=1
            note41={"water":"Вода","snack":"Перекус","paper":"Газета"}[code]+" · −%d ₽"%price
            record26(note41)
            pending41="Назад"
        node41=target

    def can_vitamin44():
        return have44("vitamins")>0 and vitamin_day44!=day and clock+2<1440

    def care44(key):
        global receipt30,vitamin_day44,gl_skin,balm_until44,lipkoef44,lip_gain44
        if open_date20() or not have44(key): return
        if key=="vitamins":
            if not can_vitamin44() or (place!=home25() and not (node41[0]=="HotelRoom" and occupied43())): return
            goods43[key]-=1
            vitamin_day44=day
            effort26(2,"inventory30")
            water44()
            gl_skin=clamp(gl_skin+1)
            receipt30="Витамины · осталось %d. Следующий приём завтра."%have44(key)
        elif key=="lipbalm" and (place==home25() or stock30("travel_mirror")):
            if clock+1>=1440 or now30()//60<balm_until44: return
            goods43[key]-=1
            effort26(1,"inventory30")
            lipkoef44+=renpy.random.randint(0,1)
            if lipkoef44>50:
                lipkoef44=0
                lip_gain44+=1
            balm_until44=now30()//60+8
            receipt30="Бальзам нанесён · осталось %d."%have44(key)

    def visible_stock44():
        names={k:r[0] for k,r in chemist44.items()}
        names.update({k:r[0] for k,r in press44.items()})
        names.update({r[0]:r[1] for r in shelves30["market"]})
        names.update({k:r[0] for k,r in counter43.items()})
        names.update({k+"_books":v for k,v in books43.items()})
        names.update({"newspaper":"Газета","cosmetics":"Косметика"})
        return [(name,have44(k)) for k,name in names.items() if have44(k)>0]

screen stock_view44():
    vbox:
        spacing 8
        text "Покупки · рынок, аптека и киоск" size 23 color "#91e3cc"
        hbox:
            spacing 14
            if have44("vitamins"):
                textbutton "Принять витамины · 2 мин" sensitive (place==home25() and can_vitamin44() and not open_date20()) action Function(care44,"vitamins") text_size 17
            if have44("lipbalm"):
                textbutton "Нанести бальзам · 1 мин" sensitive ((place==home25() or stock30("travel_mirror")) and now30()//60>=balm_until44 and clock+1<1440 and not open_date20()) action Function(care44,"lipbalm") text_size 17
        text "Витамины доступны дома и в номере. Для бальзама вне дома нужно карманное зеркало." size 16 color "#adc6d0"
        viewport:
            xysize (1110,245)
            scrollbars "vertical"
            mousewheel True
            draggable True
            vbox:
                spacing 4
                if not visible_stock44():
                    text "Покупок пока нет." size 18
                for title44,count44 in visible_stock44():
                    text (title44+"   × "+str(count44)) size 18

screen cart_view44():
    style_prefix "edit"
    default page44=0
    $ items44=list(catalog44().items())
    $ amount44=total44()
    $ back44=next(iter(choices41()))
    key "game_menu" action Return("leave42")
    add Solid("#0d1722")
    textbutton "К игре" pos (1090,604) action Return("leave42") text_size 17
    text name41(node41) pos (46,35) size 30 color "#91e3cc"
    text ("Наличные %d ₽   ·   Счёт %d ₽"%(money,bank26)) pos (628,44) size 19
    textbutton ("Перестать осматривать товары" if node41==wares45 else "Закрыть корзину") pos (927,27) action Return((node41,back44)) sensitive choices41()[back44][4] text_size 18
    vbox:
        pos (46,105)
        spacing 10
        text "Товар                                        В наличии        В упаковке       Цена                  Упаковок в корзине" size 17 color "#adc6d0"
        for sku44,data44 in items44[page44*6:page44*6+6]:
            fixed:
                xysize (1180,52)
                text data44[0] xpos 0 yalign 0.5 xmaximum 276 size 18
                text str(have44(sku44)) xpos 297 yalign 0.5 size 19
                text str(data44[1]) xpos 460 yalign 0.5 size 19
                text ("%d ₽"%data44[3]) xpos 560 yalign 0.5 size 19
                text str(basket44.get(sku44,0)) xpos 875 yalign 0.5 size 20
                for delta44,x44 in ((-10,678),(-1,768),(1,948),(10,1038)):
                    textbutton ("%+d"%delta44) xpos x44 yalign 0.5 xsize 80 text_size 17 action Function(adjust44,sku44,delta44) sensitive (basket44.get(sku44,0)>0 if delta44<0 else not data44[2] or have44(sku44)+basket44.get(sku44,0)<data44[2])
    hbox:
        pos (46,518)
        spacing 16
        textbutton "Назад" action SetScreenVariable("page44",page44-1) sensitive (page44>0) text_size 17
        text ("Страница %d из %d"%(page44+1,max(1,(len(items44)+5)//6))) size 18 yalign 0.5
        textbutton "Далее" action SetScreenVariable("page44",page44+1) sensitive (page44*6+6<len(items44)) text_size 17
        text ("Итого %d ₽"%amount44) size 21 yalign 0.5
        textbutton "Оплатить" action Function(buy44,amount44) sensitive (amount44>0 and can_afford26(amount44) and not open_date20()) text_size 18
        textbutton "Отменить" action SetVariable("basket44",{}) sensitive bool(basket44) text_size 18
    text (("Не хватает %d ₽"%(amount44-funds26())) if amount44>funds26() else note41) pos (46,615) size 19 color "#efd2a8"
