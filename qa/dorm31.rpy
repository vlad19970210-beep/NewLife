testcase dormKitchen:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    click "Университет"
    click "Поехать в кампус"
    click "Аттестат · средний балл от 70"
    click "Поступить · Педагогика"
    click "Кампус"
    click "Комната с Викой"
    click "Десятый этаж"
    click "Общая кухня"
    click "Холодильник и плита"
    click "Оставить на потом · лёгкая"
    $ assert warm31=={"dorm":0} and food==4 and stock30("dish_plates")==1
    click "Назад"
    click "Холодильник и плита"
    click "Съесть · лёгкая порция"
    $ assert intake12==1 and not dirty30 and not warm31
    screenshot "dorm31"
