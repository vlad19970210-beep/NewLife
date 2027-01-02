testcase arthur46qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup46qa()
    click "Карта Москвы"
    click "Санкт-Петербург"
    click "Городской рынок"
    click "Подойти к автору объявления"
    click "Взять работу"
    click "Вернуться на рынок"
    $ assert clock==500 and job46 in hired29
    click "Разложить товар"
    click "Начать работу"
    $ assert clock==540 and shift46()
    $ serve46qa()
    click "Чем могу помочь?"
    click "Это очень вам идёт"
    $ sales46qa()
    click "Отдать деньги Артуру"
    $ assert money==11000 and count29[job46]==1 and score46==1
    click "Уйти с работы"
    click "Городской рынок"
    click "Посмотреть одежду"
    click "Следующая страница"
    click "Предыдущая страница"
    click "Брючный комплект №01"
    $ assert money==9750 and strength46[1]==123750
    $ back68=clock
    click "Вернуться на рынок"
    $ assert clock==back68+6
    click "Уйти с рынка"
    click "К игре"
    click "Инвентарь"
    click "Одежда"
    $ assert renpy.get_screen("shop30").scope["section30"]=="wardrobe46" and 1 in size46 and worn46==0
    click "Надеть"
    $ assert worn46==1
    screenshot "clothes46"
    click "К игре"
    $ before_hud=(clock,money,tuple(wear13),worn46)
    click "Образ"
    $ assert renpy.get_screen("active_hud") and worn46==1
    screenshot "hud_market"
    click "Закрыть образ"
    $ assert (clock,money,tuple(wear13),worn46)==before_hud
    click "Примерочная"
    click "Платья"
    click "Ещё →"
    click "Ещё →"
    click "Брокатовое мини с корсетом"
    $ assert preview15==217 and not market_preview46() and worn46==1
    click "Отменить"
    $ assert market_preview46() and worn46==1
    click "К игре"
    $ tailor46qa()
    click "Карта Москвы"
    click "Санкт-Петербург"
    click "Ателье Якова"
    click "Назвать своё имя"
    click "Спросить о своей одежде"
    click "Подогнать одежду по фигуре"
    $ assert clock==567 and money==9250 and size46[1]==hips46()
    click "Уйти из ателье"
    click "Прачечная самообслуживания"
    click "Постирать всю одежду"
    $ assert not dirt301
    click "Продолжить"
    click "Уйти из прачечной"
    $ resale46qa()
    click "Городской рынок"
    click "Продать отдельные вещи"
    click "Брючный комплект №01"
    $ assert money==1500 and not size46 and not strength46
    $ limits46qa()
    $ shared_clothes471qa()
    screenshot "arthur_complete"

init python:
    def setup46qa():
        global day,clock,node41,money,bank26
        day,clock,node41,money,bank26=2,480,home_street44,10000,0
        assert len(outfits46)==40 and len(encounters46)==30
        renpy.restart_interaction()

    def serve46qa():
        global buyer46
        buyer46=1
        renpy.restart_interaction()

    def sales46qa():
        global bid46,buyer46
        assert node41==("city_marketwork","price")
        for sale in range(5):
            if sale:
                buyer46=1
                go41(node41,"a46_serve")
                go41(node41,"a46_2")
            bid46=1500
            go41(node41,"a46_price",0)
            if node41[1]=="haggle":
                go41(node41,"a46_next")
                # Force a known till for the settlement test independently of random refusal.
            else:
                assert node41[1]=="answer"
                go41(node41,"a46_next")
        assert gross46==sold46*1200 and money==10000
        while clock<840:
            previous=clock
            go41(node41,"a46_wait")
            assert clock==previous+15
        set_till46qa()
        renpy.restart_interaction()

    def set_till46qa():
        global gross46,sold46
        gross46,sold46=6000,5

    def tailor46qa():
        global clock,node41
        clock,node41=540,home_street44
        size46[1]=hips46()+4
        dirt301[-1]=480
        renpy.restart_interaction()

    def resale46qa():
        global money
        assert strength46[1]<123750 and worn46==1
        dress46(1)
        money=1000
        renpy.restart_interaction()

    def limits46qa():
        global node41,clock,day,score46,money
        assert [resale46(h) for h in (0,1,30,31,45,46,101)]==[0,100,100,300,300,500,500]
        assert resale46(101,True)==750 and resale46(100,True)==500
        assert [quote46(p,1200,r) for p,r in ((1200,9),(1200,10),(1300,10),(1301,10),(1250,9))]==["haggle","sold","haggle","lost","lost"]
        for day in range(8,15):
            node41=city_stall45
            for clock in (480,539,540,841):
                assert ("a46_setup" in choices41())==(day in (9,11,13) and clock<540)
        day,clock,money=9,540,5000
        node41=("city_market","clo")
        go41(node41,"c46_buy1")
        go41(node41,"c46_buy1")
        go41(node41,"c46_buy2")
        assert money==2500
        size46[1]=hips46()+8
        size46[2]=hips46()-9
        node41=("city_market","tailor")
        assert alter46()==[2]
        go41(node41,"c46_all")
        assert money==2000 and size46[1]==hips46()+8 and size46[2]==hips46()
        mark46(1)
        mark46(2)
        node41=city_stall45
        go41(node41,"c46_batch")
        go41(node41,"c46_batch")
        assert money==3500 and not size46
        score46=-10
        node41=("city_marketwork","start")
        clock=840
        go41(node41,"a46_pay")
        go41(node41,"a46_pay")
        assert job46 not in hired29 and count29[job46]==2 and money==3500
        renpy.restart_interaction()

    def shared_clothes471qa():
        global worn46,wear13,hidden13,use13
        hidden13=False
        use13=True
        wear13=list(presets15[4])
        wear13[0]=-1
        wear13[1:4]=[-1,-1,150]
        original=tuple(wear13)
        cash=funds26()
        for i,spec in outfits46.items():
            size46[i]=hips46()
            strength46[i]=spec["Strength"]
            dress46(i)
            vals=inputs9()
            assert worn46==i and vals["clothingworntype"]=="market_outfits"
            assert vals["PCloQuality"]==spec["Quality"] and vals["PCloStrength"]==spec["Strength"]
            assert vals.get("PCloGoth",0)==spec.get("Goth",0)
            assert vals.get("PCloBimbo",0)==spec.get("Bimbo",0)
            assert not check_full_set_bonus()["active"]
            assert outfit_arch_bonuses171()==outfit_arch_bonuses171(active_layers46())
            assert tuple(wear13)==original
        dress46(40)
        assert not worn46 and wear13[3]==150
        choose13(152)
        choose13(153)
        assert attire34()>0
        dress46(1)
        assert not attire34() and location_dresscode_check("Парк")["status"]!="ideal"
        dirt301.clear()
        wear_tick301("inventory30",60)
        assert strength46[1]==outfits46[1]["Strength"]-120
        assert 152 not in dirt301 and 153 not in dirt301 and -1 in dirt301
        for j in (109,129,139,0):
            choose13(j)
            assert worn46==1
        remove13(0)
        assert worn46==1
        choose13(217)
        assert not worn46 and wear13[3]==217 and inputs9()["clothingworntype"]=="layers"
        dress46(1)
        legacy13(0,0)
        assert not worn46 and not use13 and funds26()==cash
        renpy.restart_interaction()
