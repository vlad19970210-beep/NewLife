testcase pavlovsk43qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup43qa()
    click "Карта Москвы"
    click "Санкт-Петербург"
    click "Кабинет начальника станции"
    click "Зайти в кабинет"
    click "Устроиться уборщицей"
    click "Вернуться в зал вокзала"
    click "Работать"
    click "Мыть пол в зале ожидания"
    click "Продолжить"
    click "Убраться в мужском туалете"
    click "Выйти из туалета"
    click "Убраться в женском туалете"
    click "Выйти из туалета"
    $ assert clock==679 and money==5000
    click "Вернуться в зал вокзала"
    $ assert clock==684 and money==5250 and count29[station43]==1 and "p43_work" not in choices41()
    click "Рынок Павловска"
    click "Привокзальный рынок"
    click "Продать гобелен"
    $ assert "1000 ₽" in note41 and "$func(" not in note41 and buyer32==1 and clock==703 and tapestries32==2
    screenshot "tapestry_price43"
    click "Уйти"
    click "Продать гобелен"
    click "Продать все гобелены"
    click "Уйти"
    $ assert buyer32==2 and tapestries32==0 and money==7250 and clock==723
    click "Покинуть рынок"
    click "Идти к отелю"
    click "Объявление о вакансии"
    click "Подойти к стойке регистрации"
    click "Спросить про работу горничной"
    click "Отойти от стойки"
    click "Стойка регистрации"
    click "Снять номер"
    $ book43qa()
    click "Оплатить"
    $ assert money==5750 and hotel_step36==2 and checkout43==day+1
    click "Идти в свою комнату"
    click "Выпить кофе"
    click "Заказать обслуживание"
    $ assert money==5650 and clock==767
    screenshot "room43"
    click "Лечь спать"
    $ assert day==2 and clock==480 and occupied43() and node41==("HotelRoom","better")
    click "Выйти в холл гостиницы"
    $ limits43qa()
    screenshot "pavlovsk_complete"

init python:
    def setup43qa():
        global day,clock,money,bank26,node41,hidden13,tapestries32,years
        day,clock,money,bank26,hidden13,tapestries32,years=1,540,5000,0,False,2,18
        node41=manager43
        for clock,opened in ((479,False),(480,True),(1019,True),(1020,False)):
            assert ("p43_office" in choices41())==opened
        node41=fair43
        for clock,opened in ((479,False),(480,True),(1139,True),(1140,False)):
            assert ("p43_wander" in choices41())==opened
        node41=hall42
        clock=540
        renpy.restart_interaction()

    def book43qa():
        assert phase43=="select"
        go41(node41,"p43_normal",100)
        assert not choices41()["p43_paid"][4]
        go41(node41,"p43_paid")
        assert money==7250 and not occupied43()
        go41(node41,"p43_decline")
        go41(node41,"p43_desk")
        go41(node41,"p43_select")
        go41(node41,"p43_better",1)
        assert quote43==("better",1) and choices41()["p43_paid"][3]==1500
        renpy.restart_interaction()

    def limits43qa():
        global clock,node41,money,GermanQW
        clock=719
        assert occupied43()
        clock=720
        assert not occupied43() and "p43_room" not in choices41()
        node41=walk43
        for i in range(20):
            visit43(i)
            assert note41 and choices41()
        for i in stock43:
            node41=walk43
            visit43(i)
            before=money
            go41(node41,"p43_buy")
            assert money==before-stock43[i][2] and node41==fair43
        assert goods43["vitamins"]==20 and goods43["equipped_condoms"]==5
        node41=walk43
        visit43(3)
        go41(node41,"p43_book_science")
        assert goods43["science_books"]==1 and found43[3]
        node41=lobby43
        clock=720
        assert "p43_admin" not in choices41()
        GermanQW=1
        for action in ("admin","interview","accept","hotel"):
            go41(node41,"p43_"+action)
        assert clock==736 and maid36 in hired29
        clock=900
        go41(node41,"p43_wait")
        assert clock==960
        go41(node41,"p43_maid")
        assert clock>=1140 and wages29[maid36]==375
        go41(node41,"p43_salary")
        before=money
        go41(node41,"p43_collect")
        go41(node41,"p43_collect")
        assert money==before+375 and maid36 not in wages29
        renpy.restart_interaction()
