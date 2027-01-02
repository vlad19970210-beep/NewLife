testcase transport42qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup42qa()
    click "Карта Москвы"
    click "Санкт-Петербург"
    click "Городской парк"
    click "Центр города"
    click "Вокзал · Центр города"
    click "Посмотреть расписание поездов"
    screenshot "departures42"
    click "Закрыть расписание"
    click "Подойти к кассе"
    click "Билет · Павловск"
    $ assert money==9850 and node41==hall42 and clock in (642,662)
    $ alight42qa()
    click "Остановка · Вокзал Павловска"
    click "Подойти к билетному автомату"
    click "Проездной · 7 дн."
    click "Вернуться"
    click "Доехать · Гадюкино"
    $ alight42qa()
    click "Доехать · Пригород"
    $ alight42qa()
    $ assert node41==bus41 and bus_until42==8 and money==9350
    click "Станция метро"
    $ assert node41==("metro","suburbs")
    click "К игре"
    click "Карта Москвы"
    click "Санкт-Петербург"
    $ assert node41==("metro","suburbs")
    screenshot "transport_complete"

init python:
    def setup42qa():
        global day,clock,money,bank26,hidden13,node41,bus_until42,train_until42,until41
        day,clock,money,bank26,hidden13=1,540,10000,0,False
        for station in stations41:
            node41=("metro",station)
            for clock,until41 in ((540,1),(540,2),(60,1)):
                expected=[50,250,750,6500] if station in ("industrial","suburbs") and until41==1 and clock==540 else []
                assert sorted(row[3] for key,row in choices41().items() if str(key).startswith("pass_"))==expected
        clock=540
        node41=("metro","industrial")
        for period,price in ((1,50),(7,250),(30,750),(365,6500)):
            until41=day
            before=money
            go41(node41,"pass_"+str(period))
            assert until41==day+period and money==before-price and "machine" not in choices41()
        until41=0
        money=10000
        for kind,data,count in (("train",train42,20),("bus",buses42,32)):
            checked=0
            for src in data:
                node41=data[src][4] if kind=="train" else ("bus",src+"_tickets")
                for dst in routes42(kind,src):
                    row=choices41()["trip42_"+dst]
                    assert row[4] and stop42(row[1])[:2]==(kind,dst)
                    assert row[3]==abs(data[src][1]-data[dst][1])+(25 if kind=="train" else 10)
                    checked+=1
            assert checked==count
        assert quote42("train","center","pavlovsk",600)==(2,42,150)
        assert quote42("train","center","pavlovsk",63)==(59,99,150)
        assert quote42("bus","suburbs","gadukino",245)==(60,100,40)
        assert quote42("bus","suburbs","gadukino",244)==(61,101,40)
        node41=bus41
        clock=244
        assert "desk42" not in choices41()
        clock=245
        assert "desk42" in choices41()
        clock=540
        bus_until42=1
        assert "desk42" in choices41() and "trip42_community" not in choices41()
        node41=("train","center_tickets")
        money=149
        go41(node41,"trip42_pavlovsk")
        assert money==149 and clock==540 and node41==("train","center_tickets")
        money=10000
        node41=("city_residential","")
        renpy.restart_interaction()

    def alight42qa():
        assert pending41 in ("Продолжить","Завершить поездку","Выйти из поезда","Выйти на остановке")
        go41(node41,"continue")
        if pending41:
            assert pending41=="Продолжить" and note41==end42
            go41(node41,"continue")
        renpy.restart_interaction()
