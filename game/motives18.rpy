# Stable IDs match arch_keys 0..9. The final four are independent of archetype.
define paths18 = (
    ("Хочу выйти в свет", "makeup", "party", 0),
    ("Хочу уверенно представить свою идею", "study", "speech", 1),
    ("Хочу обсудить прочитанную книгу", "study", "talk", 0),
    ("Хочу выступить по-своему", "dance", "speech", 1),
    ("Хочу поделиться личной историей", "reflect10", "speech", 0),
    ("Хочу сама выбрать компанию на вечер", "talk", "party", 0),
    ("Хочу выдержать две тренировки", "run", "run", 2),
    ("Хочу применить знания в работе", "study", "desk", 2),
    ("Хочу вести разговор, не теряя самообладания", "think", "speech", 1),
    ("Хочу найти компанию для танцев", "dance", "talk", 0),
    ("Хочу снова почувствовать связь с близкими", "call10", "talk", 0),
    ("Хочу восстановить силы", "rest", "pause10", 2),
    ("Хочу научиться выступать без спешки", "pause10", "speech", 1),
    ("Хочу вернуться к привычному ритму", "study", "run", 2),
    ("Хочу почувствовать себя желанной", "body20", "spark20", 3),
    ("Хочу первой признаться во влечении", "fantasy20", "spark20", 4),
    ("Хочу нежности без спешки", "pace20", "limits20", 5),
    ("Хочу сама задать тон свиданию", "pace20", "spark20", 5),
    ("Хочу доверить кому-то тайную фантазию", "fantasy20", "secret20", 4),
    ("Хочу говорить о сексе без стыда", "body20", "secret20", 3),
    ("Хочу перестать оценивать своё тело", "run", "body20", 3),
    ("Хочу оставить работу за дверью спальни", "pause10", "pace20", 5),
    ("Хочу флиртовать на своих условиях", "fantasy20", "limits20", 5),
    ("Хочу открыться без страха осуждения", "pace20", "secret20", 4),
    ("Хочу нравиться себе в зеркале", "care", "body20", 3),
    ("Хочу разобраться в своих фантазиях", "reflect10", "fantasy20", 4),
    ("Хочу понять, чего жду от близости", "pause10", "pace20", 5),
)
define routes18 = {
    "body20":"Близость → Взгляд в зеркало",
    "fantasy20":"Близость → Записать фантазию",
    "pace20":"Близость → Решить, к чему готова",
    "spark20":"На свидании → Сказать о влечении",
    "secret20":"На свидании → Обсудить фантазию",
    "limits20":"На свидании → Обсудить границы",
    "care":"Уход → Уход за кожей",
    "makeup":"Уход → Сделать макияж",
    "party":"Гардероб → Вечеринка, 18:00–21:30",
    "study":"Занятия → Почитать книгу",
    "speech":"Общение → Выступить перед группой",
    "talk":"Общение → Завести разговор",
    "dance":"Занятия → Репетиция танца",
    "reflect10":"Психология → Ценности → Обдумать важные вещи",
    "run":"Занятия → Пробежка",
    "desk":"Коворкинг → Место → Разобрать заказы",
    "think":"Занятия → Тренировать волю",
    "call10":"Психология → Состояние → Позвонить близкому",
    "rest":"Дом родителей → Моя комната → Отдохнуть",
    "pause10":"Психология → Состояние → Побыть в тишине",
}
define worries18 = (
    ("Страх отказа", "Мне кажется, что меня не хотят видеть.", "Поговорить или попросить поддержки", ("talk","call10","date10","connect18")),
    ("Страх оценки", "Боюсь, что все заметят мои ошибки.", "Выступить или пройти испытание", ("speech","exam10","dance")),
    ("Страх неудачи", "Мне трудно начинать дело без гарантии успеха.", "Завершить занятие или рабочую задачу", ("practice10","desk","gig","work","study")),
    ("Стыд за тело", "Вдруг вблизи я разочарую?", "Взглянуть на себя без придирок или признаться во влечении", ("body20","spark20")),
    ("Страх огласки", "А если об этом узнают другие?", "Записать фантазию или поговорить о приватности", ("fantasy20","secret20")),
    ("Страх давления", "Боюсь, что от меня будут ждать большего.", "Выбрать свой темп или обсудить границы", ("pace20","limits20")),
)
define echoes18 = ("Смелее в общении","Спокойнее на публике","Легче приступить к делу","Свободнее в своём теле","Легче открыться","Увереннее в своих границах")
default wish18 = -1
default picked18 = 0
default first18 = 0
default closed18 = 0
default recent18 = -1
default fear18 = [15]*6
default doubt18 = [0]*6
default fear_days18 = [0]*6
default relief_until18 = [0]*6
default story18 = []
default pressure_days18 = [0]*6
default aid_day18 = 0

init python:
    def journal18(line):
        story18.insert(0,(day,line))
        del story18[30:]

    def offers18():
        if wish18>=0 or closed18==day: return []
        if private20: return private_offers20()
        pool=tendencies18()
        if active9()>=0 and active9() not in pool:
            pool.insert(0,active9())
        need=11 if burnout18>=40 or strain>=65 else 10 if lonely18>=40 else 12 if fear18[1]>=40 else 13
        pref=(13,13,10,11)[preference18.index(max(preference18))]
        result=[]
        for k in pool+[need,pref,10,11,12,13]:
            if k not in result and k!=recent18:
                result.append(k)
        return result[:3]

    def take18(idx):
        global wish18,picked18,first18
        if idx not in offers18(): return
        wish18,picked18,first18=idx,day,0
        journal18("Выбрала цель · "+paths18[idx][0])

    def finish18(outcome):
        global wish18,picked18,first18,closed18,recent18,confidence18,mood
        if wish18<0: return
        title,_,_,i=paths18[wish18]
        if outcome=="done":
            relief_until18[i]=day+7
            confidence18=clamp(confidence18+3)
            mood=clamp(mood+4)
            fear18[i]=clamp(fear18[i]-8)
            journal18("Получилось! "+title+" · "+echoes18[i]+" до дня %d."%(day+7))
        elif outcome=="expired":
            journal18("Срок прошёл · "+title+". Можно выбрать новую цель.")
        else:
            journal18("Передумала · "+title+".")
        recent18,closed18=wish18,day
        wish18,picked18,first18=-1,0,0

    def concern18(i,points,reason,d):
        if pressure_days18[i]==d: return
        pressure_days18[i]=d
        before=fear18[i]
        fear18[i]=clamp(before+points)
        if fear18[i]!=before:
            journal18("%s · %s +%d."%(reason,worries18[i][0].lower(),fear18[i]-before))

    def action18(key):
        global first18,strain
        for i,row in enumerate(worries18):
            if key not in row[3] or fear_days18[i]==day: continue
            fear_days18[i]=day
            stress=fear18[i]//20+3*int(doubt18[i]>=3)
            ease=4 if day<=relief_until18[i]<day+7 else 0
            prev=strain
            strain=clamp(strain+stress-ease)
            old=fear18[i]
            fear18[i]=clamp(old-5)
            if old>=20 or ease or doubt18[i]>=3:
                journal18("%s · страх −%d, влияние на напряжение %+d."%(row[0],old-fear18[i],strain-prev))
        if wish18<0: return
        title,first,last,i=paths18[wish18]
        if not first18 and key==first and day<picked18+2:
            first18=day
            journal18("Первый шаг сделан. Со следующего дня · "+routes18[last])
        elif first18 and day>first18 and key==last:
            finish18("done")

    def evening18(done,goal,work,contact):
        # Runs once per completed day, after day has advanced. The dates of
        # individual actions still refer to the outgoing day.
        global closed18
        d=day-1
        risks20(d)
        risks=(not contact and lonely18>=40, strain>=65 and any(k in used10 for k in ("speech","party","exam10")),
               (goal in ("plan18","move18") and not done) or (work>=240 and strain>=65))
        for i,risk in enumerate(risks+(False,False,False)):
            if risk and pressure_days18[i]!=d:
                before=fear18[i]
                fear18[i]=clamp(before+8)
                journal18(("Не хватало общения","Тяжёлый выход к людям","Нагрузка или отложенная цель")[i]+" · "+worries18[i][0].lower()+" +%d."%(fear18[i]-before))
            elif not risk and fear_days18[i]!=d and pressure_days18[i]!=d:
                fear18[i]=max(0,fear18[i]-2)
            prior=doubt18[i]
            doubt18[i]=min(5,prior+1) if fear18[i]>=50 else max(0,prior-1)
            if prior<3<=doubt18[i]: journal18("Закрепилась мысль · "+worries18[i][1])
            if prior>=3>doubt18[i]: journal18("Сомнения ослабли · "+worries18[i][0].lower()+".")
            if relief_until18[i]==d: journal18("Завершилось действие · "+echoes18[i]+".")
        if wish18>=0 and (day>picked18+2 or (not first18 and day==picked18+2)):
            finish18("expired")
            closed18=d

    def strongest20():
        return max(range(3,6) if deepfear20 else range(3),key=lambda j:fear18[j])

    def help_rows18():
        return [("reflect19","Разобрать тревожную мысль",20,0,
                 "Уже разбирала сегодня" if aid_day18==day else "Сейчас спокойно" if fear18[strongest20()]==0 else "")]

    def rethink18():
        global aid_day18
        i=strongest20()
        old=fear18[i]
        fear18[i]=clamp(old-10)
        aid_day18=day
        line="Записала, что меня пугает, и вспомнила, когда справлялась. %s −%d."%(worries18[i][0],old-fear18[i])
        journal18(line)
        return line

screen motives_panel18():
    if mindpage==8:
        vbox:
            spacing 11
            if wish18>=0:
                $ title19,first19,last19,area19=paths18[wish18]
                text title19 size 22 bold True color "#91e3cc"
                text ("До конца дня %d   ·   Шагов выполнено %d из 2"%(picked18+2,int(bool(first18)))) size 17 color "#efd2a8"
                text ("1. "+routes18[first19]+("   ✓" if first18 else "")) size 18
                text ("2. "+routes18[last19]) size 18
                text ("Второй шаг доступен завтра." if first18==day else "Сегодня можно завершить цель." if first18 else "Сделай первый шаг сегодня или завтра. Второй шаг засчитается в другой день.") size 16 xmaximum 750 color "#b1c6d6"
                text ("Награда · уверенность +3, настроение +4, страх −8. На неделю — «%s»."%echoes18[area19]) size 17 xmaximum 740
                textbutton "Отказаться без штрафа" action Function(finish18,"cancel")
            elif closed18==day:
                text "На сегодня достаточно" size 23 bold True color "#91e3cc"
                text "Новые желания появятся утром. Историю решений можно посмотреть в разделе «Опыт»." size 17 xmaximum 720
            else:
                hbox:
                    spacing 15
                    textbutton "Повседневные" action SetVariable("private20",False) selected (not private20)
                    textbutton "Интимные желания" action SetVariable("private20",True) selected private20
                if private20:
                    text "Психология → Близость. До встречи и на свидании можно выбрать по одной теме." size 16 color "#efd2a8"
                text "Выбери одно желание или оставь день свободным. Два шага в разные дни, три дня на всё. Пропуск без штрафа." size 16 color "#b1c6d6" xmaximum 750
                for offer19 in offers18():
                    $ title19,first19,last19,area19=paths18[offer19]
                    button:
                        xsize 760
                        padding (13,9)
                        action Function(take18,offer19)
                        vbox:
                            spacing 4
                            hbox:
                                spacing 20
                                text title19 size 18 bold True xmaximum 540
                                text (arch_names[offer19%14] if offer19%14<10 else "Личное") size 16 color (arch_colors[offer19%14] if offer19%14<10 else "#91e3cc")
                            text (routes18[first19]+"   /   "+routes18[last19]) size 15 color "#cfdfec" xmaximum 725
            for i19 in range(len(worries18)):
                if relief_until18[i19]>=day:
                    text ("%s   ·   до дня %d включительно"%(echoes18[i19],relief_until18[i19])) size 16 color "#91e3cc"
    elif mindpage==9:
        vbox:
            spacing 10
            hbox:
                spacing 12
                textbutton "Общие страхи" action SetVariable("deepfear20",False) selected (not deepfear20)
                textbutton "Интимные страхи" action SetVariable("deepfear20",True) selected deepfear20
            for i19 in (range(3,6) if deepfear20 else range(3)):
                $ row19=worries18[i19]
                hbox:
                    spacing 12
                    text row19[0] size 18 xsize 185 bold True
                    bar value fear18[i19] range 100 xsize 174 ysize 8 yalign 0.5 left_bar Solid("#efaa86") right_bar Solid("#354959")
                    text ("%d / 100"%fear18[i19]) size 17 xsize 90
                    text ("Комплекс" if doubt18[i19]>=3 else "Риск закрепления" if doubt18[i19] else "Нет комплекса") size 16 color ("#efaa86" if doubt18[i19] else "#91e3cc")
                if doubt18[i19]>=3:
                    text row19[1] size 16 color "#efd2a8"
                text ("Что помогает · "+row19[2]) size 16 color "#b1c6d6"
            text "От 50 баллов за три тяжёлых дня может закрепиться комплекс. Он добавляет 3 к напряжению при первом связанном действии за день. Ни один выбор не блокируется." size 16 xmaximum 740
            text ("Разбор мысли · "+worries18[strongest20()][0].lower()+" −%d"%min(10,fear18[strongest20()]) if fear18[strongest20()] else "Сейчас тревога не мешает.") size 16 color "#91e3cc"
            if aid_day18==day:
                text "Сегодня я уже разобрала тревожную мысль." size 15 color "#b1c6d6"
    else:
        vbox:
            spacing 11
            text "Что изменилось после моих решений" size 21 bold True color "#91e3cc"
            text "Успех помогает семь следующих дней. Первое связанное действие в день даёт на 4 меньше напряжения. Повторный успех продлевает эффект." xmaximum 740 size 16 color "#b1c6d6"
            if not story18:
                text "Здесь появятся причины перемен. Начать можно во вкладке «Желания»." size 17
            else:
                default logpage19 = 0
                $ pages19 = (len(story18)+4)//5
                hbox:
                    spacing 12
                    textbutton "Новее" action SetLocalVariable("logpage19",logpage19-1) sensitive logpage19>0
                    text ("%d / %d"%(logpage19+1,pages19)) size 17 yalign 0.5
                    textbutton "Раньше" action SetLocalVariable("logpage19",logpage19+1) sensitive logpage19+1<pages19
                for dy19,msg19 in story18[logpage19*5:logpage19*5+5]:
                    hbox:
                        spacing 18
                        text ("День %d"%dy19) color "#91e3cc" size 16 xsize 93
                        text msg19 size 17 xmaximum 620
