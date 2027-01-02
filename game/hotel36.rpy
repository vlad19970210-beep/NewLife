default hotel_step36 = 0
default hotel_rank36 = 0
default hotel_tips36 = 0
default hotel_office36 = False
define maid36 = "pav_hotel_maid"

init python:
    def vacancy_result36(roll):
        global hotel_step36,receipt30
        if roll==11 and hotel_step36==0:
            hotel_step36=1
            receipt30="Отель «Фонари» ищет горничную. Открой «Карьера и банк» → «Вакансии» → «Уборка в отеле»."
        else:
            receipt30="Подходящих новых объявлений нет."

    def hotel_lock36(action,local43=False):
        if open_date20(): return "Заверши встречу."
        if local43:
            if node41!=(desk43 if action=="collect" else lobby43): return "Нужно приехать в отель."
        elif place!=j29[maid36][1]: return "Нужно приехать в отель."
        active=maid36 in hired29
        if action=="collect":
            return "" if wages29.get(maid36,0)>0 else "Нет начислений."
        if action=="wait":
            return "" if active and 900<=clock<960 and days29.get(maid36)!=day else "Ожидание с 15:00 до 16:00."
        if active:
            if action!="work": return "Уже работаешь здесь."
            if days29.get(maid36)==day: return "Сегодня смена уже была."
            return "" if 960<=clock<1020 else "Приходи с 16:00 до 17:00."
        if action=="poster" and not hotel_step36 or action=="ask" and hotel_step36==1:
            return "" if clock+1<1440 else "Слишком поздно."
        if action=="hire" and hotel_step36>=2:
            return "" if 720<=clock<840 else "Менеджер принимает с 12:00 до 14:00."
        return "Сначала пройди предыдущий этап."

    def hotel36_action(action,local43=False):
        global hotel_step36,hotel_rank36,hotel_tips36,money,mood,sweat,hotel_office36
        if hotel_lock36(action,local43): return
        if action=="poster":
            effort26(1,"job29")
            hotel_step36=1
            record26("В отеле есть вакансия. Спроси на ресепшене.")
        elif action=="ask":
            effort26(1,"job29")
            hotel_step36=2
            record26("О работе можно договориться с менеджером с 12:00 до 14:00.")
        elif action=="hire":
            effort26(11 if hotel_step36==3 else 16,"job29")
            hotel_step36=3
            hired29[maid36]=day
            record26("Отель · принята горничной. Обязательных смен нет.")
        elif action=="wait":
            effort26(960-clock,"job29")
            record26("16:00 · можно начать смену.")
        elif action=="collect":
            pay=wages29.pop(maid36)
            money+=pay
            record26("На ресепшене выдали %d ₽ за отработанные смены."%pay)
        elif action=="work":
            days29[maid36]=day
            count29[maid36]=count29.get(maid36,0)+1
            wages29[maid36]=wages29.get(maid36,0)+wage29(maid36)
            roll=renpy.random.randint
            tips=rooms=offices=0
            while clock<1140:
                mood=clamp(mood-5)
                sweat=clamp(sweat+sweat30(5))
                event=roll(0,120)
                hotel_rank36=min(100,hotel_rank36+roll(0,1))
                tip=(20+roll(0,40)+roll(0,hotel_rank36)) if roll(0,100-hotel_rank36//2)<25 else 0
                if 11<=event<=15:
                    effort26(30,"job29")
                    offices+=1
                    if not hotel_office36:
                        hotel_rank36=min(100,hotel_rank36+1)
                        hotel_office36=True
                else:
                    effort26(35,"job29")
                    rooms+=1
                    tips+=tip
            gl_gain("cleaning",roll(5,15))
            money+=tips
            hotel_tips36+=tips
            record26("Уборка · номеров %d, кабинетов %d · чаевые +%d ₽ · на ресепшене ждёт %d ₽."%(rooms,offices,tips,wages29[maid36]))

screen hotel36():
    $ step36="work" if maid36 in hired29 else "poster" if not hotel_step36 else "ask" if hotel_step36==1 else "hire"
    $ why36=hotel_lock36(step36)
    text "Горничная · Отель «Фонари»" size 23 bold True color "#91e3cc"
    text "Приходи в любой день с 16:00 до 17:00. Уборка до 19:00 с завершением последнего номера. За смену 375 ₽, чаевые сразу." size 17 xmaximum 665
    text ("Смен %d   ·   Ранг %d / 100   ·   Чаевые за всё время %d ₽"%(count29.get(maid36,0),hotel_rank36,hotel_tips36)) size 17
    text ("К получению на ресепшене · %d ₽"%wages29.get(maid36,0)) size 18 color "#efc388"
    if not hotel_lock36("wait"):
        textbutton "Подождать до 16:00" action Function(hotel36_action,"wait") text_size 18
    if why36:
        text why36 size 17 color "#efc388"
    textbutton (dict(poster="Прочитать объявление · 1 мин",ask="Спросить на ресепшене · 1 мин",hire="Поговорить с менеджером и устроиться",work="Убирать номера")[step36]) action Function(hotel36_action,step36) sensitive (not why36) text_size 17
    if wages29.get(maid36,0):
        textbutton "Забрать зарплату" action Function(hotel36_action,"collect") sensitive (not hotel_lock36("collect")) text_size 17
    if maid36 in hired29:
        textbutton "Уволиться из отеля" action Confirm("Уволиться? Начисления останутся на ресепшене.",Function(leave29,maid36)) text_size 17
