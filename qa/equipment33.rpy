testcase equipment33qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup_equipment33()
    click "Инвентарь"
    click "Техника и спорт"
    click "Солитёр"
    $ assert clock==500
    click "Подключить кабельное ТВ"
    $ assert clock==515 and cable33 and bank26==900
    click "Смотреть телевизор"
    $ assert clock==575 and "Кабельные каналы" in receipt30
    screenshot "television33"
    $ test_billing33()
    $ test_locations33()
    click "Фотомаршрут"
    click "Сделать снимок"
    $ assert len(photos33)==5 and clock==660
    screenshot "portfolio33"
    $ test_fitness33()
    click "Тренировки"
    screenshot "equipment_complete"

init python:
    def setup_equipment33():
        global bank26
        bank26=900
        assert clock==480 and not cable33 and not photos33
        assert block33("cards") and block33("photo")
        for k in devices33+sports33:
            if k!="plasma_tv" and not stock30(k): assert change30(k,1)
        assert block33("connect") and not block33("tv")
        assert change30("plasma_tv",1)

    def test_billing33():
        global day,bank26
        media_action33("connect")
        assert clock==575
        start=day
        while u_date().day!=25: day+=1
        bill33()
        bill33()
        assert bank26==600 and cable33
        day+=1
        bill33()
        assert bank26==600
        bank26=299
        media_action33("cancel")
        assert cable33 and bank26==299 and clock==575
        while u_date().day!=25: day+=1
        bill33()
        assert cable33 and bank26==299 and "отклонён" in cable_note33
        day=start

    def test_locations33():
        global place
        for location,subject,n in spots33[:-1]:
            place=location
            before=clock
            assert choices30("tech_camera") and not choices30("tech_computer")
            use30("tech_camera")
            media_action33("photo")
            assert photos33[place]==day and clock==before+n
        place=spots33[-1][0]
        renpy.restart_interaction()

    def test_fitness33():
        global gl_last,gl_will,gl_will_count,clock,place
        place=home25()
        global use13,hidden13,fullness,water
        use13=True
        hidden13=False
        wear13[1],wear13[2],wear13[3],wear13[5],wear13[8]=152,153,-1,-1,-1
        for attr34 in ("vital","agil","stren"): set_base(attr34,5)
        water=fullness=90
        gl_last=14
        exercise33("book_yoga",1)
        assert clock==660 and not exercise_options33("hula_hoop")
        gl_last=91
        assert exercise_options33("skipping_rope")==[1,2,3]
        gl_last=92
        exercise33("skipping_rope",4)
        assert gl_last==0 and clock==680
        gl_last=180
        gl_will=0
        gl_will_count=0
        exercise33("book_yoga",3)
        use30("book_yoga")
        assert yoga_blocks33==4 and gl_will_count==1 and 4<=gl_will<=8
        previous=gl_will
        exercise33("book_yoga",1)
        assert gl_will_count==1 and gl_will==previous and clock==705
        gl_last=120
        clock=1435
        use30("hula_hoop")
        assert gl_last==120 and clock==1435
        clock=705
        renpy.restart_interaction()
