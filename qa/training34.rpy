testcase training34qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ verify_home34()
    $ setup34()
    click "Инвентарь"
    click "Техника и спорт"
    click "Тренировки"
    click "5 мин"
    $ assert clock==485 and push_record34>=1
    click "Программы"
    click "№ 2"
    click "10 мин"
    $ assert routines34[1]==(2,1,0,0,0,1)
    screenshot "plan34"
    click "Начать программу"
    $ assert clock==495
    click "Следующее упражнение"
    $ assert clock==500
    click "Следующее упражнение"
    $ assert clock==505
    $ verify_limits34()
    screenshot "training_complete"

init python:
    def verify_home34():
        global dirty30,mood,clock
        change30("tech_dishwasher",1)
        change30("dish_soap",2-stock30("dish_soap"))
        dirty30=3
        plates=stock30("dish_plates")
        use30("tech_dishwasher")
        assert "machine" not in recipes31("home") and dirty30==3 and stock30("dish_soap")==2
        change30("dish_soap",1)
        kitchen_act31("home","machine")
        use30("tech_dishwasher")
        assert clock==480 and not dirty30 and not stock30("dish_soap") and stock30("dish_plates")==plates+3
        change30("dish_soap",2)
        dirty30=2
        mood=60
        use30("dish_soap")
        assert clock==486 and mood==55 and not dirty30 and stock30("dish_soap")==1
        change30("mag_computer",1)
        use30("mag_computer")
        assert clock==516 and 56<=mood<=64 and not stock30("mag_computer")
        clock=480

    def setup34():
        global use13,hidden13,gl_last,water,fullness
        use13=True
        hidden13=False
        gl_last=400
        water=fullness=90
        wear13[1],wear13[2],wear13[3],wear13[5],wear13[8]=152,153,-1,67,112
        assert attire34()==3 and reserve34(0)==18 and reserve34(5)==12
        assert not exercise_options33("book_yoga")
        for k in sports33: change30(k,1)
        assert not ready34()
        name34(1,"  Круг   2  ")
        assert names34[1]=="Круг 2"
        name34(1,"")
        assert names34[1]=="Стандартная 2"
        set_move34(1,1,1)
        set_move34(1,5,1)
        assert not any(routines34[0]) and totals34(routines34[1])==(10,30)

    def verify_limits34():
        global water,fullness,gl_last,clock
        old=push_record34
        water=4
        exercise33("push",1)
        assert clock==505 and push_record34==old
        water=90
        fullness=4
        assert ready34()
        fullness=90
        gl_last=stam_limit()//5-1
        assert ready34()
        gl_last=400
        wear13[1]=-1
        assert ready34()
        wear13[1]=152
        clock=1430
        assert not problem34(single34(0,1)) and problem34(single34(0,2))
        clock=505
        for k,_,_,_ in moves34:
            exercise33(k,1)
        assert clock==535 and push_record34>=old
