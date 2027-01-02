default size46 = {}
default strength46 = {}
default stored48 = set()
default unwanted46 = set()
default worn46 = 0
default met46 = False
default page46 = 0

init python:
    # Slots 1..3 represent the same part of the outfit as one market item.
    # Preserve the modular selection for removal and preview, never rewrite its IDs.
    def active_layers46(r=None):
        layers=list(wear13 if r is None else r)
        if worn46:
            layers[1:4]=[-1,-1,-1]
        return layers

    def market_input46():
        spec=outfits46[worn46]
        v={"PClo"+key:value for key,value in spec.items() if not key.endswith("Shortness")}
        skirt=spec.get("SkirtShortness",0)
        pants=spec.get("PantsShortness",0)
        thin=spec.get("Thinness",0)
        cut=spec.get("TopCut",0)
        # clothing_attributes 185-213, restricted to fields present in market_outfits.
        if spec.get("Bra")==2: inhibit=45
        elif skirt>=6 or thin>=6: inhibit=35
        elif skirt==5 or pants>=6 or spec.get("Bra")==1: inhibit=30
        elif pants==5 or thin==5 or cut>=4: inhibit=25
        elif skirt==4: inhibit=20
        elif pants==4 or cut==3: inhibit=15
        elif skirt==3 or thin==4: inhibit=10
        elif skirt==2 or pants==3 or cut==2 or thin==3: inhibit=5
        else: inhibit=0
        v.update(clothingworntype="market_outfits",clothingwornnumber=worn46,
                 PCloSkirt=skirt,PCloPants=pants,PCloInhibit=inhibit,
                 PCloDirt=dirt301.get(-worn46,0),PCloStrength=strength46[worn46],
                 PCloMaxStrength=spec["Strength"])
        return v

    def hips46():
        # body: Find_hip_to_height_ratio. Use the existing body model until mass arrays are ported.
        h=int(traits[0][1][look[0]].split()[0])
        score=(2*rating("agil")+rating("vital")+rating("stren"))//4
        ratio=60-sum(score>=threshold for threshold in (35,45,60,80))
        return h*ratio//100+int(mass12)

    def garment46(i):
        spec=outfits46[i]
        label="Платье" if spec.get("Dress") else "Комплект с юбкой" if spec.get("SkirtShortness") else "Брючный комплект"
        return "%s №%02d"%(label,i)

    def resale46(h,batch=False):
        if batch and h>100: return 750
        return 500 if h>45 else 300 if h>30 else 100 if h>0 else 0

    def bundle46():
        return [i for i in strength46 if i in unwanted46 and i!=worn46]

    def discard48(i):
        strength46.pop(i,None)
        size46.pop(i,None)
        unwanted46.discard(i)
        stored48.discard(i)
        dirt301.pop(-i,None)

    def remove46(i,batch=False):
        global money
        if i not in strength46 or i==worn46: return 0
        amount=resale46(strength46[i],batch)
        discard48(i)
        money+=amount
        return amount

    def dress46(i):
        global worn46,receipt30
        if i not in size46 or open_date20(): return
        if i==worn46:
            worn46=0
            receipt30="Наряд снят."
        elif strength46[i]<=0 or abs(size46[i]-hips46())>8:
            receipt30="Вещь изношена." if strength46[i]<=0 else "Не по размеру. Обратись в ателье."
        else:
            worn46=i
            unwanted46.discard(i)
            stored48.discard(i)
            receipt30="Надето · "+garment46(i)

    def mark46(i):
        if i not in size46 or i==worn46: return
        move48(i,0 if i in unwanted46 else 2)

    def move48(i,destination):
        global receipt30
        if i not in size46 or i==worn46 or open_date20(): return
        if destination==3:
            discard48(i)
            receipt30="Наряд выброшен."
            return
        stored48.discard(i)
        unwanted46.discard(i)
        if destination==1: stored48.add(i)
        if destination==2: unwanted46.add(i)
        receipt30=garment46(i)+" · "+("в шкафу","на хранении","в ненужных вещах")[destination]

    def wear_market46(minutes,limit):
        # Negative keys keep the QSP outfits separate from the modular wardrobe.
        if not worn46 or worn46 not in strength46: return
        cost=minutes if wear13[0]>=0 else 2*minutes
        if wear13[0]<0 and node41[0] in ("city_market","city_marketwork","city_residential","city_park","city_center") and "дождь" in home_weather_line().lower(): cost*=3
        strength46[worn46]=max(0,strength46[worn46]-cost)
        dirt301[-worn46]=dirt301.get(-worn46,0)+sum(renpy.random.randint(0,limit) for _ in range(4))//2

    def alter46():
        return [i for i in size46 if abs(size46[i]-hips46())>8]

    def cloth_options46(add):
        def row(code,title,phase,n=0,fee=0,enabled=True):
            add("c46_"+code,title,("city_market",phase),n,fee,enabled)
        if node41==home_street44 and u_weekday()<5 and 480<=clock<960:
            row("enter","Ателье Якова Соломоновича","tailor" if met46 else "hello",12)
        if node41==city_stall45:
            row("open","Посмотреть одежду","clo",5)
            row("used","Продать отдельные вещи","sell")
            batch=bundle46()
            if batch:
                row("batch","Продать всю ненужную одежду · %d ₽"%sum(resale46(strength46[i],True) for i in batch),"start")
        if node41[0]!="city_market": return
        phase=node41[1]
        if phase=="hello": row("meet","Назвать своё имя","ask")
        if phase=="ask": row("ask","Спросить о своей одежде","tailor",5)
        if phase=="tailor":
            add("c46_exit","Уйти из ателье",home_street44,10)
            if worn46:
                row("current","Подогнать одежду по фигуре","tailor",10,500,0<abs(size46[worn46]-hips46())<=4)
            row("other","Выбрать вещи для перешива","resize")
            if alter46(): row("all","Подогнать всю одежду","tailor",10,500*len(alter46()))
        if phase not in ("clo","sell","resize"): return
        ids=list(outfits46) if phase=="clo" else sorted(i for i in size46 if i!=worn46)
        row("back","Вернуться в ателье" if phase=="resize" else "Вернуться на рынок","tailor" if phase=="resize" else "start",6 if phase=="clo" else 5 if phase=="sell" else 0)
        if page46: row("prev","Предыдущая страница",phase)
        per48=5 if phase=="resize" else 8
        if (page46+1)*per48<len(ids): row("more","Следующая страница",phase)
        for i in ids[per48*page46:per48*(page46+1)]:
            name=garment46(i)
            if phase=="clo":
                row("buy"+str(i),name+(" · куплено" if i in size46 else ""),"clo",0,outfits46[i]["Price"],i not in size46)
            elif phase=="sell":
                price=resale46(strength46[i])
                row("sell"+str(i),name+(" · продать за %d ₽"%price if price else " · выбросить"),phase)
            else:
                row("fit"+str(i),name+" · %d см"%size46[i],phase,0,500,size46[i]!=hips46())
                if abs(size46[i]-hips46())>8 and rating("sewng")>=50 and stock30("sewing_fabric")>0:
                    row("quick"+str(i),"Из списка · №%02d"%i,phase,5,500)

    def cloth_action46(k,target,n,price):
        global node41,note41,met46,page46
        if not spend_any26(price): return
        if n: effort26(n,"inventory30")
        node41=target
        if k in ("open","other","used"): page46=0
        if k=="enter" and not met46: note41="Я — таки Яков Соломонович, но можешь звать меня Яша. А как тебя зовут?"
        if k=="meet": met46=True
        if k=="ask": note41="Подгонка по фигуре стоит 500 ₽ за вещь."
        if k=="prev": page46-=1
        if k=="more": page46+=1
        if k.startswith("buy"):
            i=int(k[3:])
            size46[i]=hips46()
            strength46[i]=outfits46[i]["Strength"]
            note41=garment46(i)+" · −%d ₽. Открыть через инвентарь → Одежда."%price
        elif k.startswith("sell"):
            paid=remove46(int(k[4:]))
            page46=min(page46,max(0,(len(size46)-int(bool(worn46))-1)//8))
            note41="Получено %d ₽."%paid
        elif k=="batch":
            batch=bundle46()
            paid=sum(remove46(i,True) for i in batch)
            note41="Продано %d · получено %d ₽."%(len(batch),paid)
        elif k in ("current","all") or k.startswith(("fit","quick")):
            ids=alter46() if k=="all" else [worn46 if k=="current" else int(k[5:] if k.startswith("quick") else k[3:])]
            for i in ids: size46[i]=hips46()
            note41="Подогнано вещей · %d. Оплачено %d ₽."%(len(ids),price)
        if price or k.startswith("sell") or k=="batch": record26(note41)

screen wardrobe46(page_number46):
    $ last46=max(0,(len(size46)-1)//7)
    $ sheet46=min(last46,page_number46)
    vbox:
        spacing 5
        hbox:
            spacing 14
            text ("Рыночная одежда · обхват бёдер %d см"%hips46()) size 22 color "#91e3cc"
            if last46:
                textbutton "Назад" action SetScreenVariable("closetpage46",sheet46-1) sensitive (sheet46>0) text_size 16
                text ("%d / %d"%(sheet46+1,last46+1)) size 16
                textbutton "Далее" action SetScreenVariable("closetpage46",sheet46+1) sensitive (sheet46<last46) text_size 16
        for idx46 in sorted(size46)[sheet46*7:sheet46*7+7]:
            fixed:
                xysize (1130,42)
                text garment46(idx46) xsize 224 size 17 yalign 0.5
                text ("%d см · прочность %d · грязь %d"%(size46[idx46],strength46[idx46],dirt301.get(-idx46,0))) xpos 232 xsize 390 size 16 yalign 0.5
                textbutton ("Снять" if idx46==worn46 else "Надеть") xpos 632 action Function(dress46,idx46) text_size 16 padding (10,6)
                if idx46!=worn46:
                    textbutton ("Хранение" if idx46 in stored48 else "Ненужное" if idx46 in unwanted46 else "В шкафу") xpos 764 action Show("storage48", item48=idx46) text_size 16 padding (10,6)
                    if strength46[idx46]<=0 or abs(size46[idx46]-hips46())>8:
                        textbutton "Шитьё" xpos 985 action Show("mend48", item48=idx46) text_size 16 padding (10,6)
        if not size46:
            text "В шкафу нет рыночных нарядов." size 18

screen storage48(item48):
    modal True
    zorder 150
    style_prefix "life"
    key "game_menu" action Hide("storage48")
    add Solid("#071322df")
    frame:
        align (0.5,0.5)
        vbox:
            spacing 12
            text garment46(item48) size 24 color "#91e3cc"
            if item48 in stored48 or item48 in unwanted46:
                textbutton "Вернуть в шкаф" action [Function(move48,item48,0),Hide("storage48")]
            if item48 not in stored48:
                textbutton "На хранение" action [Function(move48,item48,1),Hide("storage48")]
            if item48 not in unwanted46:
                textbutton "В ненужные" action [Function(move48,item48,2),Hide("storage48")]
            textbutton "Выбросить" action Confirm("Выбросить наряд без оплаты?",[Function(move48,item48,3),Hide("storage48")])
            textbutton "Закрыть" action Hide("storage48")
