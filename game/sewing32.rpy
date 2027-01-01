# Household stock. Keep unfinished work separate from saleable items.
default trinkets32 = 0
default tapestries32 = 0
default loom32 = 0
default buyer32 = 0

init python:
    def sewing_plan32():
        # One source of truth for screen sensitivity and action revalidation.
        plan={}
        if (place==home25() or room_ready39(8)) and stock30("sewing_kit"):
            fabric=stock30("sewing_fabric")
            plan["practice"]=30
            if fabric and trinkets32<30: plan["make"]=30
            if rating("sewng")>=80:
                if loom32: plan["work"]=60
                elif fabric: plan["start"]=15
            return {k:n for k,n in plan.items() if clock+n<1440}
        if open30():
            if trinkets32: plan["sell"]=30
            if tapestries32:
                if not buyer32: plan["meet"]=15
                else:
                    plan["one"]=20 if buyer32==1 else 15
                    if tapestries32>1: plan["all"]=plan["one"]
            return {k:n for k,n in plan.items() if clock+n<=1260}
        return plan

    def sew32(action):
        global trinkets32,tapestries32,loom32,buyer32,receipt30,money
        minutes=sewing_plan32().get(action)
        if not minutes:
            receipt30="Действие недоступно. Проверь место, время и запасы."
            return
        skill=rating("sewng")
        intel=rating("intel")
        roll=renpy.random.randint
        if action in ("make","start") and not change30("sewing_fabric",-1): return
        effort26(minutes,"inventory30")
        if action=="practice":
            if skill<40:
                gl_gain("sewng",2)
                receipt30="Потренировалась делать ровные стежки. Ткань не потрачена."
            else:
                receipt30="Базовые стежки освоены. Чтобы расти дальше, шей изделия."
        elif action=="make":
            success=roll(1,240)<=4*skill
            gl_gain("sewng",roll(intel//20,intel//10) if skill>=40 else roll(intel//25,intel//15))
            if success: trinkets32+=1
            receipt30=("Сувенир готов." if success else "Шов разошёлся. Сувенир не получился.")+" Ткань −1."
        elif action=="start":
            loom32=1
            receipt30="Основа гобелена готова. Ткань −1. Дальше можно работать без расхода ткани."
        elif action=="work":
            gl_gain("sewng",roll(intel//10,intel//5))
            loom32+=roll((skill-70)*2,(skill-70)*6)
            if loom32>=1000:
                loom32=0
                tapestries32+=1
                receipt30="Гобелен готов. Его можно продать в магазине."
            else:
                receipt30="Работа отложена. Готово %.1f%%."%(loom32/10.0)
        elif action=="meet":
            buyer32=1
            receipt30="Роман готов покупать гобелены по 1 000 ₽ за штуку."
        else:
            if action=="sell":
                score=max(20,appearance()//4+rating("sprt"))
                # Resolve overlapping / missing boundaries in the original.
                minimum=3 if score>150 else 2 if score>100 else 1
                count=min(trinkets32,roll(minimum,score//10))
                trinkets32-=count
                income=count*300
                gl_gain("sprt",roll(0,1))
                title="Сувениры"
            else:
                buyer32=2
                count=tapestries32 if action=="all" else 1
                tapestries32-=count
                income=count*1000
                title="Гобелены"
            money+=income
            receipt30="%s × %d   ·   +%d ₽ наличными"%(title,count,income)
            record26(receipt30)

screen sewing32():
    $ plan32=sewing_plan32()
    $ level32=rating("sewng")
    hbox:
        spacing 32
        vbox:
            xsize 470
            spacing 14
            text "Швейная мастерская" size 26 bold True color "#91e3cc"
            text ("Шитьё %d   ·   Интеллект %d"%(level32,rating("intel"))) size 19
            text ("Набор %s   ·   Ткань × %d"%("есть" if stock30("sewing_kit") else "нужен",stock30("sewing_fabric"))) size 19
            text ("Сувениры %d / 30   ·   Гобелены × %d"%(trinkets32,tapestries32)) size 19
            if loom32:
                text ("Готово %.1f%%"%(loom32/10.0)) size 19 color "#efc388"
                bar value StaticValue(loom32,1000) xsize 430 ysize 12
            text "Материалы продаются в отделе «Для дома». Готовые работы можно продать через инвентарь в магазине." size 17 color "#bacdda" xmaximum 450
        vbox:
            xsize 630
            spacing 10
            if place==home25() or room_ready39(8):
                text "Работа дома" size 23 bold True
                textbutton "Практика · 30 мин" action Function(sew32,"practice") sensitive ("practice" in plan32) text_size 19
                text "Без расхода ткани. Опыт до уровня шитья 40." size 16 color "#bacdda"
                textbutton "Сшить сувенир · 30 мин" action Function(sew32,"make") sensitive ("make" in plan32) text_size 19
                text ("Ткань × 1 за попытку   ·   Шанс успеха %.1f%%"%min(100,level32*100/60.0)) size 16 color "#bacdda"
                if loom32:
                    textbutton "Продолжить гобелен · 60 мин" action Function(sew32,"work") sensitive ("work" in plan32) text_size 19
                else:
                    textbutton "Начать гобелен · 15 мин" action Function(sew32,"start") sensitive ("start" in plan32) text_size 19
                text "Шитьё от 80. Ткань × 1 только при закладке основы." size 16 color "#bacdda"
                if not stock30("sewing_kit"):
                    text "Нужен швейный набор." size 18 color "#efc388"
                elif not plan32 or (loom32 and level32>=80 and "work" not in plan32):
                    text "До полуночи не хватает времени для этой работы." size 17 color "#efc388" xmaximum 590
                elif trinkets32>=30:
                    text "Дома уже 30 сувениров. Продай часть в магазине." size 17 color "#efc388" xmaximum 590
                elif not stock30("sewing_fabric"):
                    text ("Ткань закончилась. Начатый гобелен можно продолжить." if loom32 and "work" in plan32 else "Для нового изделия купи ткань в магазине.") size 17 color "#efc388" xmaximum 590
            elif place=="Магазин":
                text "Продажа изделий   ·   08:00–21:00" size 23 bold True
                textbutton "Продать сувениры · 30 мин" action Function(sew32,"sell") sensitive ("sell" in plan32) text_size 19
                text "300 ₽ за штуку. На спрос влияют воля и привлекательность." size 17 color "#bacdda" xmaximum 595
                if not buyer32:
                    textbutton "Показать гобелен Роману · 15 мин" action Function(sew32,"meet") sensitive ("meet" in plan32) text_size 19
                else:
                    $ duration32=20 if buyer32==1 else 15
                    textbutton ("Продать один гобелен · %d мин"%duration32) action Function(sew32,"one") sensitive ("one" in plan32) text_size 19
                    if tapestries32>1:
                        textbutton ("Продать все гобелены · %d мин"%duration32) action Function(sew32,"all") sensitive ("all" in plan32) text_size 19
                text "Гобелены принимают по 1 000 ₽. Сделку нужно завершить до закрытия." size 17 color "#bacdda" xmaximum 600
                if not open30():
                    text "Магазин закрыт." size 17 color "#efc388"
                elif not (trinkets32 or tapestries32):
                    text "Готовых изделий пока нет." size 17 color "#bacdda"
                elif not plan32:
                    text "До закрытия не хватит времени на сделку." size 17 color "#efc388"
            else:
                text "Шить можно дома, продавать изделия в магазине." size 18
