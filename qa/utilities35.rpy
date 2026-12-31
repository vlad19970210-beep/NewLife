testcase utilities35qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup35()
    click "Инвентарь"
    click "Техника и спорт"
    click "Солитёр"
    click "Солитёр"
    $ assert electric35==11 and clock==520
    click "Связь и счета"
    $ shop_fixture35()
    click "300 мин · 80"
    $ assert minutes35==300 and money==920 and clock==530
    screenshot "bundles35"
    click "Подключить · 1175"
    $ assert minutes35==0 and bank26==3825 and clock==560 and contracts35["mobile"][1]==25
    $ checks35()
    screenshot "utilities_complete"

init python:
    def setup35():
        global money,bank26
        money,bank26=1000,5000
        change30("tech_computer",1)
        assert access35()=="Семейный интернет" and net_block35("mobile")
        buy_net35("pack1")
        assert minutes35==0 and clock==480

    def shop_fixture35():
        global place
        place="Магазин"
        renpy.restart_interaction()

    def checks35():
        global day,clock,lease25,place,bank26,money,minutes35,electric35,cable33
        buy_net35("mobile")
        buy_net35("pack0")
        assert clock==560 and bank26==3825 and minutes35==0
        due35=contracts35["mobile"][0]
        renew35()
        assert bank26==3825
        day+=1
        while u_date().day!=due35: day+=1
        renew35()
        renew35()
        assert bank26==2650 and contracts35["mobile"][1]==0
        day+=1
        while u_date().day!=due35: day+=1
        bank26=0
        renew35()
        assert contracts35["mobile"][2]==day+5
        day+=5
        bank26=1200
        renew35()
        assert bank26==0 and contracts35["mobile"][2]==0
        day+=1
        while u_date().day!=due35: day+=1
        renew35()
        day+=6
        renew35()
        assert "mobile" not in contracts35
        lease25=1
        bank26=5000
        while u_date().day!=29: day+=1
        buy_net35(1)
        assert bank26==4100 and contracts35[1][0]==1
        transfer35(1,2)
        assert 1 not in contracts35 and 2 in contracts35
        lease25=2
        place=home25()
        minutes35=12
        assert access35()=="Домашний интернет"
        equipment_use35("study",30)
        assert minutes35==12
        transfer35(2,0)
        assert access35()=="Мобильный пакет"
        equipment_use35("study",30)
        assert minutes35==0 and not access35() and block33("connect")
        while u_date().day!=25: day+=1
        electric35=1999
        deeds26.append(1)
        power35()
        assert bank26==4100
        day+=1
        while u_date().day!=25: day+=1
        bank26=6000
        electric35=2000
        power35()
        power35()
        assert 2000<=electric35<=2100 and bank26==6000-electric35*2
        cable33=True
        bill33()
        bill33()
        assert bank26==5400-electric35*2
        place="Магазин"
        clock=1251
        assert net_block35("pack0") and net_block35("mobile")
        clock=1250
        buy_net35("pack0")
        assert clock==1260 and minutes35==300
        renpy.restart_interaction()
