testcase wellness:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ assert years>=18 and not forecast25() and drive25==50
    click "На пары"
    $ assert class_day==1 and week_home["class"]==1 and clock==720
    click "В коридор"
    screenshot "hall25"
    click "›"
    screenshot "hall_more25"
    $ money=5000
    click "Организм"
    click "Быт"
    click "В туалет"
    $ assert bladder25==gut25==0 and clock==725
    click "Почистить зубы"
    $ assert gl_teeth==breath25==100
    screenshot "daily25"
    click "Здоровье"
    $ infection25=True
    click "Анализ на ИППП"
    $ assert detected25 and money==4650
    screenshot "clinic25"
    click "Лечение в клинике"
    $ assert not infection25 and not detected25
    click "18+"
    screenshot "private25"
    $ verifywell25()
    screenshot "wellness_complete"

init python:
    def verifywell25():
        global today11,mindpage,partner11,day,pending25,cycle12,alcohol10,stock25,policy25,illness25,homeroom,bladder25,feet25,fatigue12,immunity25,exposure25
        for i in range(len(people11)):
            if kin11(i):
                assert dateblock11(i) and not eligible25(i) and i not in candidates25()
                assert [r[0] for r in socialrows(i)]==["family"]
        rel11[-1]=15
        kin_pad()
        assert rel11[-1]==15
        homeroom="mine"
        immunity25=15
        exposure25=90
        act("sleep")
        assert illness25==2 and blocked25("class18") and blocked25("work")
        act("sleep")
        assert absences25[0]==1 and not week_home["skip"]
        illness25=0
        bladder25=99
        assert blocked25("run")
        care25("w25wc")
        feet25=fatigue12=90
        welltick25("run",60)
        assert sprain25 and blocked25("run")
        today11=partner11=1
        policy25=1
        for n in range(3):
            care25("w25pill")
            assert streak25==n+1 and lockcare25("w25pill")
            if n<2: day+=1
        assert not planok25()
        day+=2
        wellnight25()
        assert not streak25 and planok25()
        policy25=0
        used10["date10"]=1
        mindpage=2
        assert safe25()
        decide10("limits20")
        assert not safe25()
        alcohol10=10
        decide10("yes10")
        assert open_date20() and stock25==3
        alcohol10=0
        stock25=0
        assert safe25()
        stock25=3
        decide10("yes10")
        assert stock25==2 and not pending25 and not open_date20()
        used10.clear()
        used10["date10"]=1
        decide10("limits20")
        bodyact("plan")
        assert plan12
        decide10("yes10")
        assert pending25 and not plan12 and not expecting12 and lockcare25("w25test")
        pending25=(day,1,True)
        cycle12=phases12[0]
        day+=1
        transition12()
        assert cycle12==phases12[0]
        day+=6
        care25("w25test")
        assert expecting12==8 and co12==1 and not pending25
