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
    $ road401qa()
    click "Далее"
    click "Далее"
    screenshot "catalog40"
    click "Моя машина"
    $ alcohol10=120
    click "Открыть карту"
    click "Бирюлёво Восточное"
    click "Магазин"
    click "За рулём"
    if screen "patrol_choice40":
        click "Дать взятку"
    $ arrival40qa()
    $ night42qa()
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
    $ dealer_setup42qa()
    click "Оценить машину"
    $ assert appraisal40>0
    click "Вернуться · 5 мин"
    $ assert not appraisal40 and clock==605
    click "Оценить машину"
    $ assert appraisal40>0
    click "Вернуться · 5 мин"
    $ assert not appraisal40 and clock==610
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
        global place,parked40,wreck40,alcohol10
        if not trips40:
            assert (wreck40 or "Инспектор" in auto_note40) and not patrol40
            assert place==parked40=="Бизнес-центр" and fuel40==3
            # Continue the service fixture even on the rare failed start.
            place=parked40="Магазин"
            wreck40=False
        else:
            assert trips40==1 and place==parked40=="Магазин" and fuel40==2 and 397<=hp40<=399
        alcohol10=0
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

    def road401qa():
        global alcohol10,money,licence40,hp40,wreck40,parked40,trips40,fuel40,auto_note40,note,result26
        old=(money,licence40,hp40,wreck40,parked40,trips40,fuel40,alcohol10,auto_note40,note,result26)
        entries=list(ledger26)
        def draws(*values):
            it=iter(values)
            def roll(a,b):
                n=next(it)
                assert a<=n<=b
                return n
            return roll
        dest="Магазин"
        alcohol10=180
        assert alcohol_level40()==3 and not drive_block40(dest)
        assert not depart40(dest,draws(999,2)) and patrol40
        money=49999
        settle_patrol40(True)
        assert patrol40 and money==49999
        money=50000
        settle_patrol40(True)
        settle_patrol40(False)
        assert not money and licence40 and not patrol40
        assert not depart40(dest,draws(999,0))
        settle_patrol40(False)
        assert not licence40 and drive_block40(dest) and here40()
        licence40=True
        alcohol10=541
        assert alcohol_level40()==10 and not depart40(dest,draws(999,10,49))
        assert not patrol40 and wreck40 and hp40==200 and here40() and fuel40==3
        wreck40=False
        hp40=400
        assert depart40(dest,draws(999,10,50,1))
        assert parked40==dest and fuel40==2 and hp40==399
        money,licence40,hp40,wreck40,parked40,trips40,fuel40,alcohol10,auto_note40,note,result26=old
        ledger26[:]=entries

    def dealer_setup42qa():
        global day,clock,place,parked40
        day,clock=23,600
        place=parked40="Бизнес-центр"
        renpy.restart_interaction()

    def night42qa():
        global money,bank26,clock,cans40,fuel40,parked40
        old=(money,bank26,clock,cans40,fuel40,parked40)
        for clock in (479,480,1319,1320,1380):
            assert "fill" in services40() and "can" in services40()
        money=bank26=0
        for key in ("fill","can"): service40(key,services40()[key])
        assert (fuel40,cans40)==(old[4],old[3]) and not funds26()
        money=2000
        cost=services40()["fill"][1]
        service40("fill",services40()["fill"])
        service40("can",services40()["can"])
        assert money==1850-cost and fuel40==50 and cans40==1
        cans40=5
        assert "can" not in services40()
        fuel40=0
        parked40="Бизнес-центр"
        assert "fill" not in services40()
        money,bank26,clock,cans40,fuel40,parked40=old
        renpy.restart_interaction()
