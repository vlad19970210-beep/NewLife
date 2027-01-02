# QSP din_van, cikl, outdoors. The cycle itself belongs to body12.
default used301 = ""
default used_day301 = -1
default used_slot301 = -1
default dirt301 = {}
define care301 = ("sanitary_pads","tampons")

init python:
    def active301():
        if used_day301!=day or bioPhase()!=0: return ""
        if used301=="sanitary_pads" and (wear13[4]<0 or wear13[4]!=used_slot301): return ""
        return used301

    def clear301():
        global used301,used_slot301,used_day301
        used301,used_slot301,used_day301="",-1,-1

    def reason301(k):
        if bioPhase()!=0: return "Сейчас нет менструации"
        if active301(): return "Средство уже используется"
        if k=="sanitary_pads" and wear13[4]<0: return "Сначала надень нижнее бельё"
        if not stock30(k): return "Закончились"
        if clock+2>=1440: return "До полуночи не успеть"
        return ""

    def care_status301():
        k=active301()
        if k: return "Используется "+("прокладка" if k=="sanitary_pads" else "тампон")
        if bioPhase()!=0: return "Сейчас средство не требуется"
        if not any(stock30(x) for x in care301): return "Запасы закончились. Пополни их в магазине или кампусе."
        return "Менструация · средство не выбрано"

    def care_action301(k):
        global receipt30,used301,used_day301,used_slot301
        if k=="remove":
            if not active301(): return
            clear301()
            receipt30="Использованное средство выброшено."
            return
        if k not in care301 or reason301(k): return
        if not change30(k,-1): return
        effort26(2,"personal_care")
        used301,used_day301,used_slot301=k,day,wear13[4]
        receipt30="%s · 2 мин · остаток %d."%(care_status301(),stock30(k))
        if stock30(k)<=1: receipt30+=" Пора пополнить запас."

    def outside301():
        global mood,sweat,note
        if bioPhase()!=0 or active301(): return
        sweat=clamp(sweat+sweat30(10))
        if mood>20: mood=clamp(mood-20)
        note+=" Без средства гигиены в дороге было некомфортно. Проверь инвентарь."

    # outfit.increase_outfit_dirt: four rolls per garment, first six clothing slots.
    # No accumulation on the wardrobe preview or while a screen is redrawn.
    def wear_tick301(key,minutes):
        if minutes<=0 or key in ("laundry","laundry301","wash","bath_warm","sleep","dorm_sleep","stay25"): return
        limit=minutes*min(200,100+sweat)//100
        wear_market46(minutes,limit)
        for item in ([wear13[0]]+list(wear13[4:6]) if worn46 else wear13[:6]):
            if item>=0:
                points=sum(renpy.random.randint(0,limit) for _ in range(4))//2
                dirt301[item]=dirt301.get(item,0)+max(1,points)

    def dirty_count301():
        return sum(1 for level in dirt301.values() if level>=480)

    def dorm_time301():
        return min(120,30+5*(dirty_count301()//5))

    def machine301():
        return stock30("tech_washing_machine")>0 and stock30("laundry_soap")>0

    def clean301():
        dirt301.clear()

    def wash_plan301(method):
        count=dirty_count301()
        if not count: return None
        if method=="home" and place==home25():
            if not machine301(): return None
            mins,cost=5,0
        elif method=="city" and place=="Магазин" and 480<=clock<1320:
            # Three minutes to the laundromat, ten for the service.
            mins,cost=13,100+10*count
        else: return None
        return (mins,cost) if clock+mins<1440 else None

    def wash301(method):
        global receipt30
        plan=wash_plan301(method)
        if not plan: return
        mins,cost=plan
        count=dirty_count301()
        if not spend_any26(cost): return
        if method=="home": change30("laundry_soap",-1)
        effort26(mins,"laundry301")
        clean301()
        receipt30="Постирано вещей · %d. "%count+("Порошок −1." if not cost else "Оплачено %d ₽."%cost)
        if cost: record26(receipt30)

screen hygiene301():
    vbox:
        spacing 9
        text care_status301() color "#91e3cc" size 18 xmaximum 540
        for carekey301,word301 in (("sanitary_pads","Прокладка"),("tampons","Тампон")):
            hbox:
                spacing 12
                text ("%s × %d"%(kit30[carekey301],stock30(carekey301))) xsize 155 size 17 yalign 0.5
                if reason301(carekey301):
                    text reason301(carekey301) size 16 color "#bacdda" yalign 0.5
                else:
                    textbutton (word301+" · 2 мин") action Function(care_action301,carekey301) text_size 17
        if active301():
            textbutton "Выбросить использованное средство" action Function(care_action301,"remove") text_size 16
        if bioPhase()==0 and any(stock30(x)<=1 for x in care301):
            text "Запас подходит к концу. Магазин → Уход или Рынок." size 16 color "#efc388"

screen household301():
    hbox:
        spacing 35
        vbox:
            xsize 550
            spacing 14
            text "Гигиена" size 22 bold True
            text ("%s   ·   день %d из %d"%(phaseNames[bioPhase()],cycle12,phases12[0]) if bioPhase()<4 else "Календарь приостановлен") size 17
            use hygiene301
            text "В игре использованное средство снимается при смене дня. Новое нужно выбрать вручную." xmaximum 510 color "#bacdda" size 16
        vbox:
            xsize 545
            spacing 10
            text ("Стирка   ·   грязных вещей %d"%dirty_count301()) size 22 bold True
            text ("Машина %s   ·   порошок × %d"%("дома" if stock30("tech_washing_machine") else "не куплена",stock30("laundry_soap"))) size 17 color "#91e3cc"
            viewport id "dirty301":
                xysize (530,142)
                mousewheel True
                draggable True
                vbox:
                    spacing 4
                    if not dirt301:
                        text "Все вещи чистые." size 16
                    for garment301,level301 in sorted(dirt301.items(),key=lambda row:-row[1]):
                        text ((garment46(-garment301) if garment301<0 else pieces13[garment301][0])+" · "+("пора стирать" if level301>=480 else "%d%%"%(level301*100//480))) size 16 color ("#efc388" if level301>=480 else "#bacdda")
            if wash_plan301("home"):
                textbutton "Включить машину · 5 мин · порошок ×1" action Function(wash301,"home") text_size 17
            elif wash_plan301("city"):
                $ price301=wash_plan301("city")[1]
                textbutton ("В прачечную · 13 мин · %d ₽"%price301) action Function(wash301,"city") sensitive can_afford26(price301) text_size 17
                if not can_afford26(price301):
                    text ("Не хватает %d ₽"%(price301-funds26())) size 16 color "#efc388"
            elif dirty_count301():
                text "Дома нужна машина с порошком. Прачечная у магазина работает с 08:00 до 22:00. В общежитии она на первом этаже." xmaximum 530 size 16
