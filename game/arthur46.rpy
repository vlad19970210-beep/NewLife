default plan46 = 5000
default score46 = 0
default sold46 = 0
default gross46 = 0
default buyer46 = -1
default interest46 = 0
default bid46 = 0
default ask46 = 0
default scene46 = 0
default line46 = 0
default contacts46 = [0,0,0]
default office_tip46 = False

init python:
    job46="city_market_saleswoman"
    client46=("Мужчина","Парень","Подросток","Женщина","Девушка","Девушка-подросток","Дед","Бабка")
    tastes46=(1,2,3,1,2,3,0,0)
    pitches46=("Это очень выгодное предложение","Эта вещь очень качественная и надёжная","Это очень вам идёт","Это сейчас очень модно")

    def shift46():
        return node41[0]=="city_marketwork" and node41[1]!="paid"

    def counter46():
        global scene46,line46,buyer46,node41,note41
        node41=("city_marketwork","start")
        note41="Продано %d · выручка %d ₽ · средняя цена 1200 ₽."%(sold46,gross46)
        if clock>=840:
            note41+=" Пришло время рассчитаться с Артуром."
            return
        scene46=(clock//60-9)*6+renpy.random.randint(0,5)
        line46=renpy.random.randint(0,2)
        buyer46=renpy.random.randint(0,7) if renpy.random.randint(0,1) else -1
        note41+="\n"+encounters46[scene46][0]+"\n"+(client46[buyer46]+" у прилавка." if buyer46>=0 else "У тебя нет покупателей.")

    def work_options46(add):
        def row(code,title,phase,n=0,ok=True):
            add("a46_"+code,title,("city_marketwork",phase),n,0,ok)
        if node41==city_stall45:
            if job46 in hired29:
                if u_weekday() in (1,3,5) and 480<=clock<540 and days29.get(job46)!=day:
                    row("setup","Разложить товар","ready",540-clock)
                add("a46_quit","Уволиться с рынка",("city_market","documents"))
            else: add("a46_ad","Подойти к автору объявления",("city_market","ad"))
        elif node41==("city_market","ad"):
            add("a46_take","Взять работу",("city_market","documents"))
            add("a46_back","Уйти от Артура",city_stall45,5)
        elif node41==("city_market","documents"):
            add("a46_back","Вернуться на рынок",city_stall45,5)
        elif node41[0]=="city_marketwork":
            stage=node41[1]
            if stage=="paid": add("a46_exit","Уйти с работы",home_street44)
            elif stage=="ready": row("next","Начать работу","start")
            elif stage=="start":
                if clock>=840:
                    row("pay","Отдать деньги Артуру","paid")
                    return
                row("wait","Бездельничать","start",15)
                row("eat","Взять перекусить · 200 ₽ наличными","pause",5,money>=200)
                if encounters46[scene46][1]: row("talk",encounters46[scene46][1],"pause",15)
                if buyer46>=0: row("serve","Чем могу помочь?","choose",15)
            elif stage=="choose":
                for i in (3,1,0,2): row(str(i),pitches46[i],"answer")
            elif stage=="price": row("price","Назвать цену","answer")
            elif stage=="haggle":
                if ask46>=1050: row("discount","Скинуть цену на %d ₽"%(100 if ask46>=1100 else 50),"answer")
                row("next","Забрать товар обратно","start")
            else: row("next","Вернуться к работе","start")

    def quote46(price,budget,roll):
        if price<=budget: return "sold" if roll>=10 else "haggle"
        return "haggle" if price<=budget+100 and roll>=10 else "lost"

    def work_action46(k,target,n,value):
        global node41,note41,plan46,score46,sold46,gross46,interest46,bid46,ask46,money,office_tip46
        if n: effort26(n,"inventory30")
        node41=target
        if k=="ad":
            note41="Артур ищет продавщицу. Вторник, четверг и суббота. Приходи до 09:00. Расчёт в 14:00."
        elif k=="take":
            hired29[job46]=day
            plan46=5000
            note41="Ты передаёшь документы Артуру, и он пожимает тебе руку, принимая на работу."
        elif k=="quit":
            hired29.pop(job46,None)
            note41="Ты забираешь документы."
        elif k=="setup":
            note41="Артур разгружает коробки. В конце смены ему причитается 1000 ₽ за каждую проданную вещь."
        elif k in ("next","wait"): counter46()
        elif k=="eat":
            money-=200
            contacts46[2]+=1
            restore31("Перекус",20,0,10,5,6)
            note41="Перекус · −200 ₽."
        elif k=="talk":
            title,action,lines,changes=encounters46[scene46]
            for i,delta in enumerate(changes): contacts46[i]+=delta
            note41=lines[min(line46,len(lines)-1)] if lines else title
            if scene46==13 or (scene46==20 and line46==0):
                if not office_tip46 and scene46==13: note41+=" В соседнее офисное здание ищут уборщицу."
                office_tip46=True
        elif k=="serve":
            interest46=renpy.random.randint(0,2)
            note41=client46[buyer46]+(" без особого интереса осматривает товар."," с интересом разглядывает товар."," берёт в руки одну из вещей.")[interest46]
        elif k in ("0","1","2","3"):
            if int(k)==tastes46[buyer46]:
                node41=("city_marketwork","price")
                lo=(1000,1100,1300)[interest46]
                bid46=renpy.random.randint(lo,lo+200)
                note41=client46[buyer46]+" спрашивает о цене."
            else: note41="Покупатель возвращает вещь на место и уходит."
        elif k in ("price","discount"):
            roll=renpy.random.randint(1,100+appearance()//4)
            if k=="price":
                ask46=value if value and value>=1000 else 1200
                result=quote46(ask46,bid46,roll)
            else:
                cut=100 if ask46>=1100 else 50
                ask46-=cut
                result="sold" if roll>=(10 if cut==100 else 30) else "lost"
            if result=="sold":
                sold46+=1
                gross46+=ask46
                note41="Покупатель платит %d ₽."%ask46
            elif result=="haggle":
                node41=("city_marketwork","haggle")
                note41="«%d ₽ — это слишком дорого»."%ask46
            else: note41="Покупатель откладывает товар и уходит."
        elif k=="pay":
            share=sold46*1000
            pay=gross46-share
            money+=pay
            days29[job46]=day
            count29[job46]=count29.get(job46,0)+1
            score46+=1 if share>=plan46 else -1
            note41="Продано %d · Артуру %d ₽ · твой заработок %d ₽."%(sold46,share,pay)
            note41+=" План выполнен." if share>=plan46 else " План не выполнен."
            if score46 < -10:
                hired29.pop(job46,None)
                score46=0
                note41+=" Артур увольняет тебя и возвращает документы."
            record26(note41)
            sold46=gross46=0
