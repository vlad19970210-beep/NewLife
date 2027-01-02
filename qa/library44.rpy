testcase library44qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup44qa()
    click "Карта Москвы"
    click "Санкт-Петербург"
    click "Городской парк"
    click "Центр города"
    click "Российская национальная библиотека"
    click "Читать книгу"
    click "Читать · Естествознание"
    click "Вернуть книгу на место"
    click "Назад"
    click "Взять книгу на дом"
    click "Взять · Фэнтези"
    $ assert clock==656 and cp_book=="Фэнтези" and cp_due==15 and 400<=cp_pages<=600
    click "Уйти из библиотеки"
    click "Киоск"
    click "Купить товары"
    click "+1"
    $ assert total44()==115
    click "Отменить"
    click "Далее"
    click "Назад"
    $ assert not basket44
    $ adjust44("mag_fashion",10)
    $ renpy.restart_interaction()
    click "Оплатить"
    $ assert stock30("mag_fashion")==1 and money==4850 and not basket44
    click "Закрыть корзину"
    click "Уйти от киоска"
    $ assert node41==("city_center","") and clock==663
    $ pharmacy44qa()
    click "Аптека Павловска"
    click "Купить товары"
    $ adjust44("vitamins",1)
    $ renpy.restart_interaction()
    click "Далее"
    $ adjust44("lipbalm",1)
    $ renpy.restart_interaction()
    screenshot "chemist44"
    click "Оплатить"
    $ assert have44("vitamins")==50 and have44("lipbalm")==30 and money==4593
    click "Закрыть корзину"
    click "Уйти из аптеки"
    click "К игре"
    click "Инвентарь"
    click "Покупки"
    click "Принять витамины"
    click "Нанести бальзам"
    $ assert have44("vitamins")==49 and have44("lipbalm")==29 and not can_vitamin44()
    click "Инвентарь"
    click "Книги"
    click "Свои книги"
    $ assert len(pages44)==4 and "fantasy" not in pages44
    click "Читать · 60 мин"
    $ assert pages44["adventure"]<length44["adventure"]
    $ loans44qa()
    screenshot "library_complete"
    $ migration44qa()

init python:
    def setup44qa():
        global day,clock,money,bank26,node41,hidden13,place
        # Grok Waves 1–3. Check actual files inside the distributed Windows build.
        assert len(raw15)>=218
        for idx in range(170,218):
            assert V18_ITEMS[idx]["slot"]==order15[raw15[idx][1]], idx
            assert V18_ITEMS[idx]["code"]=="i%d"%idx and idx in MV3_THUMB, idx
            assert renpy.loadable(MV3_DIR+"items/i%03d.webp"%idx), idx
        place=home25()
        day,clock,money,bank26,hidden13=1,540,5000,0,False
        for branch,(site,entry,n,out,end) in branches44.items():
            node41=site
            for clock,expected in ((479,False),(480,True),(end-1,True),(end,branch=="uni_library")):
                assert ("p44_enter" in choices41())==expected
        day=6
        for clock,expected in ((539,False),(540,True),(1380,False)):
            assert ("p44_enter" in choices41())==expected
        day=1
        node41=("pav_commercial","")
        for clock,expected in ((479,False),(480,True),(1259,True),(1260,False)):
            assert ("p44_retail_pav" in choices41())==expected
        node41=("city_residential","")
        clock=540
        renpy.restart_interaction()

    def pharmacy44qa():
        global node41,money
        node41=("pav_pharmacy","cart")
        assert len(catalog44())==17
        adjust44("breast_pump",10)
        assert total44()==2500
        adjust44("breast_pump",-10)
        adjust44("vitamins",10)
        money=1299
        buy44(1300)
        assert total44()==1300 and money==1299 and not have44("vitamins")
        money=4850
        adjust44("vitamins",-10)
        goods43["vitamins"]=20
        for genre in genres44: goods43[genre+"_books"]=1
        node41=("pav_commercial","")
        renpy.restart_interaction()

    def loans44qa():
        global node41,day,clock,sight38,referral38
        before=money
        day=cp_due
        assert cp_debt()==0
        day+=2
        node41=("pav_library","loan")
        go41(node41,"p44_return")
        assert not cp_book and cp_debt()==100
        go41(node41,"p44_fine")
        go41(node41,"p44_fine")
        assert not cp_debt() and money==before-100
        open_books44()
        assert "fantasy" in pages44
        sight38=500
        previous=(clock,pages44["fantasy"])
        read_owned44("fantasy")
        assert referral38==1 and (clock,pages44["fantasy"])==previous
        sight38,referral38=501,2
        pages44["fantasy"]=1
        finished=finished37
        read_owned44("fantasy")
        read_owned44("fantasy")
        assert finished37==finished+1 and not pages44["fantasy"]
        renpy.restart_interaction()

    def migration44qa():
        global inclinations, wardrobe9
        # Last step in this disposable game. Exercise the actual after_load routine twice.
        for count, pair, expected in (
            (8, (6,7), (6,7)), (10, (8,9), (6,7)),
            (10, (6,7), (-1,-1)), (8, (8,9), (-1,-1)),
            (8, (-2,99), (-1,-1)), (10, (0,5), (0,5)),
        ):
            inclinations = [0]*count
            wardrobe9 = list(pair)
            for attempt in range(2):
                migrate171()
                assert len(inclinations)==8
                assert tuple(wardrobe9)==expected, (count,pair,attempt,wardrobe9)
