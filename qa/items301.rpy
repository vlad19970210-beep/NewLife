testcase items301qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ change30("tampons",2)
    $ change30("sanitary_pads",2)
    $ assert not choices30("tampons")
    $ cycle12=2
    $ change30("tech_washing_machine",1)
    $ change30("laundry_soap",2)
    $ dirt301[wear13[4]]=480
    $ start301=clock
    click "Инвентарь"
    click "Быт"
    pause 0.2
    screenshot "choosing301"
    click "Прокладка · 2 мин"
    $ assert stock30("sanitary_pads")==1 and active301()=="sanitary_pads" and clock==start301+2
    $ use30("tampons")
    $ assert stock30("tampons")==2 and not choices30("tampons")
    click "Включить машину"
    $ assert stock30("laundry_soap")==1 and not dirt301
    click "Выбросить использованное средство"
    click "Тампон · 2 мин"
    $ assert clock==start301+9 and cp_stock["Тампоны"]==1
    screenshot "used301"
    click "К игре"
    click "Организм"
    click "Цикл"
    pause 0.2
    screenshot "period301"
    click "К игре"
    $ act("sleep")
    $ assert active301()=="" and cycle12==3 and stock30("tampons")==1
    $ verify_items301()
    click "Инвентарь"
    click "Быт"
    screenshot "items_complete"

init python:
    def verify_items301():
        global place,clock,cp_room,money,bank26,mood,sweat
        saved=wear13[4]
        wear13[4]=-1
        assert reason301("sanitary_pads") and not reason301("tampons")
        wear13[4]=saved
        clock=1438
        use30("tampons")
        assert stock30("tampons")==1
        clock=600
        place="Кампус"
        cp_room="shower"
        cp_act("tampons")
        assert clock==602 and active301()=="tampons" and not stock30("tampons")
        mood,sweat=80,0
        outside301()
        assert mood==80 and not sweat
        cp_act("discard301")
        outside301()
        assert mood==60 and sweat==10
        clean301()
        wear_tick301("wait",60)
        assert dirt301 and not dirty_count301()
        clean301()
        for idx in range(5): dirt301[idx]=480
        cp_room="lift"
        cp_act("go:first")
        cp_act("go:laundry")
        assert cp_room=="laundry" and dorm_time301()==35
        before=clock
        cp_act("wash_all")
        assert not dirt301 and clock==before+35 and stock30("laundry_soap")==1
        place="Магазин"
        dirt301[saved]=479
        assert not wash_plan301("city")
        dirt301[saved]=480
        money,bank26=109,0
        wash301("city")
        assert money==109 and dirty_count301()==1
        bank26=1
        before=clock
        wash301("city")
        wash301("city")
        assert funds26()==0 and not dirt301 and clock==before+13
