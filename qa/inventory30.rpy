testcase inventory:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ migration60qa()
    screenshot "hud30"
    click "Инвентарь"
    click "В магазин"
    screenshot "shop30"
    $ assert place=="Магазин" and open30()
    $ start_food30=food
    $ start_cash30=funds26()
    click "+"
    click "+"
    $ assert total30()==160
    click "Корзина"
    screenshot "cart30"
    click "Оплатить"
    $ assert food==start_food30+2 and funds26()==start_cash30-160
    click "Уход"
    screenshot "beauty30"
    click "К игре"
    click "Инвентарь"
    $ check_shop30()
    click "К игре"
    click "Инвентарь"
    pause 0.3
    screenshot "inventory_complete"

init python:
    def check_shop30():
        global money,bank26,place,clock,gl_last,water
        assert len(kit30)==42
        money,bank26=100,100
        adjust30("hardware",5,1)
        adjust30("market",6,1)
        assert total30()==1000
        pay30()
        assert stock30("umbrella")==0 and funds26()==200
        cart30.clear()
        adjust30("food",3,1)
        adjust30("food",3,1)
        adjust30("food",0,1)
        pay30()
        pay30()
        assert money==0 and bank26==20 and cp_stock["Вода"]==1
        use30("food_water")
        assert cp_stock["Вода"]==0
        clock=1260
        adjust30("food",0,1)
        assert not cart30
        clock=540
        money=300000
        for s,rows in shelves30.items():
            for i,r in enumerate(rows): adjust30(s,i,1)
        pay30()
        assert all(stock30(k)>0 for k in kit30)
        assert stock30("cosmetics")==75 and stock30("dish_soap")==40
        assert cp_stock["Прокладки"]==30
        assert not choices30("tech_tv")
        place=home25()
        use30("food_basic")
        assert dirty30==1
        use30("tech_dishwasher")
        assert not dirty30 and stock30("dish_soap")==39
        use30("moisturiser")
        use30("moisturiser")
        assert stock30("moisturiser")==29
        use30("refill_bottle","fill")
        for i in range(5): use30("refill_bottle","sip")
        assert bottle30==0 and stock30("refill_bottle")==1
        use30("mag_computer")
        assert not stock30("mag_computer")
        use30("cosmetics",6)
        assert madeup and stock30("cosmetics")==72
        use30("makeup_wipes")
        assert not madeup
        use30("deodorant")
        assert deo30>now30()
        shower30()
        assert not deo30 and cp_stock["Шампунь"]==29
        global use13,hidden13,fullness
        use13=True
        hidden13=False
        wear13[1],wear13[2],wear13[3],wear13[5],wear13[8]=152,153,-1,-1,-1
        for attr34 in ("vital","agil","stren"): set_base(attr34,5)
        water=fullness=90
        gl_last=100
        use30("skipping_rope")
        assert gl_last==77
        use30("tech_game_ds")
        assert stock30("tech_game_ds")==1
        clock=1439
        assert not choices30("food_water")
        clock=770
        use30("cosmetics",2)
        assert madeup
        rain_test30()
        place="Магазин"
        clock=720
        assert open30()

    def rain_test30():
        global day
        old_day=day
        day=3
        assert "дождь" in home_weather_line()
        rain30()
        assert madeup
        change30("umbrella",-1)
        rain30()
        assert not madeup
        day=old_day

    def migration60qa():
        global inclinations, wardrobe9, past9, log9, initial_wear171, preview15, filter15, persona, wish18, recent18
        saved=(inclinations, wardrobe9, past9, log9, initial_wear171, preview15, filter15, persona, wish18, recent18)
        try:
            initial_wear171=tuple(wear13)
            for size, outfit9, expected in ((8,[6,7],[6,7]),(10,[8,9],[6,7]),(10,[6,7],[-1,-1]),(8,[8,9],[-1,-1])):
                inclinations=list(range(size))
                past9=[tuple(inclinations)]
                log9=[]
                wardrobe9=outfit9[:]
                wish18=recent18=filter15=-1
                persona=0
                migrate171()
                first=(list(inclinations),list(wardrobe9),list(past9))
                assert wardrobe9==expected
                assert inclinations==(list(range(6))+[8,9] if size==10 else list(range(8)))
                migrate171()
                assert (inclinations,wardrobe9,past9)==first
        finally:
            inclinations, wardrobe9, past9, log9, initial_wear171, preview15, filter15, persona, wish18, recent18=saved
