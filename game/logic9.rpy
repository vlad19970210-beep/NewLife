default wardrobe9 = [-1,-1]
default cosmetic9 = 1
default past9 = []
default log9 = []
default cooldown9 = {}
default difficulty9 = 0
default arousal9 = 0
default external9 = {}
define opposed9 = ((2,3),(3,4),(4,0),(0,1),(1,2))
define reasons9 = dict(clothing="Одежда",shoes="Обувь",makeup="Макияж",hair="Волосы",body_mods="Пирсинг и татуировки",body="Тело",social="Окружение",drugs="Вещества",decay="Убывание",opposition="Противодействие")
define styles9 = {0:"Размазанный",1:"Без макияжа",2:"Лёгкий",3:"Яркий",4:"Густой",6:"Бимбо",7:"Готический"}
init python:
    def threshold9():
        return (12500,25000,50000,100000,200000)[difficulty9+2]

    def active9():
        return inclinations.index(max(inclinations)) if max(inclinations)>=threshold9() else -1

    def title9():
        return arch_names[active9()] if active9()>=0 else "Нет активного"

    def level9(i):
        gap=inclinations[i]-threshold9()
        return 0 if gap<0 else min(3,1+gap//(3*threshold9()))

    def gap9():
        return max(0,min(max(inclinations)-threshold9(),9*threshold9()))

    def effect9(name):
        i=active9()
        return 0 if i<0 else coeffs9[i].get(name,0)*(2+8*gap9()//(9*threshold9()))

    def mod9(k):
        return sum(effect9(code) for code in links9.get(k,()))

    def average9(i):
        return sum(row[i] for row in past9)//7

    def withdrawal9():
        i=active9()
        avg=average9(i) if i>=0 else 0
        return max(0,100*(avg-inclinations[i])//avg) if avg else 0

    def record9(delta,reason):
        if any(delta):
            log9.append((day,clock,reason,tuple(delta)))

    def change9(delta,reason):
        opp=[-sum(max(0,delta[j]-max(0,delta[i])) for j in opposed9[i]) for i in range(5)]
        record9(delta,reason)
        record9(opp,"Противодействие")
        for i in range(5):
            inclinations[i]=min(2000000,max(0,inclinations[i]+delta[i]+opp[i]))

    def event9(i,size,reason,cool=0,lose=False):
        if not lose and reason and cool>0:
            if reason in cooldown9 and day-cooldown9[reason]<cool: return
            cooldown9[reason]=day
        points=dict(tiny=250,small=1000,medium=5000,large=15000,huge=50000).get(size,size)
        delta=[0]*5
        delta[i]=max(1,points)*(-1 if lose else 1)
        change9(delta,reason)

    def inputs9():
        v=dict(external9)
        if alcohol10>0: v["alko"]=4 if alcohol10>=180 else 2
        v.update(clothingworntype='nude',shoeworntype='none',pcs_makeup=cosmetic9 if madeup else 1)
        for column,ix in enumerate(wardrobe9):
            if ix>=0:
                item=items9[column][ix]
                v[('clothingworntype','shoeworntype')[column]]=item[0]
                v.update(item[1])
        if use13 and wardrobe9[0]<0 and not hidden13: v.update(outfit13())
        if look[4]==5: v['pcs_haircol']=12
        if look[5]==1: v['short_hair']=True
        return v

    def rates9():
        v=inputs9()
        # Do not score missing body, hair or clothing data as zero-valued source attributes.
        return state9(v)

    def roll9(num,den):
        return num//den+int(renpy.random.randint(1,den)<=num%den)

    def advance9(minutes):
        global mood,gl_will,arousal9
        if minutes<=0: return
        for reason,vector in rates9():
            if any(vector): change9([n*minutes for n in vector],reasons9[reason])
        loss=[-min(n,minutes) for n in inclinations]
        record9(loss,"Убывание")
        for j in range(5): inclinations[j]+=loss[j]
        i=active9()
        if i<0: return
        w=withdrawal9()
        if w>40:
            if mood>10: mood=clamp(mood-5)
        elif w>20 and mood>25: mood=clamp(mood-10)
        gap,span=gap9(),9*threshold9()
        denom=30+90*gap//span
        num=minutes*(100*gap//span)
        if i in (0,2):
            c,target=(5010,150) if i==0 else (4780,30)
            slow=c*6750//480000
            rate=slow+(c*6750//120000-slow)*gap//span
            amount=abs(target-arousal9)*rate*minutes//6750
            if i==0 and arousal9<target: arousal9=min(target,arousal9+amount)
            if i==2 and arousal9>target: arousal9=max(target,arousal9-amount)
        if i==1:
            if gl_will>20: gl_will=max(0,gl_will-roll9(minutes,denom))
            if mood<80: mood=clamp(mood+roll9(num,1500))
        if i in (3,4) and gl_will<will_limit():
            gl_will=min(will_limit(),gl_will+roll9(minutes,denom))
        if i==4: mood=clamp(mood-roll9(num,1500 if mood>20 else 6000))

    def apply_face9(code):
        global clock,madeup,cosmetic9,note
        mins={0:5,2:3,3:5,4:10,6:10,7:10}[code]
        madeup=True
        cosmetic9=code
        wear13[11]={6:136,7:138,3:137,4:141}.get(code,139)
        clock+=mins
        gl_tick('makeup',mins)
        note="Макияж — "+styles9[code]

    def score_text9(vec):
        return "    ".join("%s %+.3f"%(arch_names[j],x/250.) for j,x in enumerate(vec) if x)

screen clothes9():
    modal True
    zorder 107
    style_prefix "edit"
    key "game_menu" action Hide("clothes9")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1190,666)
        vbox:
            spacing 15
            text "Гардероб и макияж   /   Girl Life" size 26 bold True
            hbox:
                spacing 20
                for c,group in enumerate(("Одежда","Обувь")):
                    vbox:
                        spacing 6
                        xsize 355
                        text group color "#91e3cc"
                        for j,item in enumerate(items9[c]):
                            if item:
                                textbutton (arch_names[j]+"  ·  "+item[0]) text_size 17 action Function(legacy13,c,j) sensitive wardrobe9[c]!=j
                        textbutton "Снять" action Function(legacy13,c,-1) sensitive wardrobe9[c]>=0
                vbox:
                    spacing 6
                    $ face=cosmetic9 if madeup else 1
                    text ("Макияж  ·  "+styles9[face]) color "#91e3cc" size 19
                    for code,nm in styles9.items():
                        if code!=1:
                            $ mins={0:5,2:3,3:5,4:10,6:10,7:10}[code]
                            textbutton (nm+"  ·  %d мин"%mins) text_size 17 sensitive (clock+mins<1440 and ((code==0 and face>1) or face<min(code,6))) action Function(apply_face9,code)
            text "За час до противодействия и естественного убывания" size 18 color "#91e3cc"
            for cause,vec in rates9():
                if any(vec):
                    text (reasons9[cause]+"    "+score_text9([60*x for x in vec])) size 16
            textbutton "Готово" action Hide("clothes9")

default grave9 = False
default service9 = 0
define choices9 = (
    ("dance","Танцевать вызывающе",15,0),
    ("tan","Солярий",30,1000),
    ("practice","Тренировка по чирлидингу",90,0),
    ("grave","Посетить кладбище",0,0),
    ("crypt","Подойти к склепу",15,0),
    ("vigil","Всенощное бдение",30,0),
    ("liturgy","Божественная литургия",60,0),
    ("pcs_piercings_nose","Пирсинг носа",5,5300),
    ("pcs_piercings_navel","Пирсинг пупка",5,8750),
    ("pcs_tattoos_arm","Татуировка на руке",60,9200))

init python:
    def lock9(key,mins,cost):
        if clock+mins>=1440: return "Слишком поздно"
        if key=='crypt' and not grave9: return "Сначала посетить кладбище"
        if key in ('vigil','liturgy') and service9==day: return "Уже была сегодня"
        if key=='vigil' and not ((day-1)%7==5 and 19<=clock//60<=22): return "Сб с 19 до 23"
        if key=='liturgy' and not ((day-1)%7==6 and 9<=clock//60<12): return "Вс с 9 до 12"
        if key=='dance' and gl_last<5: return "Нужно 5 сил"
        if key in external9: return "Уже есть"
        if cost>money: return "Нужно %d ₽"%cost
        return ""

    def scene9(key,title,mins,cost):
        global clock,money,gl_tan,gl_last,sweat,mood,service9,arousal9,grave9,note
        if lock9(key,mins,cost): return
        money-=cost
        clock+=mins
        grave9=key=='grave'
        note=title+"  ·  "+str(mins)+" мин"
        if key=='dance':
            gl_last-=5
            sweat=clamp(sweat+3)
            gl_gain("danc",1)
            mood=clamp(mood+5)
            event9(2,'tiny',title,lose=True)
            event9(0,'tiny',title)
        elif key=='tan':
            gl_tan=clamp(gl_tan+10)
            gl_gain('inhib',renpy.random.randint(0,2))
            event9(0,'tiny',title)
            worn=wardrobe9[:]
            global hidden13
            hidden13=True
            wardrobe9[:]=[-1,-1]
            gl_tick('',25)
            wardrobe9[:]=worn
            hidden13=False
            mins=5
        elif key=='practice':
            event9(1,'tiny',title)
        elif key in ('grave','crypt'):
            gl_tick("cheer12" if key=="practice" else "",mins)
            event9(4,'tiny' if key=='grave' else 'small',title,1)
            return
        elif key in ('vigil','liturgy'):
            service9=day
            service10(key)
            if key=='vigil': arousal9=max(0,min(150,arousal9+renpy.random.choice((-1,1))*renpy.random.randint(0,5)))
            mood=clamp(mood+(5 if key=='vigil' else 10)+(5 if active9()==2 else 0))
            event9(2,'small',title,1)
        elif key.startswith("pcs_"):
            external9[key]=1
            event9(3,'small' if key.endswith("nose") else 'tiny',title)
            if not key.endswith("navel"): event9(4,'tiny',title)
        gl_tick("cheer12" if key=="practice" else "",mins)

screen scenes9():
    modal True
    zorder 107
    style_prefix "edit"
    key "game_menu" action Hide("scenes9")
    add Solid("#071322ef")
    frame:
        align (0.5,0.5)
        xysize (1050,666)
        vbox:
            spacing 7
            text ("События    /    %s    %02d:%02d    /    %d ₽"%(weekdays[(day-1)%7],clock//60,clock%60,money)) size 24 bold True
            for key,ttl,mins,cost in choices9:
                $ reason=lock9(key,mins,cost)
                hbox:
                    textbutton ttl xsize 550 text_size 18 sensitive (not reason) action [Function(scene9,key,ttl,mins,cost),Hide("scenes9")]
                    text (reason or ("%d мин"%mins+("   ·   %d ₽"%cost if cost else ""))) size 17 yalign 0.5
            textbutton "Назад" action Hide("scenes9")
