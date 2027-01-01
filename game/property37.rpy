# agentned, komp, hourly_events, homes_properties
default sale_prices37 = {}
default estimates37 = {}
default ads37 = {}
default quotes37 = {}
default tenants37 = {}
default processed37 = -1

init python:
    def morning37():
        global processed37
        if processed37>=day: return
        processed37=day
        for i in list(tenants37):
            if tenants37[i]<=day:
                del tenants37[i]
                record26("Жильцы съехали · "+rentals25[i][0])

    def responses37(mins):
        if not ads37 or mins<=0: return
        for hour in range((clock-mins)//60,clock//60):
            for i in list(ads37):
                ads37[i]=renpy.random.randint(2,5)
                quotes37.pop(i,None)

    def clear_listing37(i):
        for table in (ads37,quotes37,estimates37):
            table.pop(i,None)

    def price37(i):
        return sale_prices37.get(i,prices26[i])

    def vacant37(i):
        return i in deeds26 and i!=lease25 and i not in tenants37

    def available37():
        return clock+30<1440 and not open_date20()

    def buy_reason37(i):
        if i not in (1,2,3) or i in deeds26: return "Уже куплено"
        if due() or overdue26: return "Погаси задолженность"
        if bank26<price37(i): return "На счёт ещё %d ₽"%(price37(i)-bank26)
        if not available37(): return "Нужно 30 свободных минут"
        return ""

    def purchase_home26(i):
        global bank26
        if buy_reason37(i): return
        bank26-=price37(i)
        deeds26.append(i)
        effort26(30,"inventory30")
        sync_housing_milestones28()
        record26("Куплено · %s · со счёта −%d ₽. Начисленная аренда сохранена."%(rentals25[i][0],price37(i)))

    def estimate37(i):
        if not vacant37(i) or i in estimates37 or not available37(): return
        delta=renpy.random.randint(-10,10)
        value=price37(i)
        estimates37[i]=value+(1 if delta>=0 else -1)*(value*abs(delta)//100)

    def sell37(i,gross):
        global bank26
        if not vacant37(i) or not available37() or i not in estimates37 or estimates37[i]!=gross: return
        amount=gross*95//100
        sale_prices37[i]=gross
        bank26+=amount
        deeds26.remove(i)
        contracts35.pop(i,None)
        clear_listing37(i)
        effort26(30,"inventory30")
        record26("Продано · %s · на счёт +%d ₽ после комиссии."%(rentals25[i][0],amount))

    def pc_reason37():
        if place!=home25() or not stock30("tech_computer"): return "Для сдачи нужен компьютер дома."
        if not access35() or (access35()=="Мобильный пакет" and minutes35<15): return "Нужен интернет · минимум 15 минут в пакете."
        if not available37(): return "Освободи полчаса до полуночи."
        return ""

    def wait_ads37(i):
        n=60-clock%60
        if not vacant37(i) or ads37.get(i)!=1 or clock+n>=1440 or open_date20(): return
        effort26(n,"inventory30")
        record26("Появились отклики. Проверь предложения на компьютере.")

    def listing37(i,check=False):
        if not vacant37(i) or pc_reason37(): return
        if check:
            if ads37.get(i,0)<2 or i in quotes37: return
        elif i in ads37: return
        equipment_use35("study",30)
        effort26(30,"inventory30")
        if check:
            quotes37[i]=14000+1000*ads37[i]
            record26("Лучшее предложение · %d ₽ за месяц. Реши до конца часа."%quotes37[i])
        else:
            ads37[i]=1
            record26("Объявление опубликовано. Проверь отклики после смены часа.")

    def sign37(i,amount):
        global money
        if not vacant37(i) or not amount or quotes37.get(i)!=amount or place!=home25() or open_date20(): return
        today=u_date()
        end=day+1
        while u_date(end).month==today.month: end+=1
        month=u_date(end).month
        while u_date(end).day<today.day and u_date(end+1).month==month: end+=1
        tenants37[i]=end
        money+=amount
        clear_listing37(i)
        record26("Жильцы внесли %d ₽ наличными · выезд %s."%(amount,u_date(end).strftime("%d.%m")))

screen property37():
    vbox:
        spacing 9
        text "Покупка и продажа через банк · 30 мин · комиссия при продаже 5%" size 20 color "#91e3cc"
        text (pc_reason37() or "Домашний ПК · публикация и проверка занимают по 30 мин. Отклики обновляются каждый час.") size 17
        for i37 in (1,2,3):
            frame:
                xysize (1080,85)
                padding (12,8)
                hbox:
                    spacing 12
                    vbox:
                        xsize 315
                        text rentals25[i37][0] size 18
                        text ("%d ₽"%price37(i37)) size 17 color "#efd2a8"
                    if i37 not in deeds26:
                        textbutton (buy_reason37(i37) or "Купить") sensitive (not buy_reason37(i37)) action Confirm("Купить за %d ₽ со счёта?"%price37(i37),Function(purchase_home26,i37)) text_size 17
                    elif i37==lease25:
                        text "Твой дом · для продажи или сдачи сначала переедь" size 17
                    elif i37 in tenants37:
                        text ("Сдано до "+u_date(tenants37[i37]).strftime("%d.%m.%Y")) size 18
                    else:
                        if i37 in estimates37:
                            $ net37=estimates37[i37]*95//100
                            textbutton ("Продать · %d ₽"%net37) sensitive available37() action Confirm("Получить %d ₽ и закрыть договор интернета по адресу?"%net37,Function(sell37,i37,estimates37[i37])) text_size 17
                        else:
                            textbutton "Оценить для продажи" sensitive available37() action Function(estimate37,i37) text_size 17
                        if i37 in quotes37:
                            textbutton ("Сдать · %d ₽"%quotes37[i37]) sensitive (place==home25() and not open_date20()) action Confirm("Сдать на месяц с оплатой наличными?",Function(sign37,i37,quotes37[i37])) text_size 17
                        elif ads37.get(i37)==1:
                            textbutton ("Дождаться откликов · %d мин"%(60-clock%60)) sensitive (clock<1380 and not open_date20()) action Function(wait_ads37,i37) text_size 17
                        elif i37 in ads37:
                            textbutton "Проверить отклики" sensitive (not pc_reason37()) action Function(listing37,i37,True) text_size 17
                        else:
                            textbutton "Разместить объявление" sensitive (not pc_reason37()) action Function(listing37,i37) text_size 17
