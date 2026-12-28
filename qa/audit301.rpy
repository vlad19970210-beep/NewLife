testcase coverage:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ audit301()
    click "Инвентарь"
    click "Быт"
    pause 0.3
    screenshot "audit301"

init python:
    def audit301():
        global cycle12,gl_last,dirty30,clock,madeup
        cycle12=2
        clock=620
        gl_last=100
        dirty30=1
        for key in kit30:
            if not stock30(key): change30(key,1)
        for j in wear13[:6]:
            if j>=0: dirt301[j]=501
        madeup=False
        direct={k for k in kit30 if choices30(k)}
        madeup=True
        direct.update(k for k in kit30 if choices30(k))
        assert set(kit30)-direct=={"umbrella","shampoo","travel_mirror","sewing_kit","dish_plates"},set(kit30)-direct
        shower30()
        assert not stock30("shampoo")
        plate30()
        assert dirty30==2 and not stock30("dish_plates")
        dishes30()
        assert not dirty30 and stock30("dish_plates")==2
        use30("sewing_fabric")
        assert not stock30("sewing_fabric") and stock30("sewing_kit")
        madeup=False
        use30("travel_makeup",2)
        assert madeup and stock30("travel_mirror")==1
