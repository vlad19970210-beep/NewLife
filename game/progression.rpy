default gl_level = {}
# 150 units per XP allow exact sharing among 1, 2, 3 or 5 attributes.
default skill_carry26 = {}
default skill_losses26 = []
default gl_points = {}
default gl_used = {}
default gl_done = {}
default gl_group = "Основа"
default gl_pick = "stren"
default gl_message = "Выбери показатель. Тренировка даёт опыт, испытание проверяет итоговое значение."
default gl_last = 0
default gl_will = 0
default gl_sleep = 100
default gl_pain = 0
default gl_skin = 75
default gl_hair = 75
default gl_teeth = 75
default gl_tan = 0
default gl_will_count = 0
default gl_fit = 0
default gl_will_bonus = 0
define gl_passive = {"run":"run","heels":"heels","makeup":"makupskl","dance":"danc","snap":"photoskl","work":"servng","desk":"compskl","talk":"humint","speech":"perform","think":"sprt","study":"intel","flirt":"humint","care":"medcn"}
define gl_parts = ("Блок","Приём","Подача","Пас","Атака")
init python:
    def migrate_skills26():
        # Add missing keys only. Never recalculate an old character from a profile.
        for k in gl_names:
            if k not in gl_level:
                gl_level[k]=0
                gl_used[k]=day

    config.after_load_callbacks.append(migrate_skills26)

    def skill_days26(k):
        if base(k)<=0: return None
        span=max(2,102-base(k))
        return max(0,span-max(0,day-gl_used.get(k,1)))

    def skill_effort26(k):
        return 20-rating(k)//25 if k=="skng" else 20

    def gl_start():
        global gl_level,gl_last,gl_will
        global mood,profile_traits,past9
        past9=[tuple(inclinations)]*7
        profile_traits=dict(source_traits[persona])
        gl_level={k:city_profiles[persona].get(k,0) for k in gl_names}
        mood=city_profiles[persona]["mood"]
        gl_last=stam_limit()
        gl_will=will_limit()

    def base(k):
        return gl_level[k]

    def set_base(k,n):
        gl_level[k]=min(50 if k=='stren_plus' else 100,max(0,n))

    def vparts():
        h=int(traits[0][1][look[0]].split()[0])
        return tuple((base('vball')+(rating(a)+rating(b))//2)//2+extra+effect9("revealing_sports") for a,b,extra in (("vital","react",h-170),("agil","react",0),("stren","prcptn",0),("agil","prcptn",0),("stren","vital",0)))

    def rating(k):
        return max(0,raw9(k)+mod9(k))

    def raw9(k):
        n=base(k)
        if k=='stren': return max(1,n+base('stren_plus'))
        if k in gl_attr: return max(0 if k in ('stren_plus','butt_tr') else 1,n)
        if k=='pool': return (3*n+rating('intel'))//4
        if k=='inhib': return n
        if k=='mdlng': return (3*n//2+(rating('agil')+rating('vital'))//4)//2
        if k=='vball': return max(0,sum(vparts())//5)
        linked=gl_inputs[k]
        return (n+sum(rating(a) for a in linked)//len(linked))//2

    def hp_limit(): return 10*rating("vital")+5*rating("stren")
    def stam_limit():
        return (30*(2*rating("vital")+rating("agil")+rating("stren"))+1000)//13
    def will_limit(): return min(150,max(50,city_profiles[persona]["willpowermax"])+gl_will_bonus)
    def cafe_tips():
        t=sum(renpy.random.randint(1,125) for _ in range(4))+appearance()-100+rating("servng")
        t=int(round(t * archetype_pay_mult("tips") * location_dresscode_check("cafe")["pay_mult"]))
        if t<100: return 110-renpy.random.randint(0,20)
        if t>750: return 760-renpy.random.randint(0,20)
        return t
    def appearance():
        makeup=5+rating("makupskl")//5 if madeup else 0
        if madeup and cosmetic9==6 and active9()==0: makeup+=inclinations[0]//25000
        if madeup and cosmetic9==7: makeup+=rating("makupskl")//10-5
        fbonus = check_full_set_bonus()["appearance_bonus"]
        return clamp(50+effect9("appearance")+makeup+fbonus+(0 if worn46 else outfit*2)+(gl_skin+gl_hair+gl_teeth-225)//12+gl_tan//20-max(0,sweat-35)//5-looks38())

    def dimensions():
        h=int(traits[0][1][look[0]].split()[0])
        return "Рост %d см   ·   Привлекательность %d / 100"%(h,appearance())

    def threshold(n): return 1+146*n*n//91 if n>=0 else 0
    def costxp(k): return threshold(base(k))-threshold(base(k)-1)
    def atcap(k): return base(k)>=(50 if k=="stren_plus" else 100)
    def grant(k,points):
        gl_used[k]=day
        remaining=gl_points.get(k,0)+points
        while not atcap(k) and remaining>=costxp(k):
            remaining-=costxp(k)
            set_base(k,base(k)+1)
        gl_points[k]=0 if atcap(k) else remaining

    def gl_gain(k,amount):
        if amount<=0: return 0
        if k=="inhib":
            grant(k,amount)
            return amount
        lack = max(0, (48-gl_sleep)//2)
        factor=(100 if lack>=20 else 200 if lack>=10 else 300 if lack>=5 else 360 if lack>=2 else 400)
        if gl_last<=0: factor=factor//2
        elif gl_last<stam_limit()//5: factor=factor*3//4
        amount=max(1,amount*factor//400)
        if gl_pain>=50: amount=max(1,amount*3//4)
        grant(k,amount)
        if k in gl_skill and k!='inhib':
            links=gl_deps[k]
            # Repeated inputs weight performance, not the share of training XP.
            for a in links:
                total=skill_carry26.get(a,0)+amount*60//len(links)
                whole,fraction=divmod(total,150)
                grant(a,whole)
                skill_carry26[a]=0 if atcap(a) else fraction
        return amount

    def gl_tick(key,mins,before10=None):
        global gl_last,gl_sleep,gl_will,gl_pain,gl_skin,gl_hair,gl_teeth,gl_tan
        food_tick31(key,mins)
        responses37(mins)
        reader_tick38(mins)
        expire38()
        wear_tick301(key,mins)
        if before10 is None: before10=snap10()
        global sleep_minutes10
        loss10,sleep_minutes10=divmod(sleep_minutes10+mins,10)
        gl_sleep=clamp(gl_sleep-loss10)
        if key in gl_passive: gl_gain(gl_passive[key],12)
        if gl_last==0 and mins>0: gl_pain=clamp(gl_pain+10)
        if key in ("rest","sit"):
            gl_pain=clamp(gl_pain-15)
            gl_will=min(will_limit(),gl_will+20)
        if key in ("study","think"): gl_will=max(0,gl_will-5)
        if key=="walk": gl_tan=clamp(gl_tan+4)
        if key=="wash": gl_hair=gl_teeth=100
        if key=="care": gl_skin=clamp(gl_skin+15)
        if key=="eat": gl_teeth=clamp(gl_teeth-6)
        biotick(key,mins)
        advance9(mins)
        mindtick(key,mins,before10)

    def gl_reset():
        global gl_last,gl_sleep,gl_will,gl_pain,gl_skin,gl_hair,gl_teeth,gl_tan
        gl_sleep=100
        gl_last=stam_limit()
        gl_will=will_limit()
        gl_pain=clamp(gl_pain-30)
        gl_skin=clamp(gl_skin-4)
        gl_hair=clamp(gl_hair-12)
        gl_teeth=clamp(gl_teeth-10)
        gl_tan=clamp(gl_tan-1)
        for k in gl_names:
            if skill_days26(k)==0:
                skill_losses26.insert(0,(day,k,base(k)))
                del skill_losses26[30:]
                skill_carry26.pop(k,None)
                set_base(k,base(k)-1)
                gl_used[k]=day
                gl_points[k]=0

    def gl_choose(group,k):
        global gl_group,gl_pick
        gl_group,gl_pick=group,k

    def exam_title(k):
        if k=="pool":
            high=10+2*min(9,rating(k)//10)
            return "Пройти испытание  ·  1 000 ₽  ·  шанс %.1f%%"%(100*(high-10)/(high+1))
        return "Пройти испытание   ·   +%d ₽"% (rating(k)*2)

    def academy_limit(k,exam):
        if clock>1350: return "Слишком поздно"
        if exam and gl_done.get(k)==day: return "Уже пройдено сегодня"
        if not exam and atcap(k): return "Достигнут предел"
        if gl_last<skill_effort26(k): return "Отдохни дома"
        if water<10 or fullness<8: return "Нужны вода и еда"
        if exam and gl_will<5: return "Восстанови решимость"
        return ""

    def academy_action(k,exam):
        global gl_last,gl_message,gl_will,mood,money,water,fullness,clock,sweat,note,gl_pain
        global gl_fit,gl_will_count,gl_will_bonus
        if academy_limit(k,exam): return
        before10=snap10()
        score=rating(k)
        start=base(k)
        physical=k=="skng" or gl_group in ("Единоборства","Спорт","Танцы") or k in ("stren","stren_plus","agil","butt_tr","vital")
        if physical:
            sweat=clamp(sweat+6)
        clock+=60
        water-=8
        fullness-=6
        if exam:
            gl_done[k]=day
            gl_will-=5
            gl_will_count+=1
            if gl_will_count>=20:
                gl_will_count-=20
                gl_will_bonus+=1
            award=score*2
            money+=award
            outcome="Результат %d. Награда %d ₽."%(score,award)
        else:
            outcome="Тренировка."
        if exam and k in gl_rewards:
            target,title,div=gl_rewards[k]
            bonus=score//div
            if target=="money": money+=bonus
            if target=="mood": mood=clamp(mood+bonus)
            outcome+=" %s %d."%(title,bonus)
        if exam and k=="pool":
            roll=renpy.random.randint(0,10+2*min(9,score//10))
            money-=award
            money+=1000 if roll>10 else 0
            outcome="Бросок %d. "%roll+("Победа, +1 000 ₽." if roll>10 else "Партия проиграна.")
        if exam and k=="sewng":
            gl_fit=max(gl_fit,score//5)
            outcome+=" Подгонка −%d к порогу."%gl_fit
        if exam and k in ("jab","punch","kick","def","wrstlng"):
            combat=sum(rating(x) for x in ("jab","punch","kick","def","wrstlng"))//5
            mood=clamp(mood+combat//10)
            outcome+=" Спарринг %d."%combat
        if exam and k in ("vokal","instrmusic","musicprod","songwrit","perform","mdlng"):
            bonus=score*2 if k=="mdlng" else sum(rating(x) for x in ("vokal","instrmusic","musicprod","songwrit","perform"))//2
            money+=bonus
            outcome+=" Премия %d ₽."%bonus
        gained=gl_gain(k,(35 if exam else 90)*focus10()//100)
        gl_last-=skill_effort26(k)
        gl_tick("exam10" if exam else "practice10",60,before10)
        gl_message="%s %s Опыт +%d. Уровень %d → %d."%(gl_names[k]+".",outcome,gained,start,base(k))
        note=gl_message
