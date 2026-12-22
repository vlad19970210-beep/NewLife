testcase household:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    click "Люди"
    click "Вдвоём"
    screenshot "alone"
    click "К игре"
    $ prepare27()
    click "Люди"
    click "Вдвоём"
    screenshot "invite"
    click "Согласиться"
    $ assert living27() and forecast25()==2250
    click "Посмотреть кино"
    $ assert acted27==day and attachment22(2)==43 and clock==1125
    screenshot "shared"
    click "К игре"
    $ checks27()
    screenshot "complete"

init python:
    def prepare27():
        global partner11,clock,money
        money=30000
        assert not living27()
        for n in range(2): act("sleep")
        partner11=2
        met11[2]=True
        dates11[2]=3
        rel11[2]=85
        trust20[2]=25
        bond22[2]=40
        affection23[2]=70
        assert not ready27(2)
        leave27(2)
        assert ready27(2)
        retry27.clear()
        global processed27
        processed27=0
        household_day27()
        assert offer27==2
        clock=1080

    def checks27():
        global clock,secret22
        evening27(2,0)
        assert trust20[2]==25
        for n in range(5): act("sleep")
        assert due()==0 and paid==2250 and routine27==1,(paid,routine27)
        clock=1080
        evening27(2,0)
        assert routine27==0 and trust20[2]==27
        move25(1)
        assert rent26(1)==350 and forecast25()==2450
        act("sleep")
        clock=1080
        evening27(2,2)
        assert acted27==day
        leave27(2)
        assert partner11==2 and forecast25()==4550
        retry27.clear()
        secret22=(2,1,day)
        join27(2)
        assert not living27()
        choice22(2,"tell22")
        assert repair22[2] and not secret22 and ready27(2)
        repair22.clear()
        jealousy21.clear()
        trust20[2]=30
        bond22[2]=40
        join27(2)
        assert living27()
        jealousy21[2]=60
        for n in range(3): act("sleep")
        assert partner11==-1 and not living27() and rent26(1)==700 and wounds22[2]>0 and forecast25()==3500
