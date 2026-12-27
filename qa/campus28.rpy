testcase campus:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    click "Университет"
    click "Поехать в кампус"
    click "Кампус"
    $ assert "go:room" not in cp_options()
    click "Вестибюль общежития"
    $ assert "go:lift" not in cp_options()
    click "Назад"
    click "К занятиям"
    click "Аттестат · средний балл от 70"
    click "Поступить · Педагогика"
    click "Выбрать · Информатика"
    $ day=u_start
    $ clock=750
    click "Кампус"
    screenshot "square"
    click "Столовая"
    click "Катя · поговорить"
    $ previous28=funds26()
    click "Голубцы"
    $ assert funds26()==previous28-210 and clock==777 and cp_friends["Катя"]==1
    screenshot "cafe"
    click "Назад"
    click "Библиотека"
    $ cp_act("lib0")
    $ assert u_library[0]>0
    $ cp_act("loan:Естествознание")
    $ assert cp_due==day+14 and 400<=cp_pages<=600
    $ clock=900
    $ cp_act("talk:Кендра")
    $ assert cp_friends["Кендра"]==1
    screenshot "library"
    click "Назад"
    click "Магазин у кампуса"
    click "Вода × 1"
    $ assert "buy:Вода" not in cp_options()
    click "Назад"
    click "Комната с Викой"
    click "Вика · поговорить"
    click "Вместе за учебники"
    $ assert cp_friends["Вика"]==3
    screenshot "dorm"
    click "Спать до 08:00"
    $ assert day==u_start+1 and clock==480 and place=="Кампус"
    $ verify_campus28()
    screenshot "campus_complete"

init python:
    def verify_campus28():
        global day,clock
        cp_act("read")
        assert cp_pages<=530
        cp_act("go:hall")
        cp_act("go:square")
        day=cp_due
        assert cp_debt()==0
        day+=1
        cp_act("go:library")
        cp_act("return")
        day+=1
        assert cp_debt()==50 and not cp_book
        before=funds26()
        cp_act("fine")
        cp_act("fine")
        assert funds26()==before-50 and cp_debt()==0
        cp_act("go:square")
        cp_act("go:lobby")
        cp_act("go:lift")
        cp_act("go:hall")
        cp_act("go:lounge")
        before=funds26()
        cp_act("snack")
        assert funds26()==before-80
        cp_act("go:hall")
        cp_act("go:square")
        day=6
        clock=480
        assert not cp_open("library",clock) and cp_open("library",540) and not cp_open("cafe",720)
        clock=1430
        cp_act("go:room")
        cp_act("go:hall")
        cp_act("go:square")
        assert cp_room=="square" and clock<1440
