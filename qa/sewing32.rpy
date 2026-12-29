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
    screenshot "sewing_complete"

init python:
    def check_sew32():
        global clock,place,loom32,cash32,trinkets32
        sew32("start")
        assert clock==615
        loom32=999
        sew32("work")
        assert not loom32 and tapestries32==1 and clock==675
        change30("sewing_fabric",1)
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
