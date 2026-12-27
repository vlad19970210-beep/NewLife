testcase skillbook:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ verify_catalog26()
    click "Развитие"
    click "Увлечения"
    click "Механика"
    screenshot "book26"
    click "Тренироваться"
    $ assert base("mchanc")>0
    click "Подробнее"
    screenshot "detail26"
    click "Закрыть"
    click "Пройти испытание"
    $ assert gl_done["mchanc"]==day and academy_limit("mchanc",True)
    click "Спорт"
    click "Волейбол"
    screenshot "sport26"
    click "К игре"
    $ verify_gain26()
    click "Сохранить"
    click "Ячейка 1"
    $ skill_carry26.clear()
    click "Загрузить"
    click "Ячейка 1"
    $ assert skill_carry26["agil"]==30 and base("mchanc")>0
    screenshot "skills_complete"

init python:
    def verify_catalog26():
        keys=[k for g in gl_groups for k in visible_skills28(g)]
        assert len(gl_attr)==10 and len(gl_skill)==45
        assert len(keys)==len(set(keys))==55 and set(keys)==set(gl_names)==set(gl_level)
        for k in keys:
            assert gl_notes[k] and gl_tasks[k] and rating(k)>=0
            if k in gl_skill:
                assert gl_formula[k] and all(a in gl_attr for a in gl_deps[k])
        for k in ("skng","mchanc","gmbling","compgame","thiefskls"):
            assert base(k)==0
        a,i,r,p,s=[rating(k) for k in ("agil","intel","react","prcptn","stren")]
        assert rating("skng")==((s+2*a)//3)//2
        assert rating("mchanc")==((i+2*a)//3)//2
        assert rating("thiefskls")==((r+2*a)//3)//2
        assert rating("compgame")==((r+a)//2)//2
        assert rating("gmbling")==((i+r+2*p)//4)//2

    def verify_gain26():
        global gl_sleep,gl_last,gl_pain,day
        gl_sleep,gl_last,gl_pain=100,stam_limit(),0
        for k in ("agil","intel"):
            set_base(k,40)
            gl_points[k]=skill_carry26[k]=0
        for n in range(5): gl_gain("mchanc",1)
        assert gl_points["agil"]==gl_points["intel"]==1
        gl_gain("mchanc",1)
        assert skill_carry26["agil"]==30
        set_base("skng",100)
        grant("skng",500)
        assert atcap("skng") and gl_points["skng"]==0 and skill_days26("skng")==2
        day+=1
        gl_reset()
        assert base("skng")==100
        day+=1
        gl_reset()
        assert base("skng")==99 and (day,"skng",100) in skill_losses26
        for key in ("board_games","repair_sergei","bros_games"):
            assert home_handle_action(key)
        assert all(base(k)>0 for k in ("gmbling","mchanc","compgame"))
        skill_carry26["agil"]=30
