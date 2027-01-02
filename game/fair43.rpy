define fair_text43 = {
    0: 'Ты бродишь по рынку, наслаждаясь звуками и красками, но ничего не привлекает твоего внимания.',
    1: 'Ты гуляешь по рынку, когда нищий просит у тебя мелочь.',
    2: 'Ты видишь старика, играющего на гитаре. Он старается привлечь как можно больше внимания.',
    4: 'Ты находишь небольшой прилавок с множеством полок, на которых выставлено большое разнообразие порножурналов. Кроме того, ты видишь несколько секс-игрушек и новую колоду порнокарт за прилавком. Продавец наблюдает за своим товаром с хитрым взглядом.',
    5: 'Ты видишь старика, играющего на гитаре. Он явно старается привлечь к себе как можно больше внимания.',
    6: 'Ты встречаешь цыганку, которая предлагает погадать.',
    11: 'Кто-то внезапно окликает тебя.',
    12: 'Бродя по рынку, ты наткнулась на старушку, продающую пирожки.',
    13: 'Ты видишь, как из сумки женщины выпадает кошелёк.',
    14: 'Ты видишь молодую маму с плачущим ребёнком.',
    15: 'Ты находишь лавку с красивыми безделушками, вырезанными из дерева и металла.',
    16: 'Оглядываясь по сторонам, ты едва не сталкиваешься с мужчиной, тянущим тележку.',
    17: 'Ты проходишь мимо прилавка с мясом и видишь мясника, работающего с топором.',
    18: 'Пока ты бродишь между рядами, замечаешь небольшую дыру в брезентовой стенке палатки.',
    20: 'Ты соглашаешься, и женщина берёт твою руку, предсказывая, что тебя ждёт большое счастье и много денег.',
    21: 'С дурным предчувствием ты начинаешь проверять свои вещи. К сожалению, твоего кошелька нигде нет!',
    22: 'Ты обыскиваешь окрестности в надежде найти воришку, но она уже растворилась в толпе.',
    23: 'Ты окликаешь женщину и протягиваешь ей кошелёк. Она смотрит на тебя и, осознав, что случилось, с благодарностью забирает кошелёк и уходит.',
    24: 'Ты догоняешь женщину и, сказав, что она что-то обронила, возвращаешь ей кошелёк. Женщина проверяет, все ли деньги на месте, и, убедившись, что всё в порядке, благодарит тебя и уходит.',
    25: 'Роман приветствует тебя. Он заинтересован и деловито спрашивает, что ты хочешь продать.',
    26: 'Ты скромно стоишь у входа на рынок, демонстрируя свои гобелены в ожидании покупателей.\nВскоре начинают подходить желающие купить, но к тебе быстро приближается крупный мускулистый мужчина. "Торговля на рынке без лицензии запрещена, но я могу купить твои гобелены по \'+$func(\'money\', \'string_price\', 1000)+\' за штуку. Подойди к моему прилавку."\nНе желая попасть в неприятности, ты сворачиваешь свой товар. Мужчина уже ушёл, но ты заметила направление и сможешь его легко найти.',
}

init python:
    stock43={
        7:("cosmetics","Косметика",800,50),
        8:("vitamins","Витамины",100,20),
        9:("equipped_condoms","Презервативы",80,5),
        10:("lipbalm","Бальзам для губ",100,30),
        19:("contraceptive_pill","Противозачаточные таблетки",1500,1)}
    books43={"science":"Научная книга","adventure":"Приключения","fantasy":"Фэнтези","scifi":"Научная фантастика","romance":"Любовный роман"}
    counter43={"card":("Карты",700),"dildo_normal":("Дилдо 15 см",700),"dildo_suction":("Дилдо с присоской",1000),
        "vibe":("Вибратор",700),"buttplug":("Анальная пробка",700),"strapon":("Страпон-обвязка",500),
        "set":("Обвязка и дилдо 15 см",1200)}

    def fair_options43(link):
        opened=480<=clock<1140
        if node41==fair43:
            if phase43=="seller":
                link("leave","Уйти",fair43)
                if tapestries32: link("one","Показать гобелен",fair43)
                if tapestries32>1: link("all","Продать все гобелены",fair43)
                return
            link("square","Покинуть рынок",market42,3)
            if not opened: return
            if tapestries32: link("seller","Продать гобелен",fair43,20 if buyer32==1 else 15)
            if found43.get(3): link("books","Подойти к книжному прилавку",walk43,5)
            if found43.get(4) and years>=18: link("adult","Подойти к прилавку 18+",walk43,5)
        elif phase43=="fortune":
            link("lost","Что-то не так")
            return
        elif phase43=="lost":
            link("search","Найти цыганку")
            return
        elif phase43=="wallet":
            link("returnwallet","Догнать женщину и вернуть ей кошелёк",walk43)
            return
        elif event43==13:
            link("call","Сказать ей",walk43,2)
            link("wallet","Заглянуть в кошелёк",walk43,5)
            return
        else:
            link("leave","Хватит бродить",fair43)
        if opened: link("wander","Побродить по рынку",walk43,10)
        if node41!=walk43: return
        if event43==1:
            link("no","Не давать денег")
            if money>=20: link("give","Дать ему денег")
        elif event43==3:
            for book,name in books43.items(): link("book_"+book,name,fair43,15,350)
        elif event43==4 and years>=18:
            for item,(label,price) in counter43.items():
                if item=="set" and (goods43.get("strapon") or goods43.get("dildo_normal")): continue
                if item=="strapon" and not goods43.get("dildo_normal"): continue
                if item!="dildo_suction" and goods43.get(item): continue
                link("item_"+item,label,walk43,5,price,money>=price)
        elif event43==6:
            link("fortune","Согласиться",walk43,5)
            link("refuse","Отказаться",fair43)
        elif event43 in stock43:
            item,name,fee,num=stock43[event43]
            link("buy","Купить · "+name,fair43,15,fee,money>=fee)
        elif event43==12 and fullness<=80:
            link("pie","Купить пирожок",walk43,10,20,money>=20)

    def visit43(i):
        global event43,note41
        event43=i
        if i in (3,4): found43[i]=True
        if i in stock43:
            item,name,price,num=stock43[i]
            note41="%s · %d ₽"%(name,price)
        elif i==3: note41="Книжный прилавок · каждая книга стоит 350 ₽."
        else: note41=fair_text43[i]

    def fair_action43(k,target,n,fee):
        global money,mood,buyer32,tapestries32,phase43,node41,event43,note41,pending41,wallet43,arousal9,purchases43
        if k.startswith("book_"):
            if not spend_any26(fee): return
        elif fee:
            if money<fee: return
            money-=fee
        if n: effort26(n,"inventory30")
        node41=target
        phase43=""
        if k=="wander":
            i=renpy.random.randint(1,19) if renpy.random.randint(0,3)==0 else 0
            if i==4 and years<18: i=0
            if i and i not in (1,3,4): effort26(5,"inventory30")
            visit43(i)
        elif k in ("books","adult"): visit43(3 if k=="books" else 4)
        elif k=="seller":
            if not buyer32:
                buyer32=1
                note41=fair_text43[26]
                pending41="Уйти"
            else:
                note41="Мужчина представляется как Роман. Он хочет посмотреть твои гобелены." if buyer32==1 else fair_text43[25]
                buyer32=2
                phase43="seller"
        elif k in ("one","all"):
            num=tapestries32 if k=="all" else 1
            tapestries32-=num
            money+=1000*num
            note41="Гобелены · %d шт. · +%d ₽"%(num,1000*num)
            record26(note41)
            pending41="Уйти"
        elif k in ("give","no"):
            if k=="give":
                amount=renpy.random.randint(3,20)
                money-=amount
                mood=clamp(mood+5)
                note41="Ты отдаёшь %d ₽."%amount
            event43=0
        elif k in ("fortune","lost","search"):
            phase43=k
            note41=fair_text43[{"fortune":20,"lost":21,"search":22}[k]]
            if k=="lost":
                money=0
                mood=clamp(mood-40)
            if k=="search":
                node41=fair43
                pending41="Назад"
        elif k=="wallet":
            wallet43=renpy.random.randint(40,200)
            note41="В кошельке %d ₽."%wallet43
            phase43="wallet"
        elif k in ("call","returnwallet"):
            note41=fair_text43[23 if k=="call" else 24]
            if k=="returnwallet": mood=clamp(mood+5)
            wallet43=event43=0
        elif k=="pie":
            restore31("Пирожок",20,-15,10,5,1)
            note41="Пирожок · −20 ₽"
            event43=0
        elif k.startswith("item_"):
            item=k[5:]
            if item=="set": goods43["strapon"]=goods43["dildo_normal"]=1
            elif item=="card": goods43[item]=2
            else: goods43[item]=goods43.get(item,0)+1
            if item!="card": arousal9=min(150,arousal9+10)
            purchases43+=1
            note41="%s · −%d ₽"%(counter43[item][0],fee)
            record26(note41)
        elif k=="buy" or k.startswith("book_"):
            if k=="buy": item,name,price,num=stock43[event43]
            else: item,name,num=k[5:]+"_books",books43[k[5:]],1
            if item=="cosmetics": change30(item,num)
            else: goods43[item]=goods43.get(item,0)+num
            # The original loop visits i=5,4,3,2,1,0.
            if event43==9:
                goods43["bad_condoms"]=goods43.get("bad_condoms",0)+sum(renpy.random.randint(0,25)==0 for j in range(6))
            elif event43==19:
                t=renpy.random.randint(0,3)
                kind=("tabletkiold","tabletkifert","tabletkirej")[t] if t<3 else ("tabletkifake" if renpy.random.randint(0,1) else "tabletkisug")
                goods43[kind]=goods43.get(kind,0)+1
            note41="%s × %d · −%d ₽"%(name,num,fee)
            record26(note41)
        if node41!=walk43: event43=0
