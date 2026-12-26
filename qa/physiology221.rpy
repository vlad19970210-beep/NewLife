testcase metabolism:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ verify221()
    click "Организм"
    click "Питание"
    click "Перекус"
    $ assert food==1 and intake12==1 and energy221==2 and clock==490
    screenshot "meals221"
    click "Сон"
    click "Вздремнуть"
    $ assert nap221 and clock==515 and reason221("nap221")
    click "06:00"
    click "К игре"
    $ clock=1410
    click "Лечь спать"
    $ assert day==2 and clock==360 and missed221==90 and slept221==390
    click "Организм"
    click "Сон"
    screenshot "sleep221"
    click "10:00"
    click "К игре"
    click "Сохранить"
    click "Ячейка 2"
    $ missed221=0
    click "Загрузить"
    click "Ячейка 2"
    $ assert missed221==90 and alarm221==10 and len(nights221)==1
    $ testnight221()
    click "Организм"
    click "Цикл"
    click "Тихий отдых дома"
    $ assert comfort221==3 and reason221("comfort221")
    screenshot "cycle221"
    click "Сон"
    click "Раньше"
    pause 0.3
    screenshot "physiology_complete"
    click "Новее"
    click "К игре"
    $ testfood221()

init python:
    def verify221():
        global water,fullness,sweat,foodlow12,thirst12,remainder221
        for seq in ((60,), (5,)*12, (13,24,23)):
            water=fullness=27
            sweat=foodlow12=thirst12=0
            remainder221=[0,0,0]
            for dt in seq: needs221("talk",dt)
            assert (water,fullness,sweat,foodlow12,thirst12)==(19,21,4,31,38)
        water,fullness,sweat,foodlow12,thirst12=80,60,25,0,0

    def testnight221():
        global clock,water,fullness,cycle12,strength12,bodyload,gl_pain
        clock=1200
        water=fullness=80
        strength12=bodyload=60
        meal221("protein221")
        meal221("dinner221")
        assert intake12==2 and protein221==3
        act("sleep")
        assert clock==600 and missed221==0 and muscle12>0 and not protein221
        assert trend12[0][2]==2 and len(nights221)==2
        cycle12=1

    def testfood221():
        global place,clock,money,tab,fullness,water,food
        place,clock,money,tab,fullness,water,food=home25(),720,5000,0,20,80,2
        renpy.store.homeroom="kitchen"
        act("eat")
        assert intake12==1 and food==1 and fullness==67 and clock==750
        place=places[31]
        act("enjoy25")
        assert intake12==1 and clock==750
        clock=780
        act("enjoy25")
        assert intake12==2 and energy221==8 and meals221[0][2]=="Ресторан"
        assert reason221("nap221")=="Только дома"
        place=home25()
        renpy.store.homeroom="bath"
        act("wash")
        assert sweat==0
