# shopdacha, homes_properties and agentned
define rooms38 = ("Спальня","Гостиная","Прихожая","Ванная","Кухня")
default repairs38 = {}
default counted38 = {}

init python:
    def investment38(i):
        # The last sale price already contains all rooms completed before that sale.
        if i==4: return 200000 if improved39 and not counted38.get(4) else 0
        return 50000*(len(repairs38.get(i,()))-counted38.get(i,0))

    def repair_reason38(i):
        if i not in (1,2,3) or i not in deeds26 or i in tenants37: return "Нужно своё жильё без арендаторов"
        if place!="Магазин": return "Строительная фирма находится в магазине"
        if not 480<=clock<1260: return "Фирма открыта с 08:00 до 21:00"
        if open_date20(): return "Сначала заверши встречу"
        if len(repairs38.get(i,()))==5: return "Все комнаты готовы"
        if bank26<50000: return "Не хватает на счёте · %d ₽"%(50000-bank26)
        return ""

    def renovate38(i,room):
        global bank26
        done=repairs38.get(i,())
        if room not in rooms38 or room in done or repair_reason38(i): return
        bank26-=50000
        repairs38[i]=done+(room,)
        estimates37.pop(i,None)
        record26("%s · %s · ремонт −50 000 ₽ со счёта. Оценка обновится при новом запросе."%(rentals25[i][0],room))

    def appraise38(i):
        value=price37(i)
        extra=investment38(i)
        delta=renpy.random.randint(-10,10)
        base=value+(1 if delta>=0 else -1)*(value*abs(delta)//100)
        return base+extra+extra*renpy.random.randint(0,10)//100

screen repair38(address38):
    vbox:
        spacing 12
        hbox:
            spacing 14
            textbutton "К объектам" action SetScreenVariable("address38",0) text_size 17
            for addr38 in (1,2,3):
                textbutton rentals25[addr38][0] action SetScreenVariable("address38",addr38) selected (address38==addr38) sensitive (addr38 in deeds26) text_size 17
        $ completed38=repairs38.get(address38,())
        text ("Готово %d из 5 · новые вложения %d ₽"%(len(completed38),investment38(address38))) size 21 color "#91e3cc"
        text "При продаже фирма учитывает новые вложения с надбавкой от 0 до 10%. Комиссия за сделку составит 5%." size 16 xmaximum 1050
        hbox:
            spacing 28
            vbox:
                spacing 4
                for room38 in rooms38:
                    textbutton (room38+(" · готово" if room38 in completed38 else " · 50 000 ₽")) xsize 350 text_size 17 padding (10,6) sensitive (room38 not in completed38 and not repair_reason38(address38)) action Confirm("Оплатить ремонт со счёта? "+room38+" · 50 000 ₽",Function(renovate38,address38,room38))
            vbox:
                spacing 12
                text (repair_reason38(address38) or "Выбери комнату. Оплата только со счёта.") size 18 xmaximum 615
                if place!="Магазин":
                    textbutton ("Поехать в магазин · %d мин"%trip24("Магазин")) action Function(route29,"Магазин") sensitive (not open_date20() and clock+trip24("Магазин")<1440) text_size 17
