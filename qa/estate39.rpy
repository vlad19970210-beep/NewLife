testcase estate39qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ acquire39qa()
    click "Карьера и банк"
    click "За городом"
    click "На участок"
    $ assert place==site39() and len(places)==len(descriptions)==len(districts)
    click "Стройка"
    $ build39qa()
    click "Комнаты"
    screenshot "rooms39"
    $ finish39qa()
    click "Отдых"
    click "Сауна · 60 мин"
    $ sauna39qa()
    click "Плавание · 60 мин"
    $ pool39qa()
    click "Объекты"
    click "Переезд"
    screenshot "estate_complete"

init python:
    def acquire39qa():
        global bank26,money,hidden13,place
        hidden13=False
        money=3000000
        bank26=149999
        assert move_lock25(4) and move_lock25(5)
        purchase_home26(4)
        assert not deeds26
        bank26=12000000
        purchase_home26(4)
        purchase_home26(5)
        assert set(deeds26)=={4,5} and not first_flat39()
        assert not homes35() and home_reason39(5) and not home_reason39(4)
        place="Магазин"
        cash=bank26
        estimate37(4)
        upgrade_cottage39()
        upgrade_cottage39()
        assert improved39 and bank26==cash-200000 and 4 not in estimates37
        estimate37(4)
        value=estimates37[4]
        assert 335000<=value<=385000
        sell37(4,value)
        purchase_home26(4)
        assert price37(4)==value and not investment38(4)
        listing37(4)
        assert not ads37
        place=home25()

    def build39qa():
        global day,clock,place
        day=5
        clock=600
        base=funds26()
        estimate37(5)
        order39(2,0,place)
        assert not queue39 and 5 in estimates37
        order39(0,0,place)
        order39(0,0,place)
        assert queue39[0]==(1,10) and funds26()==base-500000 and clock==605
        assert not sale_ok39(5) and 5 not in estimates37
        place="Магазин"
        order39(0,0,place)
        assert not levels39[0] and funds26()==base-500000
        place=site39()
        day=7
        complete39()
        assert not phone_log36 and left39(10)==3
        day=10
        complete39()
        complete39()
        assert levels39[0]==1 and len(phone_log36)==1 and sms36==0
        for k in (0,1,2): order39(k,levels39[k],place)
        assert queue39[0]==(2,17) and queue39[1]==queue39[2]==(1,12)
        day=12
        complete39()
        assert levels39[:3]==[1,1,1] and not room_ready39(1)
        day=17
        complete39()
        assert levels39[0]==2 and homes35()==[5]
        for k in range(3,13): order39(k,0,place)
        assert len(queue39)==10
        renpy.restart_interaction()

    def finish39qa():
        global day,clock,place,gl_last
        day=19
        complete39()
        assert not queue39 and len(phone_log36)==14 and home_reason39(5)
        place="Магазин"
        clock=1260
        order39(4,1,place)
        assert levels39[4]==1
        clock=600
        for k in range(3,13):
            order39(k,1,place)
            order39(k,1,place)
        order39(3,2,place)
        assert not home_reason39(5) and invested39==8750000 and clock==655
        assert all(not project39(k) for k in range(13))
        move25(5)
        assert home25()==site39()==place and not sale_ok39(5)
        gl_last=stam_limit()
        renpy.restart_interaction()

    def sauna39qa():
        global gl_last,deo30,madeup
        assert sauna_day39==day and clock==775
        gl_last=150
        deo30=now30()+480
        madeup=True
        renpy.restart_interaction()

    def pool39qa():
        assert clock==835 and not madeup and not deo30 and sweat<=14 and gl_last<150
        assert access35()!="Домашний интернет"
