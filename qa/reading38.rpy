testcase reading38qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ start38qa()
    click "Инвентарь"
    click "Книги"
    click "Читать час"
    $ assert clock==480 and cp_pages==400 and referral38==1
    $ blocked38qa()
    click "Клиника"
    click "Показать свободное время"
    $ assert len(slots38(0))==7
    screenshot "slots38"
    click "Сегодня ·"
    $ assert 0 in booking38 and 0<booking38[0]-now30()<=45
    click "Пройти на приём"
    $ assert glasses38==1 and referral38==2 and sight38==501 and not booking38
    click "Стильные очки"
    $ assert glasses38==2 and not corrections38(0)
    $ exams38qa()
    click "К книгам"
    click "Читать час"
    $ assert cp_pages<400 and sight38==502 and last_read38==day
    $ prepare38qa()
    click "К игре"
    click "Карьера и банк"
    click "Недвижимость"
    click "Ремонт квартиры"
    screenshot "repair38"
    $ works38qa()
    screenshot "reading_complete"

init python:
    def start38qa():
        global hidden13,money,bank26,sight38,cp_book,cp_pages,cp_due,total37
        hidden13=False
        money=200000
        bank26=250000
        cp_book="Фэнтези"
        cp_due=day+14
        cp_pages=total37=400
        sight38=500
        profile_traits["bookworm"]=1
        profile_traits["bookworm_exp"]=10

    def blocked38qa():
        global place,cp_room
        change30("mag_computer",1)
        n=stock30("mag_computer")
        use30("mag_computer")
        assert stock30("mag_computer")==n and clock==480
        place="Кампус"
        cp_room="library"
        cp_act("read")
        assert clock==480 and cp_pages==400
        place="Коворкинг"
        renpy.restart_interaction()

    def exams38qa():
        global place,clock,day,alignment38,missing38
        balance=funds26()
        treatment38(0,"frames")
        assert funds26()==balance and looks38()==5
        search38(1)
        ts,fee=slots38(1)[-1]
        assert ts//1440>day and (ts//1440-1)%7<5 and not fee
        reserve38(1,ts,fee)
        checkin38(1)
        assert booking38[1]==ts
        day=ts//1440
        clock=ts%1440-65
        alignment38=1
        checkin38(1)
        assert clock==ts%1440+10
        treatment38(1,"braces")
        assert braces38 and removal38==day+180 and funds26()==balance-4500
        day=removal38
        clock=600
        booking38[1]=now30()
        checkin38(1)
        assert braces38
        day+=1
        booking38[1]=now30()
        checkin38(1)
        assert not braces38 and alignment38==0 and clock==635
        treatment38(1,"align")
        assert alignment38==-1 and looks38()==0
        booking38[1]=now30()-90
        checkin38(1)
        assert not booking38 and not visit38
        place=home25()
        renpy.restart_interaction()

    def prepare38qa():
        global place,clock,day
        day+=3
        reader_day38()
        assert profile_traits["bookworm_exp"]==1
        day+=1
        reader_day38()
        assert not profile_traits["bookworm"]
        place="Коворкинг"
        booking38[0]=now30()
        checkin38(0)
        balance=funds26()
        treatment38(0,"laser")
        assert not sight38 and not glasses38 and funds26()==balance-75000
        deeds26.append(1)
        place="Магазин"
        clock=480
        renpy.restart_interaction()

    def works38qa():
        global clock
        estimate37(1)
        assert 1 in estimates37
        for room in rooms38:
            renovate38(1,room)
            renovate38(1,room)
        assert bank26==0 and investment38(1)==250000 and not estimates37
        estimate37(1)
        value=estimates37[1]
        assert 290500<=value<=324500
        sell37(1,value)
        assert not investment38(1) and bank26==value*95//100
        assert not deeds26
        renpy.restart_interaction()
