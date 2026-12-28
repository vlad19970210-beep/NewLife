testcase meals31qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    click "Инвентарь"
    click "Кухня"
    screenshot "fridge31"
    $ assert food==5 and stock30("dish_plates")==1
    click "Оставить на потом · обычная"
    $ assert food==4 and not stock30("dish_plates") and not dirty30 and clock==505
    $ kitchen_act31("home","later0")
    $ assert food==4 and not intake12
    click "Съесть · обычная порция"
    $ assert food==4 and dirty30==1 and clock==520 and intake12==1
    click "Вымыть посуду"
    $ assert not dirty30 and stock30("dish_plates")==1 and stock30("dish_soap")==9
    click "Приготовить и съесть · большая"
    $ assert clock==573 and intake12==2 and balance31>=22
    click "Питание за день"
    pause 0.3
    screenshot "diary31"
    click "Назад"
    $ act("sleep")
    $ assert day==2 and mass12==.025 and trend12[0][2]==2 and trend12[0][5]==weight12()
    $ settle_food31(0)
    $ assert mass12==.025 and not eaten31
    $ check_meals31()
    click "Инвентарь"
    click "Кухня"
    screenshot "meals_complete"

init python:
    def check_meals31():
        global place,clock,cp_room,u_term,u_status,fullness,water,balance31,buffer31,day
        place="Кампус"
        cp_room="kitchen"
        u_term=1
        u_status="active"
        fullness=10
        kitchen_act31("dorm","now0")
        assert food==2 and dirty30==1 and clock==510 and intake12==1
        assert balance31==4
        kitchen_act31("dorm","later2")
        assert warm31["dorm"]==2 and food==1 and trash31==4
        kitchen_act31("dorm","trash")
        assert not trash31
        place=home25()
        kitchen_act31("home","serve")
        assert warm31["dorm"]==2 and intake12==1
        change30("food_diet",1)
        kitchen_act31("home","diet")
        assert intake12==2 and balance31==5 and not stock30("food_diet")
        kitchen_act31("home","pack")
        assert stock30("food_sandwich")==1 and food==0
        use30("food_sandwich")
        assert intake12==3 and not stock30("food_sandwich")
        clock=1438
        assert not recipes31("home")
        clock=660
        buffer31=rating("vital")
        balance31=20+buffer31//10
        day+=1
        settle_food31(.025)
        assert mass12==.025
        balance31=-(6+buffer31//10)
        day+=1
        settle_food31(.025)
        assert mass12==0
        balance31=4
        fullness=0
        food_tick31("wait",60)
        assert fullness>0 and balance31<4
        change30("food_basic",2)
        dishes30()
