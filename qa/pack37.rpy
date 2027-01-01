testcase pack37qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ fixture37()
    click "Карьера и банк"
    click "Недвижимость"
    click "Разместить объявление"
    $ assert ads37[1]==1 and clock==540 and electric35==8
    click "Дождаться откликов"
    $ assert clock==600 and ads37[1]>=2
    click "Проверить отклики"
    $ assert 16000<=quotes37[1]<=19000
    screenshot "property37"
    $ tenant_test37()
    click "Вакансии"
    click "Доставка почты"
    click "Записаться на пробную смену"
    click "Пробная доставка до 14:55"
    $ assert stage37==3 and clock==895
    click "Принять предложение"
    click "Взять отгул"
    $ mail_test37()
    screenshot "postal37"
    click "К игре"
    click "Инвентарь"
    click "Книги"
    click "В библиотеку"
    click "Взять · Естествознание"
    $ assert 400<=cp_pages<=600 and cp_due==day+14
    $ home_test37()
    click "Читать час"
    $ assert cp_pages<total37 and clock==600
    $ finish_test37()
    screenshot "pack_complete"

init python:
    def fixture37():
        global bank26,money,hidden13
        hidden13=False
        money=90000
        bank26=44999
        change30("tech_computer",1)
        purchase_home26(1)
        assert not deeds26 and money==90000 and clock==480
        bank26=45000
        purchase_home26(1)
        assert deeds26==[1] and housing_stage28==4 and bank26==1500 and clock==510

    def tenant_test37():
        global day,clock,place
        amount=quotes37[1]
        cash=money
        sign37(1,amount)
        sign37(1,amount)
        assert money==cash+amount and move_lock25(1) and 1 not in homes35()
        estimate37(1)
        assert not estimates37 and not ads37
        day=tenants37[1]
        morning37()
        assert 1 in homes35() and not tenants37
        estimate37(1)
        value=estimates37[1]
        assert 40500<=value<=49500
        sell37(1,value)
        sell37(1,value)
        assert bank26==1500+value*95//100 and not deeds26 and price37(1)==value
        place="ВДНХ"
        day+=(5-u_weekday())%7
        clock=660
        renpy.restart_interaction()

    def mail_test37():
        global day,clock,place
        assert pause37==day+7
        day+=8
        mail_morning37()
        assert not pause37 and not strikes37
        day+=6
        clock=719
        cash=money
        postal_do37("work")
        postal_do37("work")
        assert money==cash+450 and clock in (840,870,900)
        for i in range(4):
            day+=8 if i==0 else 7
            morning29()
            morning29()
        assert stage37==-1 and postal37 not in hired29 and strikes37==4
        place="Кампус"
        clock=600
        renpy.restart_interaction()

    def home_test37():
        global place,clock
        place=home25()
        clock=540
        renpy.restart_interaction()

    def finish_test37():
        global day,place
        for i in range(10): read37()
        assert not cp_pages and finished37==1
        day=cp_due+2
        place="Кампус"
        assert cp_debt()==100
        library_act37("return")
        assert not cp_book and cp_debt()==100
        cash=funds26()
        library_act37("fine")
        assert cp_debt()==0 and funds26()==cash-100
        renpy.restart_interaction()
