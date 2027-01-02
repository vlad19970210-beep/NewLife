init python:
    city_stall45=("city_market","start")
    wares45=("city_market","wares")
    books45=("city_market","books")
    bought45=("city_market","bought")
    washers45={
        ("city_laundromat",""):(("city_residential",""),3),
        ("pav_laundromat",""):(("pav_complex","start"),1)}
    titles45={bought45:"Книжный лоток",city_stall45:"Городской рынок",wares45:"Рынок",books45:"Книжный лоток",
              ("city_laundromat",""):"Прачечная самообслуживания",("pav_laundromat",""):"Старая прачечная"}

    def options45(add):
        if 480<=clock<1320:
            for dest,(street,walk) in washers45.items():
                if node41==street: add("p45_enter",titles45[dest],dest,walk)
        if node41 in washers45:
            add("p45_exit","Уйти из прачечной",washers45[node41][0])
            count=dirty_count301()
            if count and can_afford26(100+10*count):
                add("p45_wash","Постирать всю одежду",node41,10,100+10*count)
        if node41==home_street44 and u_weekday()!=0 and 480<=clock<900:
            # 10 minutes to reach the market, then another 5 in city_market/start.
            add("p45_market","Городской рынок",city_stall45,15)
        if node41==city_stall45:
            add("p45_exit","Уйти с рынка",home_street44,5)
            add("p45_cart","Осмотреть товары",wares45)
            add("p45_books","Подойти к лотку с книгами",books45,15)
        if node41==wares45:
            add("p45_back","Перестать осматривать товары",city_stall45,5)
        if node41 in (books45,bought45):
            add("p45_back","Уйти от лотка",city_stall45,5)
            if node41==bought45: return
            for genre,name in books43.items():
                add("p45_buy_"+genre,"Купить · "+name,books45,15,350)

    def perform45(key,target,minutes,price):
        global node41,note41,pending41
        if not spend_any26(price): return
        if minutes: effort26(minutes,"laundry301" if key=="p45_wash" else "inventory30")
        if node41==wares45 or target==wares45: basket44.clear()
        node41=target
        if key=="p45_enter":
            count=dirty_count301()
            if not count: note41="У тебя сейчас нет одежды, которую необходимо стирать."
            elif not can_afford26(100+10*count):
                note41="У тебя недостаточно денег, чтобы постирать всю одежду. Общая стоимость составит %d ₽."%(100+10*count)
        elif key=="p45_wash":
            clean301()
            note41="Ты стираешь всю одежду за %d ₽."%price
            pending41="Продолжить"
            record26(note41)
        elif key.startswith("p45_buy_"):
            genre=key[8:]
            item=genre+"_books"
            goods43[item]=goods43.get(item,0)+1
            note41="%s · −%d ₽"%(books43[genre],price)
            record26(note41)
            # The book dialogue leaves $loc and $loc_arg pointing to city_market/start.
            node41=bought45

# intro_functions 76, hourly_events 284-288, din_van 14 and 609-624.
default shave_menu45 = 0
default shaved_at45 = None

init python:
    def leg_length45():
        # Count hourly boundaries strictly later than timer + interval.
        interval={1:720,0:1440}.get(profile_traits.get("body_hair_growth_rate",0),1800)
        start=1440 if shaved_at45 is None else shaved_at45
        hours=max(0,now30()//60-start//60)
        return (12 if shaved_at45 is None else 0)+hours//(interval//60+1)

    def blades45():
        return min(3,max(1,leg_length45()*4//20))
