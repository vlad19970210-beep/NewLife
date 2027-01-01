# Girl Life vp 0.17: shop, internet_mobile, bank, housing, TV and komp.
# Keys 1..3 correspond to rentals25. Mobile access is independent of the address.
default contracts35 = {}
default minutes35 = 0
default electric35 = 0
default powerday35 = -1
default powernote35 = ""
default netnote35 = ""
define bundles35 = ((300,80),(600,155),(1200,295),(3000,695))

init python:
    def homes35():
        return sorted(set(deeds26+([lease25] if lease25 else [])) - set(tenants37) - ({4,5} if levels39[0]<2 else {4}))

    def access35():
        if place==home25():
            if lease25==0: return "Семейный интернет"
            if lease25 in contracts35: return "Домашний интернет"
        if "mobile" in contracts35: return "Мобильный безлимит"
        if minutes35>0: return "Мобильный пакет"
        return ""

    def plan_title35(key):
        if key=="calls": return "Звонки и СМС"
        return "Мобильный безлимит" if key=="mobile" else rentals25[key][0]

    def monthly_fee36(key):
        return 800 if key=="calls" else 1200 if key=="mobile" else 900

    def quote35(key):
        if key=="calls": return max(0,800-calls36//2)
        if key=="mobile":
            return max(0,1200-minutes35//12)
        return 900

    def net_block35(key):
        if not open30(): return "Покупка в магазине с 08:00 до 21:00."
        if isinstance(key,str) and key.startswith("pack"):
            if key not in ("pack0","pack1","pack2","pack3"): return "Нет такого пакета."
            if "mobile" in contracts35: return "Уже есть безлимит."
            if clock+10>1260: return "До закрытия меньше 10 минут."
            if not can_afford26(bundles35[int(key[-1])][1]): return "Не хватает денег."
        else:
            if key not in ("mobile","calls") and key not in homes35(): return "Адрес недоступен."
            if key in contracts35: return "Уже подключено."
            if clock+30>1260: return "До закрытия меньше 30 минут."
            if bank26<quote35(key): return "Не хватает на счёте."
        return ""

    def buy_net35(key):
        global receipt30,minutes35,bank26,calls36,sms36
        reason=net_block35(key)
        if reason:
            receipt30=reason
            return
        if isinstance(key,str) and key.startswith("pack"):
            amount,price=bundles35[int(key[-1])]
            if not spend_any26(price): return
            minutes35+=amount
            effort26(10,"inventory30")
            receipt30="Мобильный интернет · +%d мин · −%d ₽"%(amount,price)
        else:
            price=quote35(key)
            bank26-=price
            # shop passes the whole conversion discount to buy_subscription.
            credit=minutes35//12 if key=="mobile" else 0
            if key=="calls":
                credit=calls36//2
                calls36=sms36=0
            if key=="mobile": minutes35=0
            date=u_date().day
            contracts35[key]=(date if date<=28 else 1,credit,0,day)
            effort26(30,"inventory30")
            receipt30="%s · подключение −%d ₽ · продление %d-го числа"%(plan_title35(key),price,contracts35[key][0])
        record26(receipt30)

    def transfer35(old,new):
        global netnote35
        # A vacated rental is no longer a billable address. Owned homes keep their own access.
        if old==new or old in deeds26 or old not in contracts35: return
        contract=contracts35.pop(old)
        if new and new!=4 and new not in contracts35:
            contracts35[new]=contract
            netnote35="Интернет перенесён · "+plan_title35(new)
        else:
            netnote35="Договор по прежнему адресу закрыт · "+plan_title35(old)
        record26(netnote35)

    def renew35():
        global bank26,netnote35
        for key in homes35()+["mobile","calls"]:
            if key not in contracts35: continue
            date,credit,deadline,processed=contracts35[key]
            if processed>=day or (not deadline and u_date().day!=date): continue
            fee=monthly_fee36(key)
            price=max(0,fee-credit)
            if deadline and day>deadline:
                del contracts35[key]
                msg="отключено после пяти дней неоплаты"
            elif bank26>=price:
                bank26-=price
                contracts35[key]=(date,max(0,credit-fee),0,day)
                msg="продление −%d ₽"%price
            else:
                until=deadline or day+5
                contracts35[key]=(date,credit,until,day)
                msg="нужно %d ₽ на счёте, осталось дней: %d"%(price,until-day)
            netnote35=plan_title35(key)+" · "+msg
            record26(netnote35)

    def room35():
        global electric35
        if lease25 and place==home25(): electric35+=1

    def equipment_use35(action,n,continued=False):
        global electric35,minutes35
        if action in ("desk","photo"): return
        electric35+=0 if continued else 5
        if action in ("cards","study","connect","cancel","tv","jobsearch"): electric35+=3
        if action in ("study","connect","cancel","jobsearch") and access35()=="Мобильный пакет":
            minutes35=max(0,minutes35-n)

    def power35():
        global electric35,powerday35,powernote35,bank26
        if powerday35==day or u_date().day!=25 or not deeds26 or not homes35(): return
        powerday35=day
        count=len(homes35())
        # bank checks the original balance before the random 2000..2100 reassessment.
        if electric35*count>bank26:
            powernote35="Коммунальный платёж отклонён · на счёте недостаточно денег."
        elif electric35<2000:
            powernote35="Коммунальные услуги · показатель ниже 2 000, списания нет."
        else:
            value=2000+renpy.random.randint(0,100)
            fee=value*count
            if fee>bank26:
                powernote35="После перерасчёта не хватает денег · нужно %d ₽."%fee
            else:
                electric35=value
                bank26-=fee
                powernote35="Коммунальные услуги · %d × %d · −%d ₽"%(value,count,fee)
        record26(powernote35)

    def contract_line35(key):
        if key not in contracts35: return "Нет подписки"
        date,credit,deadline,processed=contracts35[key]
        cost=max(0,monthly_fee36(key)-credit)
        if deadline: return "До %s · %d ₽"%(u_date(deadline).strftime("%d.%m"),cost)
        return "%d-го числа · %d ₽"%(date,cost)

screen services35():
    hbox:
        spacing 28
        vbox:
            xsize 575
            spacing 4
            text "Интернет" size 23 color "#91e3cc" bold True
            text ("%s · резерв %d мин"%(access35() or "Нет сети",minutes35)) size 17
            text ("Магазин · %02d:%02d"%(clock//60,clock%60) if open30() else "Для покупки зайди в магазин с 08:00 до 21:00.") size 16 color "#efc388"
            for provider35 in ["mobile"]+homes35():
                hbox:
                    spacing 10
                    text plan_title35(provider35) size 16 xsize 218 yalign 0.5
                    if provider35 in contracts35:
                        text contract_line35(provider35) size 16 color "#91e3cc"
                    else:
                        textbutton ("Подключить · %d ₽"%quote35(provider35)) sensitive (not net_block35(provider35)) action Function(buy_net35,provider35) text_size 16 padding (8,3)
            text "Подписка · 30 мин, оплата со счёта. Пакет · 10 мин." size 16 color "#bacdda"
            if "mobile" not in contracts35:
                grid 2 2:
                    spacing 6
                    for idx35,pair35 in enumerate(bundles35):
                        textbutton ("%d мин · %d ₽"%pair35) action Function(buy_net35,"pack%d"%idx35) sensitive (not net_block35("pack%d"%idx35)) text_size 17 padding (10,4)
                text "При переходе на безлимит каждые 12 минут дают скидку 1 ₽. Остаток минут заменяется подпиской." size 15 color "#bacdda" xmaximum 555
            if lease25==0:
                text "В квартире родителей интернет уже оплачен." size 15 color "#91e3cc"
        vbox:
            xsize 508
            spacing 10
            text "Коммунальные платежи" size 23 bold True color "#91e3cc"
            text ("Показатель электричества · %d"%electric35) size 18
            text ("Собственность · %d    Адресов в расчёте · %d"%(len(deeds26),len(homes35()) if deeds26 else 0)) size 16
            text "Расчёт 25-го числа при наличии собственного жилья. От 2 000 единиц выставляется счёт 2 000–2 100 ₽ за адрес. В расчёт входит и текущая аренда." size 16 xmaximum 495 color "#bacdda"
            text ("Кабельное ТВ · "+("300 ₽ за адрес 25-го числа" if cable33 else "нет подписки")) size 16
            for line35 in (powernote35,netnote35,cable_note33):
                if line35:
                    text line35 size 15 xmaximum 492 color "#efc388"
