testcase sewing32qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ change30("sewing_kit",1)
    $ change30("sewing_fabric",2)
    click "Инвентарь"
    click "Шитьё и продажа"
    click "Практика"
    $ assert clock==510 and stock30("sewing_fabric")==2
    $ set_base("agil",100)
    $ set_base("intel",100)
    $ set_base("sewng",100)
    click "Сшить сувенир"
    $ assert trinkets32==1 and stock30("sewing_fabric")==1
    click "Начать гобелен"
    $ assert loom32==1 and not stock30("sewing_fabric")
    click "Продолжить гобелен"
    $ assert 1<loom32<1000 and clock==615
    screenshot "stitch32"
    $ check_sew32()
    click "Продать сувениры"
    $ assert money==cash32+300 and not trinkets32
    click "Показать гобелен"
    $ assert buyer32==1 and tapestries32==1
    click "Продать один гобелен"
    $ assert money==cash32+1300 and not tapestries32 and buyer32==2
    $ batch_check32()
    $ setup_mend48()
    click "Одежда"
    click "В шкафу"
    click "На хранение"
    $ assert 1 in stored48 and 1 not in bundle46()
    click "Хранение"
    click "В ненужные"
    $ assert 1 not in stored48 and 1 in bundle46()
    click "Ненужное"
    click "Вернуть в шкаф"
    $ assert 1 not in stored48 and 1 not in bundle46() and clock==1260
    click "Шитьё"
    click "Перешить вещь"
    $ assert size46[1]==hips46() and stock30("sewing_fabric")==1 and clock==1290
    $ mend48_action(1,"resize")
    $ assert stock30("sewing_fabric")==1 and clock==1290
    $ unwanted46.add(2)
    click "Шитьё"
    screenshot "repair48"
    click "Ремонт из списка"
    $ assert clock==1320 and money==cash32+4300
    $ verify_mend48()
    click "Шитьё"
    click "Ремонт из карточки"
    $ assert clock==1350 and money==cash32+4300
    $ assert (strength46.get(3,0),stock30("sewing_fabric")) in ((outfits46[3]["Strength"]//3,0),(0,4))
    $ tailor48qa()
    screenshot "sewing_complete"

init python:
    def check_sew32():
        global clock,place,loom32,cash32,trinkets32
        change30("sewing_fabric",1)
        progress=loom32
        sew32("start")
        assert clock==615 and loom32==progress and stock30("sewing_fabric")==1
        clock=1380
        sew32("work")
        assert clock==1380 and loom32==progress
        clock=615
        loom32=999
        sew32("work")
        assert not loom32 and tapestries32==1 and clock==675
        assert stock30("sewing_fabric")==1
        trinkets32=30
        sew32("make")
        assert stock30("sewing_fabric")==1 and clock==675
        trinkets32=1
        place="Магазин"
        cash32=money
        clock=1231
        sew32("sell")
        assert trinkets32==1 and money==cash32 and clock==1231
        clock=680
        renpy.restart_interaction()

    def batch_check32():
        global clock,tapestries32
        tapestries32=3
        clock=1246
        sew32("all")
        assert tapestries32==3 and clock==1246 and money==cash32+1300
        clock=1245
        entries=list(ledger26)
        sew32("all")
        assert clock==1260 and money==cash32+4300 and tapestries32==0
        assert ledger26[0]==(day,1260,receipt30) and ledger26[1:]==entries[:59]
        sew32("all")
        assert money==cash32+4300 and clock==1260

    def setup_mend48():
        global place
        place=home25()
        change30("sewing_fabric",2-stock30("sewing_fabric"))
        size46[1]=hips46()+9
        size46[2]=hips46()-8
        strength46[1]=100
        strength46[2]=0
        dirt301[-2]=17
        assert rating("sewng")>=60 and blocked48(2,"resize") and blocked48(1,"list")
        assert [repair_divisor48(60,n,False) for n in (14,15,29,30)]==[3,6,6,0]
        assert [repair_divisor48(60,n,True) for n in (29,30)]==[3,0]
        renpy.restart_interaction()

    def verify_mend48():
        if 2 in strength46:
            assert stock30("sewing_fabric")==0 and strength46[2] in (41250,20625)
            assert dirt301[-2]==17 and 2 in unwanted46
        else:
            assert stock30("sewing_fabric")==4 and 2 not in size46 and 2 not in unwanted46 and -2 not in dirt301
        mend48_action(2,"card")
        assert clock==1320 and strength46[1]==100

        change30("sewing_fabric",1-stock30("sewing_fabric"))
        size46[3]=hips46()
        strength46[3]=0
        renpy.restart_interaction()

    def tailor48qa():
        global node41, money
        node41=("city_market","resize")
        money=2000
        size46[1]=hips46()+9
        change30("sewing_fabric",-stock30("sewing_fabric"))
        assert "c46_quick1" not in choices41()
        change30("sewing_fabric",1)
        go41(node41,"c46_quick1")
        assert size46[1]==hips46() and money==1500 and clock==1355 and stock30("sewing_fabric")==1
        size46[1]=hips46()-1
        assert "c46_quick1" not in choices41()
        go41(node41,"c46_fit1")
        assert size46[1]==hips46() and money==1000 and clock==1355
        move48(1,1)
        move48(1,3)
        assert 1 not in size46 and 1 not in stored48 and money==1000
