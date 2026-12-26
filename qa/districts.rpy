testcase neighbourhoods:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ test_map28()
    click "Карта Москвы"
    screenshot "moscow"
    click "Репутация"
    screenshot "district"
    click "Правила"
    screenshot "rules"
    click "История"
    click "Объясниться"
    click "Царицыно"
    screenshot "other"
    click "К карте"
    click "К игре"
    click "Люди"
    click "Саша"
    click "Досье"
    screenshot "profile"
    click "К игре"
    $ test_city28()
    click "Карта Москвы"
    click "Репутация"
    click "Приглашение"
    screenshot "invitation"
    click "Встретиться"
    $ assert not event28
    click "К карте"
    click "К игре"
    click "Сохранить"
    click "Ячейка 4"
    $ test_long28()
    click "Загрузить"
    click "Ячейка 4"
    $ assert day==3 and recent28 and pending28==[] and len(weeks28)==2
    $ dress_test281()
    click "Карта Москвы"
    click "Репутация"
    screenshot "modest"
    click "К карте"
    click "К игре"
    $ test_style282()
    click "Карта Москвы"
    click "Репутация"
    screenshot "style_history"
    click "Об одежде"
    screenshot "style_rules"
    click "К карте"
    click "К игре"
    $ note="Мы договорились встретиться завтра. "*25
    $ renpy.restart_interaction()
    click "Читать всё"
    click "Далее"
    screenshot "long_message"
    click "Назад"
    click "К игре"
    click "Гардероб"
    $ wear13=[-1,-1,-1,46,12,14,-1,-1,111,116,127,136]
    $ madeup=False
    $ assert dossier_wear284()[3]==46 and dossier_wear284()[11]==-1 and wear13[11]==136
    click "Анкета"
    click "Внешность и альбом"
    screenshot "album_dress"
    click "Закрыть анкету"
    click "В меню"
    screenshot "confirm_menu"
    click "Нет"
    screenshot "district_complete"

init python:
    def test_map28():
        global place,clock,wear13
        assert set(zone24(p) for p in places)==set(range(12)) and len(places)==39
        assert not local28
        wear13=[-1,147,148,-1,160,161,-1,-1,107,-1,-1,-1]
        street28()
        assert not local28 and outfit28()==-10
        wear13[0]=1
        assert outfit28()==-5
        wear13[0]=-1
        wear13[1:4]=[30,8,-1]
        assert outfit28()==6
        wear13[1]=32
        assert outfit28()==6
        wear13[1:4]=[-1,-1,146]
        act("Арбат")
        assert reputation28(2)==(2,50,-10,0)
        street28()
        assert reputation28(2)==(2,50,-10,0)
        assert not heat28(1)
        clock=780
        met11[5]=True
        connections23[5,1]=50
        flirt21()
        scene28("flirt")
        assert heat28(2)==14 and len(pending28)==1
        remember28(1,"Прогулялись по ВДНХ",7)
        memory28(1,"help")
        assert respect28[1]==56
        for i in range(1,len(people11)):
            assert hours28(i)[1]>hours28(i)[0] and 0<=district28(i)<12
    def test_city28():
        global day,clock,place,today11,mindpage,socialpage
        assert reputation28(2)[3]==0
        place=home25()
        act("sleep")
        assert day==2 and reputation28(3)[3]==2 and not pending28
        for i in (3,5):
            met11[i]=True
            rel11[i]=80
        connections23[3,5]=80
        today11=3
        used10["date10"]=1
        mindpage=2
        decide10("no10")
        assert not recent28
        used10.pop("no10",None)
        decide10("limits20")
        decide10("yes10")
        assert recent28=={3:2} and not pending28
        personal28(3)
        assert not pending28
        personal28(5)
        assert len(pending28)==1
        personal28(5)
        assert len(pending28)==1
        act("sleep")
        assert day==3 and reputation28(2)[3]==12 and not pending28
        assert event28 and event28[2]==1
        place=places[zones24[event28[3]][3][1]]
        clock=900
        assert not eventlock28()
    def test_long28():
        global day,clock,place
        place="Арбат"
        other_before=standing28(1)
        add28(2,"test",0,0,-500,0)
        assert heat28(2)==100
        add28(2,"test",0,0,0,500)
        assert title28(2)==image28[-1]
        assert standing28(1)==other_before
        day=8
        daily28()
        assert reputation28(2)[2:]==(-95,96)
        daily28()
        assert reputation28(2)[2:]==(-95,96)
        assert all(m[2]!="Прогулялись по ВДНХ" for m in memories28[1])
        for d in range(9,110):
            day=d
            daily28()
        assert not recent28 and not memories28[3] and len(weeks28)==7

    def dress_test281():
        global day,place,wear13,preview15
        local28[8]=(3,55,77,2)
        assert standing28(8)==-40 and not signed28.get(8)
        add28(8,"Проверка",1)
        assert standing28(8)==-40 and signed28[8]
        place="Бизнес-центр"
        z=zone24(place)
        assert standing28(z)==0
        wear13=[-1,-1,-1,146,160,161,-1,-1,107,-1,-1,-1]
        for n in range(9):
            day+=1
            daily28()
            street28()
            v=standing28(z)
            street28()
            assert standing28(z)==v
        assert title28(z)=="«Шлюха»" and reputation28(z)[3]==0
        wear13[1:4]=[11,77,-1]
        preview15=146
        street28()
        assert standing28(z)==v
        for n in range(32):
            day+=1
            daily28()
            street28()
        assert title28(z)=="Скромница"
        preview15=-1
        wear13[1:4]=[152,153,-1]
        assert outfit28()==0
        wear13[1:4]=[30,43,-1]
        wear13[0]=1
        assert outfit28()==8
        wear13[0]=-1
        wear13[1:4]=[31,42,-1]
        assert outfit28()==-10
        wear13[1:4]=[30,8,-1]

    def test_style282():
        global day,place,clock,wear13
        place="Арбат"
        clock=960
        connections23.clear()
        connections23[5,1]=60
        trust20[5]=0
        met11[5]=met11[1]=True
        wear13=[-1,-1,-1,146,160,161,-1,-1,107,-1,-1,-1]
        local28[2]=(0,50,0,0)
        local28[3]=(0,50,0,0)
        looks282.clear()
        routes282.clear()
        talk282.clear()
        day=50
        street28()
        street28()
        assert standing28(2)==-10 and not talk282
        day+=1
        street28()
        assert standing28(2)==-21 and len(talk282)==1 and standing28(3)==0
        day+=1
        daily28()
        assert standing28(3)==-3 and reputation28(3)[3]==0 and not talk282
        street28()
        assert standing28(2)==-33 and not talk282
        wear13[1:4]=[30,8,-1]
        day=58
        street28()
        assert standing28(2)==-27 and len(looks282[2])==1
        day+=1
        street28()
        assert standing28(2)==-20 and len(talk282)==1
        day+=1
        daily28()
        assert standing28(3)==-1 and not talk282 and reputation28(3)[3]==0
        day+=8
        assert trend282(2,6)==([day],6)
        clock=480
        gossip282(2,8)
        assert not talk282
        clock=960
        trust20[5]=60
        street28()
        day+=1
        street28()
        assert not talk282
