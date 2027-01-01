# library_functions, cikl, traits. Eyesight is a game counter.
default sight38 = 0
default referral38 = 0
default glasses38 = 0
default last_read38 = -1

init python:
    def seed_reader38():
        global last_read38
        if "bookworm_exp" not in profile_traits:
            profile_traits["bookworm_exp"]=10 if profile_traits.get("nerd_learn_home",0)>0 else 0
        if "bookworm" not in profile_traits:
            profile_traits["bookworm"]=int(profile_traits["bookworm_exp"]>0)
        if last_read38<0: last_read38=day-1

    def reader_day38():
        global sight38
        seed_reader38()
        if sight38<10: sight38-=1
        if sight38<100: sight38=max(0,sight38-renpy.random.randint(0,1))
        if profile_traits["bookworm"] and day>last_read38+2:
            profile_traits["bookworm_exp"]//=10
        profile_traits["bookworm"]=int(profile_traits["bookworm_exp"]>0)

    def reader_tick38(mins):
        global mood
        if not profile_traits.get("bookworm") or mins<=0: return
        for h in range((clock-mins)//60,clock//60):
            if last_read38==day:
                if mood<90: mood=clamp(mood+5)
            elif mood>(50 if day==last_read38+2 else 10):
                mood=clamp(mood-5)

    def blocked38():
        return sight38==500 or referral38==1

    def allow_read38(book):
        global sight38,referral38,receipt30,last_read38
        if blocked38():
            referral38=1
            receipt30="Текст расплывается. Открой «Инвентарь» → «Клиника» и запишись к окулисту."
            return False
        if book:
            seed_reader38()
            sight38+=1
            if profile_traits["bookworm"]:
                last_read38=day
                profile_traits["bookworm_exp"]+=1
        return True

    def reading_status38():
        if blocked38(): return "Не получается читать · нужен окулист"
        if not profile_traits.get("bookworm"): return "Чтение · без привычки"
        gap=max(0,day-last_read38)
        msg=("Сегодня уже читала","Хочется вернуться к книге","Сильно тянет почитать","Привычка слабеет")[min(gap,3)]
        return "Книголюб · опыт %d · %s"%(profile_traits.get("bookworm_exp",0),msg)
