# The current partner follows the heroine when changing residence.
default resident27 = -1
default offer27 = -1
default retry27 = {}
default since27 = 0
default acted27 = 0
default processed27 = 0
default routine27 = 0
default message27 = ""

init python:
    def living27():
        return partner11>0 and resident27==partner11

    def ready27(i):
        if not eligible25(i) or i!=partner11: return "Сначала нужно стать парой."
        if secret22 or repair22.get(i): return "Сначала поговорите о верности во вкладке «Чувства»."
        if i in fights11 or hurt23.get(i,0)>=15 or jealousy21.get(i,0)>=30:
            return "Сначала разберитесь с обидой или ревностью."
        if dates11[i]<3: return "Хочу провести вместе хотя бы три свидания."
        if trust20.get(i,0)<16 or attachment22(i)<35: return "Мне нужно больше времени. Нужны доверие 16 и привязанность 35."
        if npcfeel23(i)<55: return "Мне хорошо с тобой, но к переезду я пока не готовлюсь. Нужны чувства партнёра 55."
        if retry27.get(i,0)>day: return "Договорились вернуться к вопросу в день %d."%retry27[i]
        return ""

    def household_day27():
        global processed27,offer27,routine27,note,strain,message27
        if processed27>=day: return
        processed27=day
        i=partner11
        if living27():
            if day-1>since27 and acted27!=day-1:
                routine27+=1
                if routine27>=3:
                    routine27=0
                    hurt23[i]=clamp(hurt23.get(i,0)+5)
                    strain=clamp(strain+3)
                    message27="Три дня без времени друг для друга. Обида +5, напряжение +3."
                    remember22(i,message27)
                    note+=" "+message27
        elif ready27(i):
            offer27=-1
        elif offer27!=i:
            offer27=i
            note+=" "+people11[i][0]+" предлагает жить вместе. Открой «Люди → Вдвоём»."
            remember22(i,"Мне предложили съехаться. Можно ответить позже.")

    def join27(i):
        global resident27,offer27,since27,routine27,message27
        if living27() or ready27(i): return
        resident27=i
        since27=day
        offer27=-1
        routine27=0
        message27="Теперь мы живём вместе. Платим за аренду поровну."
        remember22(i,message27)

    def leave27(i,ended=False):
        global resident27,offer27,routine27,message27,since27
        if not eligible25(i) or i!=partner11: return
        if offer27==i: offer27=-1
        if resident27==i:
            resident27=-1
            routine27=since27=0
            message27="Мы разъехались. За будущие ночи плачу сама."
        elif not ended:
            message27="Отложили переезд на неделю. Отношения не изменились."
        else:
            message27=""
        retry27[i]=day+7
        if message27: remember22(i,message27)

    def block27():
        if not living27(): return "Вы живёте отдельно"
        if acted27==day: return "Сегодня уже провели время вместе"
        if place!=home25(): return "Сначала вернись домой"
        if open_date20(): return "Заверши свидание"
        if clock<1080 or clock+45>=1440: return "Начало с 18:00 до 23:14"
        return ""

    def evening27(i,k):
        global acted27,routine27,message27,mood,strain
        if i!=partner11 or block27() or k not in (0,1,2): return
        acted27=day
        routine27=0
        effort26(45,"talk")
        last11[i]=day
        if k==0:
            trust20[i]=clamp(trust20.get(i,0)+2)
            hurt23[i]=max(0,hurt23.get(i,0)-4)
            message27="Разделили дела по дому. Доверие +2, обида −4."
        elif k==1:
            warm22(i,3)
            affection23[i]=clamp(npcfeel23(i)+2)
            mood=clamp(mood+4)
            message27="До титров спорили о финале. Привязанность +3, чувства партнёра +2, настроение +4."
        else:
            strain=clamp(strain-6)
            message27="Договорились провести вечер каждый за своим занятием. Напряжение −6."
        remember22(i,message27)

screen household27():
    $ mate27=partner11
    vbox:
        spacing 13
        xmaximum 1100
        if mate27<=0:
            text "Пока живу одна" size 26 color "#91e3cc" bold True
            text "Познакомься с кем-нибудь в городе или в приложении знакомств. Во вкладке «Отношения» можно предложить свидание и стать парой." size 19
            text "Для совместной жизни нужны три свидания, доверие 16, привязанность 35 и чувства партнёра 55." size 18
        else:
            text ("%s   ·   %s   ·   %s"%(people11[mate27][0],home25(),"Живём вместе с дня %d"%since27 if living27() else "Живём отдельно")) size 25 color "#91e3cc" bold True
            text ("Мои чувства — %s   ·   %s — %s"%(feeling22(mate27),people11[mate27][0],status23(mate27))) size 19
            text ("Свидания %d   ·   Доверие %d   ·   Привязанность %d   ·   Чувства партнёра %d   ·   Обида %d"%(dates11[mate27],trust20.get(mate27,0),attachment22(mate27),npcfeel23(mate27),hurt23.get(mate27,0))) size 18
            text ("Моя аренда за ночь %d ₽   ·   Ближайший счёт %d ₽   ·   Прошлый долг %d ₽"%(rent26(lease25),forecast25(),due())) color "#efd2a8" size 19
            if living27():
                text "Аренду делим пополам. При переезде едем вместе. В собственном жилье аренды нет." size 18
                text ("Время вдвоём   ·   45 минут   ·   Пропущено вечеров подряд %d из 3"%routine27) size 21 bold True
                text (block27() or "Три пропущенных вечера подряд повышают обиду и напряжение.") size 17
                hbox:
                    spacing 12
                    for k27,title27 in enumerate(("Разделить домашние дела","Посмотреть кино","Дать друг другу пространство")):
                        textbutton title27 action Function(evening27,mate27,k27) sensitive (not block27()) text_size 17
                textbutton "Разъехаться, оставаясь парой" action Confirm("С этой ночи оплачивать аренду самостоятельно? Съехаться снова можно через неделю.",Function(leave27,mate27)) text_size 17
            elif ready27(mate27):
                text ready27(mate27) size 19 color "#efd2a8"
            else:
                text ("«Давай попробуем жить вместе? Хочу просыпаться рядом с тобой»" if offer27==mate27 else "Мы готовы обсудить переезд.") size 20
                text "Будущую аренду делим поровну. При смене квартиры переезжаем вместе." size 18
                hbox:
                    spacing 16
                    textbutton ("Согласиться" if offer27==mate27 else "Предложить съехаться") action Function(join27,mate27)
                    textbutton "Отложить на неделю" action Function(leave27,mate27)
            if message27:
                text message27 size 17 color "#91e3cc"
