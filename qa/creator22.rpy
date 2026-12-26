testcase newcreator:
    if screen "main_menu":
        click "Начать игру"
    $ assert body_shape=="wide_hips" and active9()==-1
    screenshot "editor22"
    click "Свободная настройка"
    screenshot "advanced22"
    click "Песочница · выкл"
    click "Опыт и деньги"
    click "+1000"
    click "Характер"
    screenshot "character22"
    click "Применить"
    $ assert plan22["money"]==1800 and sandbox22
    click "Мои наборы"
    $ save22(1)
    $ plan22["money"]=900
    $ load22(1)
    $ assert plan22["money"]==1800
    click "Начать игру в Москве"
    $ assert money==1800 and active9()==-1 and not any(habits) and all(base(k)==0 for k in gl_skill)
    $ assert all(standing28(z)==0 for z in range(12))
    click "Анкета"
    click "Песочница"
    click "+10"
    click "Отмена"
    $ assert base("stren")==40
    click "Песочница"
    click "+10"
    click "Районы · 1"
    click "−10"
    click "Тело"
    click "+10"
    click "Склонности"
    screenshot "paths22"
    click "+10"
    click "+10"
    click "Применить"
    $ assert base("stren")==50 and active9()==0
    $ assert standing28(0)==-10 and mass12==1.0
    click "Закрыть анкету"
    click "Сохранить"
    click "Ячейка 3"
    $ money=5
    click "Загрузить"
    click "Ячейка 3"
    $ assert money==1800 and active9()==0 and sandbox22 and base("stren")==50
    screenshot "creator_complete"
