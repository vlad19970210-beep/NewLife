# 0 outer, 1 top, 2 bottom, 3 dress, 4 briefs, 5 bra
default wear13 = [-1]*12
default favorites13 = [None,None,None]
default use13 = True
default memo13 = ""
default pending13 = -1
default hidden13 = False
define slots13 = ("Верхняя одежда","Верх","Низ","Платье","Трусы","Бюстгальтер","Чулки","Колготки","Обувь","Украшения","Причёска","Макияж")
define titles13 = ("Утренний поезд","У набережной","После концерта","Розовый глянец")
define notes13 = ("Блонд, коса и вязаный джемпер. Размер груди — 4.","Рыжее каре, светлый тренч и книга под рукой.","Розовые пряди, косуха и клетчатая юбка. Размер груди — 3.","Бимбо • Платиновый блонд и яркий макияж. Размер груди — 4.")
define tags13 = {"Bimbo":"Бимбо","Goth":"Готка","Punk":"Панк","Prep":"Выпендрёжница","Prude":"Скромница","Slut":"Шлюха","Domina":"Роковая","Alt":"Альт"}
init python:
    def start13():
        global madeup,cosmetic9,wear13,owned15,initial_wear171
        wear13=creator_outfit_wear(start_outfit, start_makeup)
        initial_wear171=tuple(wear13)
        activate13("")
        owned15=[j for j,r in enumerate(raw15) if not r[4] or j in wear13]

    def summary13():
        if worn46: return garment46(worn46)
        if not use13:
            return items9[0][wardrobe9[0]][0] if wardrobe9[0]>=0 else clothing[outfit][0]
        return " + ".join(pieces13[j][0] for j in wear13[:4] if j>=0)

    def flags13():
        return set(pieces13[j][3] for j in active_layers46()[:4] if j>=0 and pieces13[j][3])

    def outfit13():
        kind = pick_kind16(wear13)
        ling = pick_lingerie16(wear13)
        stock = pick_stockings16(wear13)
        inhibit_map = {"club_mini":45,"corset_mini":42,"bimbo_glam":32,"goth_lace":25,"skirt":20,"dress":22,"office_pencil":12,"plaid":15,"floral":10,"jeans":8,"sport_crop":18,"trench":5,"puffer":5,"hoodie":5,"base":45}
        qual_map = {"office_pencil":5,"trench":5,"bimbo_glam":5,"goth_lace":5,"club_mini":4,"corset_mini":5,"dress":4}
        v=dict(clothingworntype="layers",PCloQuality=qual_map.get(kind,4),PCloInhibit=inhibit_map.get(kind,15))
        if kind == "club_mini":
            v["PCloSlut"]=1; v["PCloStrip"]=1
        elif kind == "corset_mini":
            v["PCloSlut"]=1; v["PCloDomina"]=1; v["PCloStrip"]=1
        elif kind == "bimbo_glam":
            v["PCloBimbo"]=1
        elif kind == "goth_lace":
            v["PCloGoth"]=1; v["PCloAlt"]=1
        elif kind == "office_pencil":
            v["PCloPrep"]=1; v["PCloOffice"]=1
        elif kind == "trench":
            v["PCloPrep"]=1; v["PCloOffice"]=1
        elif kind == "sport_crop":
            v["PCloAlt"]=1
        elif kind == "dress":
            v["PCloDomina"]=1
        elif kind == "plaid":
            v["PCloAlt"]=1
        elif kind == "hoodie":
            v["PCloAlt"]=1; v["PCloPrude"]=1
        elif kind in ("floral","puffer"):
            v["PCloPrude"]=1
        if worn46:
            v=market_input46()
        if ling in ("strappy_provocative","black_lace"):
            v["PLingProvocative"]=1; v["PLingDomina"]=1
        elif ling == "red_satin":
            v["PLingProvocative"]=1
        if stock == "sheer_black":
            v["PStockingPrep"]=1; v["PStockingProvocative"]=1
        elif stock == "lace_garters":
            v["PStockingDomina"]=1; v["PStockingProvocative"]=1
        elif stock == "fishnet":
            v["PStockingAlt"]=1; v["PStockingProvocative"]=1
        elif stock == "white_thigh":
            v["PStockingAlt"]=1
        for tag in flags13(): v["PClo"+tag]=1
        if wear13[8]>=0 and wardrobe9[1]<0:
            v['shoeworntype']='studio'
            sh_tag = pieces13[wear13[8]][3]
            if sh_tag: v['PSho'+sh_tag]=1
        return v

    def choose13(j):
        global wear13
        slot=pieces13[j][1]
        if slot==3:
            wear13[1]=wear13[2]=-1
        elif slot in (1,2) and wear13[3]>=0:
            wear13[3]=-1
        if slot in (6,7): wear13[13-slot]=-1
        wear13[slot]=j
        activate13("Выбрано — "+pieces13[j][0].lower()+".",slot)

    def activate13(msg,slot=None):
        global worn46
        if slot is None or slot in (1,2,3): worn46=0
        global use13,memo13,outfit,cosmetic9,madeup
        if used301=="sanitary_pads" and wear13[4]!=used_slot301: clear301()
        look[5]=(5,2,2,4,0,3,5,2,1,5)[wear13[10]-126]
        if wear13[8]>=0: wardrobe9[1]=-1
        if wear13[11]>=0:
            cosmetic9=(6,3,7,2,2,6,3,7,2,3)[wear13[11]-136]
            madeup=True
        else:
            cosmetic9=1
            madeup=False
        wardrobe9[0]=-1
        outfit=0
        use13=True
        memo13=msg

    def remove13(slot):
        if slot not in (0,6,7,8,9,11) or wear13[slot]<0: return
        wear13[slot]=-1
        activate13("Снято — "+slots13[slot].lower()+".",slot)

    def save13(slot):
        global memo13
        if worn46: return
        favorites13[slot]=tuple(wear13)
        memo13="Комплект %d сохранён."%(slot+1)

    def restore13(slot):
        candidate = (initial_wear171 or creator_outfit_wear()) if slot<0 else favorites13[slot]
        if candidate:
            request_set171(candidate, "Стартовый комплект" if slot<0 else "Комплект %d"%(slot+1))

    def apply13():
        pass

    def portrait13(j,w,h):
        return Transform(hero_displayable16(start_outfit),xysize=(w,h),fit="contain")

define panels13 = [(418*j,0,418,941) for j in range(4)]
init python:
    def legacy13(c,j):
        global use13,outfit,worn46
        if c==0: worn46=0
        wardrobe9[c]=j
        if c==1 and j>=0: wear13[8]=-1
        if c==0:
            use13=False
            outfit=0

define base_looks15 = ((4,4,0),(3,0,1),(1,2,4),(6,5,3))
init python:
    def size14():
        return None

    def origin14(i):
        global city_id
        city_id = i
