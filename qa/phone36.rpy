testcase phone36qa:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    $ setup36()
    click "Инвентарь"
    click "Техника и спорт"
    click "Искать работу"
    $ assert clock==510 and electric35==8
    click "Телефон"
    click "Позвонить близкому"
    $ assert clock==540 and calls36==236 and len(phone_log36)==1
    $ fixture36()
    click "60 мин + 120 СМС"
    $ assert money==940 and calls36==296 and sms36==120
    $ assert met11[1] and not kin11(1) and not phone_reason36("sms") and touches11.get((1,"text"))!=day
    click "СМС · Саша"
    $ assert clock==560 and sms36==119 and len(phone_log36)==2
    $ phone_link36(1)
    $ assert clock==560 and sms36==119
    screenshot "minutes36"
    click "Безлимит · подключить"
    $ assert calls36==sms36==0 and bank26==1348 and "calls" in contracts35
    $ billing36()
    click "К игре"
    click "Карьера и банк"
    click "Вакансии"
    click "Уборка в отеле"
    click "Спросить на ресепшене"
    $ assert hotel_step36==2 and clock==721
    click "Поговорить с менеджером"
    $ assert maid36 in hired29 and clock==737
    $ lobby36()
    click "Подождать до 16:00"
    $ assert clock==960
    click "Убирать номера"
    $ assert 1140<=clock<1175 and count29[maid36]==1 and wages29[maid36]==375
    $ check_tip36=money
    click "Забрать зарплату"
    $ hotel36_action("collect")
    $ hotel36_action("work")
    $ assert money==check_tip36+375 and not wages29.get(maid36,0) and count29[maid36]==1
    screenshot "phone_complete"

init python:
    def setup36():
        global money,bank26,hidden13
        money,bank26=1000,2000
        hidden13=False
        change30("tech_computer",1)
        assert calls36==240 and sms36==0 and phone_reason36("sms")
        assert not charge36("sms","Тест")
        assert pack_reason36(0)

    def fixture36():
        global place
        place="Магазин"
        renpy.restart_interaction()

    def billing36():
        global day,clock,place,bank26
        assert contracts35["calls"][1]==148
        phone_link36()
        assert calls36==0 and len(phone_log36)==3 and clock==620
        buy_pack36(0)
        buy_net35("calls")
        assert clock==620 and bank26==1348
        target=contracts35["calls"][0]
        day+=1
        while u_date().day!=target: day+=1
        renew35()
        renew35()
        assert bank26==696 and contracts35["calls"][1]==0
        day+=1
        while u_date().day!=target: day+=1
        renew35()
        assert contracts35["calls"][2]==day+5
        day+=6
        renew35()
        assert "calls" not in contracts35 and phone_reason36("call")
        phone_link36()
        assert clock==620 and len(phone_log36)==3
        vacancy_result36(11)
        assert hotel_step36==1
        place=j29[maid36][1]
        clock=720
        renpy.restart_interaction()

    def lobby36():
        global clock
        clock=915
        renpy.restart_interaction()
