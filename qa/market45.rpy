testcase market45qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup45qa()
    click "Карта Москвы"
    click "Санкт-Петербург"
    click "Прачечная самообслуживания"
    $ assert clock==543 and choices41()["p45_wash"][3]==120
    click "Постирать всю одежду"
    $ assert clock==553 and money==880 and not dirt301
    $ go41(node41,"p45_wash")
    $ assert clock==553 and money==880
    click "Продолжить"
    click "Уйти из прачечной"
    click "Городской рынок"
    $ assert clock==568 and node41==city_stall45
    click "Осмотреть товары"
    $ assert len(catalog44())==8 and list(catalog44())[4]=="razor"
    $ soap_before45=stock30("dish_soap")
    click "+1"
    $ assert total44()==225
    click "Оплатить"
    $ assert money==655 and stock30("dish_soap")==soap_before45+10
    click "Перестать осматривать товары"
    $ assert clock==573 and not basket44
    click "Подойти к лотку с книгами"
    click "Купить · Фэнтези"
    $ assert goods43["fantasy_books"]==1 and money==305 and clock==603
    click "Уйти от лотка"
    click "Уйти с рынка"
    $ assert node41==home_street44 and clock==613
    $ pav45qa()
    click "Старая прачечная"
    $ assert node41==("pav_laundromat","") and clock==1320
    click "Постирать всю одежду"
    click "Продолжить"
    click "Уйти из прачечной"
    $ assert node41==flats42 and clock==1330 and funds26()==0 and not dirt301
    $ blades45qa()
    screenshot "market_complete"

init python:
    def setup45qa():
        global day,clock,money,bank26,node41,hidden13
        node41=home_street44
        hidden13=True
        for day in range(1,8):
            for clock in (479,480,899,900,1319,1320):
                rows=choices41()
                assert ("p45_market" in rows)==(day!=1 and 480<=clock<900)
                assert ("p45_enter" in rows)==(480<=clock<1320)
        day,clock,money,bank26=2,540,1000,0
        dirt301.clear()
        dirt301.update({10001:479,10002:480,10003:1050})
        renpy.restart_interaction()

    def pav45qa():
        global node41,clock,money,bank26
        node41=flats42
        clock,money,bank26=720,80,29
        dirt301.clear()
        dirt301[10002]=480
        go41(node41,"p45_enter")
        assert "110" in note41 and "p45_wash" not in choices41()
        go41(node41,"p45_wash")
        assert clock==721 and funds26()==109 and dirty_count301()==1
        go41(node41,"p45_exit")
        bank26=30
        clock=1319
        renpy.restart_interaction()

    def blades45qa():
        global place,node41,money,clock,shaved_at45
        place=home25()
        money=100
        node41=wares45
        adjust44("razor",1)
        buy44(100)
        assert not money and stock30("razor")==10
        node41=flats42
        use30("razor","enable")
        before=clock
        cost=blades45()
        use30("razor","legs")
        use30("razor","legs")
        assert clock==before+5 and stock30("razor")==10-cost and leg_length45()==0
        assert not any(opt[3]=="legs" for opt in choices30("razor"))
        if profile_traits.get("body_hair_growth_rate",0)==0:
            shaved_at45=now30()-99*60
            assert leg_length45()==3
            shaved_at45-=60
            assert leg_length45()==4 and blades45()==1
        use30("razor","off")
        assert shave_menu45==0
