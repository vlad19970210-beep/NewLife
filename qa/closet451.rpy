testcase closet451:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ cash451=funds26()
    $ worn451=tuple(wear13)
    $ time_hud=clock
    click "Образ"
    $ assert tuple(renpy.get_screen("active_hud").scope["_layers"])==worn451
    screenshot "hud_modular"
    click "Закрыть образ"
    $ assert clock==time_hud and tuple(wear13)==worn451 and funds26()==cash451
    click "Примерочная"
    click "Верх"
    click "Ещё →"
    click "Ещё →"
    click "Косуха-жилетка с шипами"
    $ assert preview15==207 and wearing15()[1]==207
    click "Бархатный корсет с кружевом"
    $ assert preview15==212 and wearing15()[1]==212
    click "Сливовый бархатный лонгслив"
    $ assert preview15==213 and wearing15()[1]==213
    screenshot "tops451"
    click "← Назад"
    click "← Назад"
    click "Ещё →"
    click "Ещё →"
    click "Платья"
    click "Ещё →"
    click "Ещё →"
    click "Брокатовое мини с корсетом"
    $ assert preview15==217 and wearing15()[3]==217
    click "Готка"
    $ assert preview15==-1 and 217 in cards15()
    click "Брокатовое мини с корсетом"
    $ assert preview15==217
    click "Отменить"
    click "К игре"
    $ assert funds26()==cash451 and tuple(wear13)==worn451
    click "Образ"
    $ assert tuple(renpy.get_screen("active_hud").scope["_layers"])==worn451
    click "Закрыть образ"
    screenshot "closet_complete"
