# intro_initialization passes 240 call minutes but no SMS argument.
default calls36 = 240
default sms36 = 0
default phone_log36 = []
define voice_packs36 = ((60,120,60),(120,240,115),(180,360,170),(240,480,225))

init python:
    def pack_reason36(i):
        if i not in range(len(voice_packs36)): return "Нет такого пакета."
        if "calls" in contracts35: return "Действует безлимит."
        if not open30(): return "Пакеты продаются в магазине."
        if clock+10>1260: return "До закрытия меньше 10 минут."
        if not can_afford26(voice_packs36[i][2]): return "Не хватает денег."
        return ""

    def buy_pack36(i):
        global calls36,sms36,receipt30
        why=pack_reason36(i)
        if why:
            receipt30=why
            return
        mins,messages,cost=voice_packs36[i]
        if not spend_any26(cost): return
        calls36+=mins
        sms36+=messages
        effort26(10,"inventory30")
        receipt30="Телефон · +%d мин · +%d СМС · −%d ₽"%(mins,messages,cost)
        record26(receipt30)

    def phone_reason36(kind):
        if "calls" in contracts35: return ""
        if kind=="call" and calls36<4: return "Нужно 4 минуты связи"
        if kind=="sms" and sms36<1: return "Нет СМС в пакете"
        return ""

    def charge36(kind,name):
        global calls36,sms36
        if kind not in ("call","sms") or phone_reason36(kind): return False
        unlimited="calls" in contracts35
        if not unlimited:
            if kind=="call": calls36-=4
            else: sms36-=1
        phone_log36.insert(0,(day,clock,name,"Звонок" if kind=="call" else "СМС","безлимит" if unlimited else "−4 мин" if kind=="call" else "−1 СМС"))
        del phone_log36[30:]
        return True

    def phone_link36(i=None):
        global mindpage,socialpage,receipt30
        if i is None:
            old=mindpage
            try:
                mindpage=0
                why=mindlock(next(row for row in mindrows() if row[0]=="call10"))
                if not why: decide10("call10")
                receipt30=why or mindnote
            finally:
                mindpage=old
        elif i in range(len(people11)) and met11[i] and not kin11(i):
            old=socialpage
            try:
                socialpage=0
                row=next((x for x in socialrows(i) if x[0]=="text"),None)
                if not row: return
                why=locked11(i,row)
                if not why: socialact(i,"text")
                receipt30=why or socialnote
            finally:
                socialpage=old

screen phone36():
    default contact_page36=0
    hbox:
        spacing 26
        vbox:
            xsize 550
            spacing 8
            text "Звонки и СМС" size 23 bold True color "#91e3cc"
            if "calls" in contracts35:
                text ("Безлимит · "+contract_line35("calls")) size 18
            else:
                text ("%d мин   ·   %d СМС   ·   осталось звонков %d"%(calls36,sms36,calls36//4)) size 18
                for pack36,offer36 in enumerate(voice_packs36):
                    textbutton ("%d мин + %d СМС · %d ₽"%offer36) action Function(buy_pack36,pack36) sensitive (not pack_reason36(pack36)) padding (10,3) text_size 17
                textbutton ("Безлимит · подключить за %d ₽"%quote35("calls")) action Function(buy_net35,"calls") sensitive (not net_block35("calls")) text_size 17 padding (10,4)
                text "800 ₽ в месяц со счёта. При переходе остаток минут и СМС обнулится. Каждые 2 минуты дают скидку 1 ₽." size 15 color "#bacdda" xmaximum 530
                text ("Пакет · 10 мин. Безлимит · 30 мин. "+net_block35("calls") if open30() else "Покупка в магазине с 08:00 до 21:00.") size 15 color "#efc388" xmaximum 530
        vbox:
            xsize 530
            spacing 7
            textbutton "Позвонить близкому · 30 мин" action Function(phone_link36) sensitive (clock+30<1440 and not phone_reason36("call")) text_size 18 padding (8,4)
            text ("Разговор расходует 4 минуты тарифа. "+phone_reason36("call")) size 15 color "#bacdda" xmaximum 520
            text ("СМС знакомым · 10 мин   "+phone_reason36("sms")) size 17 color "#91e3cc"
            $ contacts36=[i for i in range(len(people11)) if met11[i] and not kin11(i)]
            $ cursor36=min(contact_page36,max(0,len(contacts36)-1))
            if contacts36:
                $ idx36=contacts36[cursor36]
                hbox:
                    spacing 8
                    textbutton "‹" action SetLocalVariable("contact_page36",cursor36-1) sensitive (cursor36>0) text_size 19
                    textbutton ("СМС · "+people11[idx36][0]) action Function(phone_link36,idx36) sensitive (not phone_reason36("sms") and touches11.get((idx36,"text"))!=day and clock+10<1440) text_size 17 padding (10,6)
                    textbutton "›" action SetLocalVariable("contact_page36",cursor36+1) sensitive (cursor36+1<len(contacts36)) text_size 19
                    text ("%d / %d"%(cursor36+1,len(contacts36))) size 16 yalign 0.5
                if touches11.get((idx36,"text"))==day:
                    text "Сегодня уже отправлено" size 15 color "#efc388"
            else:
                text "Нет доступных контактов" size 16
            text "Последние обращения" size 17 color "#91e3cc"
            viewport:
                xysize (510,94)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vbox:
                    if not phone_log36:
                        text "Пока нет звонков и СМС." size 16 color "#bacdda"
                    for d36,t36,who36,what36,fee36 in phone_log36:
                        text ("%d · %02d:%02d · %s · %s · %s"%(d36,t36//60,t36%60,what36,who36,fee36)) size 15 xmaximum 470
