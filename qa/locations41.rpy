testcase locations41qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup41qa()
    click "Карта Москвы"
    click "Санкт-Петербург"
    $ assert choices41()["metro"][4], (node41,clock,choices41())
    click "Станция метро"
    click "Подойти к билетному автомату"
    click "Проездной · 7 дн."
    $ assert until41==8 and money==19750
    click "Доехать · Промышленный район"
    click "Выйти на станции"
    click "Пешком · Промышленный район"
    $ assert node41==ind41 and clock==562
    click "Дом культуры"
    click "Войти в здание"
    click "203 · Курсы массажа"
    click "Оплатить курс"
    click "Занятие по массажу"
    $ assert money==9750 and massage41==1 and clock==687 and "massage" not in choices41()
    click "Вернуться"
    click "Выйти из Дома культуры"
    click "Казино"
    click "Зайти в казино"
    click "Подойти к кассе"
    $ tables41qa()
    screenshot "locations_complete"

init python:
    def setup41qa():
        global day,clock,money,bank26,hidden13,years,node41
        day,clock,money,bank26,hidden13,years=1,540,20000,0,False,18
        for src in stations41:
            node41=("metro",src+"_tickets")
            rows=choices41()
            assert len([k for k in rows if str(k).startswith("ride_")])==4
            for dst in stations41:
                if dst!=src:
                    row=rows["ride_"+dst]
                    assert row[4] and row[1]==("metro",dst) and row[3]==abs(stations41[src][1]-stations41[dst][1])+5
        node41=ind41
        years=17
        assert "casino" not in choices41()
        years=18
        for day,clock,expected in ((6,540,False),(1,539,False),(1,1019,True),(1,1020,False),(1,540,True)):
            assert ("hall" in choices41())==expected
        node41=("city_residential","")
        assert "casino" not in choices41() and "hall" not in choices41()
        renpy.restart_interaction()

    def tables41qa():
        assert node41==("casino","cashier")
        go41(node41,"buy",1001)
        assert not chips41 and money==9750
        go41(node41,"buy",1000)
        assert chips41==1000 and money==8750
        for action in ("continue","foyer","roulette","play","bet","refund","bet","spin_12"):
            go41(node41,action,10)
        assert node41==("casino","roulette_result") and chips41==990 and payout41 in (0,370)
        assert multiplier41(2,0,None)==2 and multiplier41(10,3,None)==3 and multiplier41(11,4,None)==3
        assert multiplier41(12,0,0)==37
        renpy.restart_interaction()
