testcase jobs:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    click "Университет"
    click "Поехать в кампус"
    click "К игре"
    click "Карьера и банк"
    click "Вакансии"
    screenshot "vacancies"
    click "Поехать · Кафе"
    click "Устроиться"
    $ before29=money
    click "Начать смену"
    $ assert money==before29+70
    screenshot "dishes"
    click "Полы в закусочной"
    $ assert lock29("city_diner_floor_washer")
    click "Текстильная фабрика"
    pause 0.3
    $ assert renpy.get_screen_variable("chosen29",screen="economy26")=="pav_factory"
    screenshot "factory"
    click "Поехать · Бизнес-центр"
    $ assert place=="Бизнес-центр"
    $ place="Кафе"
    $ clock=700
    $ test_jobs29()
    click "Курсы секретарей"
    pause 0.3
    $ assert renpy.get_screen_variable("chosen29",screen="economy26")=="course"
    screenshot "jobs_complete"

init python:
    def test_jobs29():
        global day,clock,money,place,bank26
        dishes="city_diner_dishwasher"
        floors="city_diner_floor_washer"
        factory="pav_factory"
        cafe="city_cafe_waitress"
        station="pav_train_cleaner"
        before=money
        job_action29(dishes)
        assert money==before
        for d in (2,3):
            day,clock=d,460
            job_action29(dishes)
        job_action29(floors)
        assert floors in hired29
        clock=600
        assert lock29(floors)
        clock=540
        job_action29(floors)
        assert money==before+210
        place="Бизнес-центр"
        clock=430
        job_action29(factory)
        assert apply_lock26(0)
        job_action29(factory)
        assert wages29[factory]==1200
        for d in range(4,9):
            day=d
            morning29()
            morning29()
        assert misses29[factory]==2
        day=9
        morning29()
        assert factory not in hired29 and not wages29.get(factory)
        place="Кафе"
        clock=660
        job_action29(cafe)
        before=money
        job_action29(cafe)
        assert 90<=money-before<=510 and wages29[cafe]==600
        day=19
        assert u_date().day==25
        before=bank26
        morning29()
        morning29()
        assert bank26==before+600
        leave29(cafe)
        assert bank26==before+600
        place="ВДНХ"
        clock=500
        before=money
        job_action29(station)
        for i in [1,1,0]: job_action29(station,i)
        assert money==before
        job_action29(station,2)
        job_action29(station,2)
        assert money==before+250
        place="Коворкинг"
        money=15000
        train29()
        assert money==0
        for d in range(20,30):
            day,clock=d,600
            train29()
            train29()
        assert course29==10
        day+=1
        train29()
        assert course29==11
        place="Кафе"
        job_action29("city_diner_secretary")
        assert "city_diner_secretary" in hired29
        assert lock29(dishes)
        place="Бизнес-центр"
        a,b="city_office_cleaner","city_office_toilet_cleaner"
        job_action29(a)
        for i in range(8):
            day+=1
            clock=500
            assert lock29(b)
            job_action29(a)
        assert not lock29(b)
        job_action29(b)
        job_action29(b)
        assert count29[b]==1
        leave29("city_diner_secretary")
        for key in ("pav_clinic_cleaner","pav_barbershop_cleaner","pav_tour_guide"):
            day=1
            place=j29[key][1]
            clock=j29[key][3]
            before=money
            job_action29(key)
            job_action29(key)
            assert money==before+j29[key][6]
        day=43
        assert not duty29("pav_tour_guide",day)
        place="Бизнес-центр"
        clock=420
        job_action29(factory)
        job_action29(factory)
        day+=1
        clock=420
        job_action29(factory)
        before=bank26
        leave29(factory)
        assert bank26==before+1200 and not contract29()
