# Lifetime totals are independent of the dates11 counter used for exclusivity.
default past_dates22 = {}
default bond22 = {}
default lastwarm22 = {}
default wounds22 = {}
default history22 = {}
default favorites22 = []
default secret22 = None
default repair22 = {}
default morning22 = 0
define styles22 = ("Инициатива","Откровенность","Свой темп")

init python:
    def experience22(i):
        return past_dates22.get(i,0)+dates11[i]

    def attachment22(i):
        # Older saves have a date count but no detailed history.
        return bond22.get(i,min(40,dates11[i]*8))

    def feeling22(i):
        a=attachment22(i)
        if wounds22.get(i,0)>0 and partner11!=i: return "Переживаю разрыв"
        if a>=65 and trust20.get(i,0)>=35 and partner11==i: return "Глубокая привязанность"
        if a>=35 and trust20.get(i,0)>=16: return "Влюблённость"
        if a>=12: return "Симпатия"
        return "Присматриваюсь"

    def remember22(i,msg):
        history22[i]=[(day,msg)]+history22.get(i,[])[:11]
        journal18(people11[i][0]+" · "+msg)

    def preference22():
        counts=[favorites22.count(n) for n in range(3)]
        n=counts.index(max(counts))
        return n if counts[n]>=2 and counts.count(counts[n])==1 else -1

    def warm22(i,points):
        bond22[i]=clamp(attachment22(i)+points)
        lastwarm22[i]=day

    def shared22(i,action):
        if i<1: return
        if action=="date":
            warm22(i,4)
            remember22(i,"Свидание №%d. Мне хочется узнать тебя лучше."%experience22(i))
        elif action=="pair":
            warm22(i,8)
            wounds22.pop(i,None)
            remember22(i,"Снова вместе. Мы договорились о верности." if past_dates22.get(i) else "Мы решили быть парой и хранить верность.")
        elif action=="end":
            duration=min(14,3+attachment22(i)//8)
            wounds22[i]=duration
            past_dates22[i]=experience22(i)
            bond22[i]=attachment22(i)//2
            remember22(i,"Мы расстались. На восстановление понадобится до %d дн."%duration)
        elif action in ("help","support") and experience22(i)>0 and lastwarm22.get(i)!=day:
            warm22(i,3)
            remember22(i,"Сегодня мы поддержали друг друга.")

    def topic22(i,k):
        n=("spark20","secret20","limits20").index(k)
        old=preference22()
        favorites22.append(n)
        del favorites22[:-6]
        new=preference22()
        warm22(i,5+3*int(tastes21[i][0]==k))
        remember22(i,"Мне хотелось "+topics20[k][0].lower()+".")
        if new!=old:
            journal18("Мои предпочтения меняются. "+(styles22[new]+" выходит на первый план." if new>=0 else "Пока нет явного предпочтения."))

    def finish_date22(i,k):
        warm22(i,4)
        remember22(i,"Мы выбрали близость." if k=="yes10" else "Мне было хорошо рядом. Сегодня на этом остановились.")

    def romance_rows22(i):
        if i<=0 or not met11[i]: return []
        rows=[]
        if i==partner11:
            if secret22:
                rows.append(("tell22","Рассказать об измене",30,"Сначала заверши встречу" if open_date20() else ""))
            elif repair22.get(i,0):
                rows.append(("mend22","Восстановить доверие",30,"Вернёмся к этому завтра" if repair22[i][1]>=day else ""))
        elif partner11>0:
            lock=("Сначала обсуди прошлый случай" if secret22 or repair22.get(partner11) else
                "Сначала заверши встречу" if open_date20() else "После алкоголя отложим" if alcohol10 else
                "Сначала помириться" if i in fights11 else "Нужны дружба 70 и свидание" if rel11[i]<70 or not dates11[i] else
                "Нет взаимного интереса" if interest21(i)<45 else open11(i) or ("Не хватит времени" if clock+15>people11[i][6]*60 else ""))
            rows.append(("kiss22","Поцеловаться по взаимному желанию",15,lock))
        if wounds22.get(i,0)>0:
            rows.append(("heal22","Записать, что я хочу отпустить",20,"Уже писала сегодня" if used10.get("heal22") else ""))
        return rows

    def choice22(i,k):
        global secret22,strain
        if k=="kiss22":
            secret22=(partner11,i,day)
            warm22(i,5)
            msg="Мы поцеловались. Я нарушила договорённость о верности. Рассказать можно в карточке партнёра."
            strain=clamp(strain+6)
        elif k=="tell22":
            secret22=None
            trust20[i]=max(0,trust20.get(i,0)-25)
            jealousy21[i]=clamp(jealousy21.get(i,0)+30)
            bond22[i]=max(0,attachment22(i)-12)
            repair22[i]=(3,day)
            msg="Я рассказала правду. «Мне нужно время. Давай поговорим завтра»."
        elif k=="mend22":
            left=repair22[i][0]-1
            trust20[i]=clamp(trust20.get(i,0)+5)
            jealousy21[i]=max(0,jealousy21.get(i,0)-8)
            warm22(i,2)
            if left:
                repair22[i]=(left,day)
                msg="Мы обсудили, как вернуть доверие. Осталось разговоров — %d."%left
            else:
                repair22.pop(i)
                msg="Мы решили продолжать отношения. Доверие ещё предстоит укрепить."
        elif k=="heal22":
            wounds22[i]=max(0,wounds22[i]-2)
            msg="Записала, что хочу оставить в прошлом. Восстановление ускорилось."
        remember22(i,msg)
        return msg

    def separate22(i):
        global secret22
        secret22=None
        repair22.pop(i,None)
        shared22(i,"end")

    def night22():
        global morning22,mood,strain
        if morning22>=day: return
        morning22=day
        effects=[]
        if secret22:
            strain=clamp(strain+4)
            effects.append("тайна в отношениях · напряжение +4")
        if any(wounds22.values()):
            mood=clamp(mood-3)
            effects.append("переживаю расставание · настроение −3")
        for i in list(wounds22):
            if wounds22[i]>0:
                wounds22[i]-=1
                if not wounds22[i]: remember22(i,"Воспоминания больше не портят мне утро.")
        for i in list(bond22):
            if day-lastwarm22.get(i,day)>7:
                bond22[i]=max(0,bond22[i]-2)
        if partner11>0 and not secret22 and not repair22.get(partner11) and jealousy21.get(partner11,0)<30 and attachment22(partner11)>=35 and trust20.get(partner11,0)>=16:
            mood=clamp(mood+2)
            effects.append("близкая связь · настроение +2")
        if effects: journal18("Утро · "+", ".join(effects))

screen feelings22(sheet):
    $ h22=selected11
    $ pref22=preference22()
    hbox:
        spacing 12
        for person22 in range(1,len(people11)):
            if met11[person22]:
                textbutton people11[person22][0] action [SetVariable("selected11",person22),SetScreenVariable("sheet",0)] selected (h22==person22) text_size 17
    if h22>0 and met11[h22]:
        text ("%s   ·   %s   ·   Свиданий за всё время %d"%(people11[h22][0],feeling22(h22),experience22(h22))) size 22 bold True color "#91e3cc"
        hbox:
            spacing 30
            for caption22,v22 in (("Моя привязанность",attachment22(h22)),("Доверие",trust20.get(h22,0)),("Интерес ко мне",interest21(h22))):
                vbox:
                    spacing 6
                    text ("%s   %d/100"%(caption22,v22)) size 18
                    bar value v22 range 100 xysize (320,7) left_bar Solid("#91e3cc") right_bar Solid("#354959")
        text ("Чувства ко мне · %s   %d/100     Обида %d/100"%(status23(h22),npcfeel23(h22),hurt23.get(h22,0))) size 17 color "#efd2a8"
        text ("Что мне важно на свиданиях   ·   "+(styles22[pref22] if pref22>=0 else "Пока прислушиваюсь к себе")+"   ·   Учитываются шесть последних разговоров") size 16 color "#bacdda"
        if secret22:
            text ("Я скрываю поцелуй. Каждое утро напряжение +4. Чтобы рассказать, выбери имя партнёра — "+people11[secret22[0]][0]+".") size 16 color "#efaa86"
        elif repair22.get(h22):
            text ("Восстанавливаем доверие · осталось разговоров %d, по одному в разные дни."%repair22[h22][0]) size 16 color "#efaa86"
        if wounds22.get(h22,0):
            text ("После разрыва · %d дн. до восстановления. По утрам настроение −3."%wounds22[h22]) size 16 color "#efaa86"
        for row22 in romance_rows22(h22):
            $ lock22=locked11(h22,row22)
            textbutton (row22[1]+"   ·   "+(lock22 or ("%d мин"%row22[2]))) sensitive (not lock22) action (Confirm("Поцелуй нарушит договорённость о верности. Продолжить?", Return(row22[0])) if row22[0]=="kiss22" else Return(row22[0])) text_size 17
        hbox:
            spacing 15
            text "Наша история" size 20 bold True yalign 0.5
            textbutton "Новее" action SetScreenVariable("sheet",sheet-1) sensitive sheet>0 text_size 15
            textbutton "Раньше" action SetScreenVariable("sheet",sheet+1) sensitive (sheet+1)*3<len(history22.get(h22,[])) text_size 15
        if not history22.get(h22):
            text "Здесь останутся воспоминания о встречах. Пригласить на свидание можно во вкладке «Отношения»." size 16
        for date22,line22 in history22.get(h22,[])[sheet*3:sheet*3+3]:
            text ("День %d   ·   %s"%(date22,line22)) size 16 xmaximum 1100
