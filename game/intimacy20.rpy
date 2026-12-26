# Per-person memory. All romantic contacts are adults, ID 0 is family.
default trust20 = {}
default recall20 = {}
default past_topic20 = {}
default private20 = False
default deepfear20 = False
define topics20 = {
    "body20": ("Посмотреть на себя без придирок", "В зеркале я сначала заметила привычные недостатки. Потом поймала себя на мысли, что мне нравится моя улыбка."),
    "fantasy20": ("Записать свою фантазию", "Мне хочется самой сделать первый шаг. Пока оставлю эту фантазию в дневнике."),
    "pace20": ("Решить, к чему я сегодня готова", "Мне хочется поцелуев, но я пока не решила, захочу ли большего. Можно передумать."),
    "spark20": ("Сказать, что меня привлекает", "Я впервые вслух призналась, что меня заводит этот взгляд."),
    "secret20": ("Обсудить фантазию и приватность", "Я рассказала, о чём фантазирую. Мы договорились, что этот разговор останется между нами."),
    "limits20": ("Обсудить границы и защиту", "Мы обсудили защиту и договорились остановиться, если кому-то станет некомфортно.")
}
define replies20 = ("", "Саша выключает музыку. «Я слушаю. У нас весь вечер».", "Лера улыбается. «Мне тоже было неловко заговорить об этом первой».", "Тимур отодвигает чашку. «Давай без намёков. Так мне легче тебя понять».", "Ника сжимает мою ладонь. «Давай в твоём темпе».", "Илья убирает телефон. «Сейчас мы только вдвоём».", "Мира кивает. «Спасибо, что сказала прямо. Я тоже хочу кое-чем поделиться».", "Костя краснеет. «Я всю дорогу репетировал, как начать этот разговор».")+tuple(p[0]+" улыбается. «Мне приятно, что ты доверяешь мне»." for p in extra24)
init python:
    def migrate20():
        for values,initial in ((fear18,15),(doubt18,0),(fear_days18,0),(pressure_days18,0),(relief_until18,0)):
            while len(values)<len(worries18):
                values.append(initial)
    config.after_load_callbacks.append(migrate20)

    def private_offers20():
        # Keep the original 14 IDs intact, then one wish per archetype.
        archetypes=tendencies18()
        if active9()>=0 and active9() not in archetypes:
            archetypes.insert(0,active9())
        priority=24+fear18[3:].index(max(fear18[3:]))
        pick=25 if desire10()>=45 else 26 if strain>=45 else 24
        favored=preference22()
        if favored>=0: pick=(24,25,26)[favored]
        out=[]
        for idx in [14+i for i in archetypes]+([pick,priority] if favored>=0 else [priority,pick])+[26,25,24]:
            if idx not in out and idx!=recent18: out.append(idx)
        return out[:3]

    def open_date20():
        return eligible25(today11) and used10.get("date10") and not (used10.get("yes10") or used10.get("no10"))

    def rows20():
        if used10.get("date10") and not open_date20(): return []
        ondate=open_date20()
        keys=("spark20","secret20","limits20") if ondate else ("body20","fantasy20","pace20")
        if ondate and used10.get("limits20") and not (used10.get("spark20") or used10.get("secret20")): keys=("spark20","secret20")
        if any(used10.get(k) for k in keys):
            if ondate and not used10.get("limits20"): keys=("limits20",)
            else: return []
        lock="Оставь 15 мин на прощание" if ondate and clock+30>=1440 else ""
        return [(k,topics20[k][0],15,0,lock) for k in keys]

    def experience20(k):
        global boundaries18, arousal9, strain
        msg=topics20[k][1]
        if k in ("pace20","limits20"): boundaries18=clamp(boundaries18+2)
        if k in ("fantasy20","spark20"): arousal9=min(150,arousal9+desire10()//5)
        if open_date20():
            i=today11
            trust20[i]=clamp(trust20.get(i,0)+8)
            previous=past_topic20.get(i)
            if previous and previous[1]==k and day-previous[0]<=7:
                msg+=" "+{"spark20":"«Я помню, как ты на меня смотрела тогда. Мне тоже хочется быть ближе».","secret20":"«Я помню наш секрет. Он остался между нами».","limits20":"«Я помню наш разговор. Что тебе хочется сегодня?»"}[k]
            else:
                msg+=" "+replies20[i]
            past_topic20[i]=(day,k)
            msg+=match21(i,k)
            topic22(i,k)
            update23(i,k)
            recall20[i]=(day,msg)
            journal18(people11[i][0]+" · "+topics20[k][0]+". Доверие %d/100."%trust20[i])
        else:
            journal18(msg)
        return msg

    def goodbye20(k):
        global strain
        i=today11
        if not open_date20(): return ""
        if k=="yes10": personal28(i)
        finish_date22(i,k)
        ease=min(5,trust20.get(i,0)//8)
        ease=min(ease,strain)
        strain=clamp(strain-ease)
        line=("После близости мы ещё долго лежали рядом." if k=="yes10" else "Мы попрощались без давления. Я сама выбрала, где остановиться.")
        topic=past_topic20.get(i)
        if topic and topic[0]==day:
            memory={"spark20":"Я первой призналась во влечении.","secret20":"Мы доверили друг другу секрет.","limits20":"Мы обсудили, где проходит граница."}[topic[1]]
            recall20[i]=(day,memory+" "+line)
        else:
            recall20[i]=(day,line)
        journal18(people11[i][0]+" · "+line+" Доверие смягчает напряжение на %d."%ease)
        return line

    def risks20(d):
        if not used10.get("date10"): return
        if strain>=55 and confidence18<45:
            concern18(3,12,"На свидании я придиралась к своей внешности",d)
        if used10.get("yes10") and not used10.get("secret20") and strain>=50:
            concern18(4,12,"После напряжённого вечера тревожусь о приватности",d)
        if used10.get("yes10") and strain>=50 and not (used10.get("pace20") or used10.get("limits20")):
            concern18(5,12,"В тяжёлый день не обсудили ожидания",d)

screen date_panel20():
    $ who20=today11 if today11>0 else target11()
    $ memory20=recall20.get(who20)
    text ("%s, %d   ·   Доверие %d/100   ·   Желание %d   ·   Возбуждение %d"%(people11[who20][0],people11[who20][1],trust20.get(who20,0),desire10(),arousal9)) size 19 bold True color "#91e3cc"
    text ("Свидания %d   ·   Близость %d   ·   Личные границы %d/100"%(dates10,close10,boundaries18)) size 16
    if plan12:
        text "Планируем без защиты. Отмена в разделе «Организм → Семья»." size 16 color "#efaa86"
    if memory20 and memory20[0]!=day:
        text ("Помню нашу встречу · "+memory20[1]) size 15 color "#cfdfec" xmaximum 750
    if diary10 and diary10[0][0]==day and diary10[0][4]==mindnote and (used10.get("date10") or not rows20()):
        text mindnote size 16 xmaximum 750 color "#efd2a8"
    elif open_date20():
        text "Можно обсудить границы и ещё одну тему. Решение остаётся за вами." size 16
    elif not used10.get("date10"):
        text "До свидания есть время разобраться в желаниях. Выбери одну тему или сразу пригласи на встречу." size 16 xmaximum 750
