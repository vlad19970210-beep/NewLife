testcase auto40qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup40qa()
    click "Карьера и банк"
    click "Автомобили"
    click "Практика · 120 мин"
    $ lessons40qa()
    click "Сдать экзамен"
    $ assert licence40 and lessons40==-1 and clock==660
    click "Автосалон"
    click "Рынок и сервис"
    $ salon40qa()
    click "Далее"
    click "Далее"
    screenshot "catalog40"
    click "Моя машина"
    click "Открыть карту"
    click "Бирюлёво Восточное"
    click "Магазин"
    click "За рулём"
    $ arrival40qa()
    click "Карьера и банк"
    click "Автомобили"
    click "АЗС и сервис"
    click "Полный бак"
    click "Канистра 5 л"
    $ service40qa()
    click "С пробегом"
    click "Осмотреть"
    $ second40qa()
    click "Моя машина"
    screenshot "auto_complete"

init python:
    def setup40qa():
        global day,clock,money,bank26,hidden13,place
        hidden13=False
        money=30000
        bank26=0
        place="Коворкинг"
        day=6
        clock=540
        course40(-1)
        assert lessons40==-1 and money==30000
        day=8
        course40(-1)
        course40(-1)
        assert lessons40==0 and money==0

    def lessons40qa():
        global day,clock,bank26,money
        course40(1)
        assert clock==660 and lessons40==1
        for expected in range(1,13):
            day+=1
            while u_weekday()>4: day+=1
            clock=540
            if expected<12: course40(expected)
        assert lessons40==12 and not licence40
        # The exam may fall on a Monday. The dealer is open on Tuesdays.
        if u_weekday()==0: day+=1
        money=1000000
        bank26=535799
        renpy.restart_interaction()

    def salon40qa():
        global bank26
        assert market40() and not car40 and len(showroom40)==23
        buy_car40(6,deal40(6))
        assert not car40
        bank26+=1
        buy_car40(6,deal40(6))
        buy_car40(6,deal40(6))
        assert here40() and car40==6 and bank26==0 and fuel40==3 and hp40==400
        renpy.restart_interaction()

    def arrival40qa():
        global place,parked40,wreck40
        if not trips40:
            assert wreck40 and place==parked40=="Бизнес-центр" and fuel40==3
            # Continue the service fixture even on the rare failed start.
            place=parked40="Магазин"
            wreck40=False
        else:
            assert trips40==1 and place==parked40=="Магазин" and fuel40==2 and 397<=hp40<=399
        renpy.restart_interaction()

    def service40qa():
        global place,hp40,wreck40,clock,fuel40,day
        assert fuel40==50 and cans40==1
        assert "pour" not in services40()
        fuel40=45
        service40("pour",services40()["pour"])
        assert fuel40==50 and not cans40
        place="Бизнес-центр"
        day=23
        clock=540
        assert not here40() and drive_block40("Арбат")
        wreck40=True
        hp40=200
        cash=funds26()
        service40("tow",services40()["tow"])
        assert here40() and repair_cost40()==32000
        service40("repair",services40()["repair"])
        assert not wreck40 and hp40==maxhp40==200 and funds26()==cash-34500
        hp40=150
        assert "repair" not in services40()
        hp40=149
        service40("repair",services40()["repair"])
        assert hp40==200 and clock==720
        quote_car40()
        offer=appraisal40
        assert 150000<=offer<=220000
        cash=funds26()
        sell_car40(offer)
        sell_car40(offer)
        assert not car40 and funds26()==cash+offer and clock==780
        renpy.restart_interaction()

    def second40qa():
        assert offers40
        for k in secondhand40:
            inspect40(k)
            original=deal40(k)
            inspect40(k)
            assert deal40(k)==original
        assert len(offers40)==8
        buy_car40(-1,deal40(-1))
        assert wreck40 and car40==1 and fuel40==3 and offers40[-1]==(-1,-1)
        assert drive_block40("Магазин")
        renpy.restart_interaction()
