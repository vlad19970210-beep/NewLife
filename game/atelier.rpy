define coords16 = (
 (),
 ((15,27,296,275),(387,7,175,303),(636,24,296,276),(948,24,300,275),
 (12,333,299,282),(325,332,292,286),(688,317,192,305),(966,317,260,305),
 (11,645,297,286),(316,635,308,298),(630,643,308,291),(1006,633,182,309),
 (12,946,295,307),(316,959,307,286),(630,957,304,289),(946,948,301,298)),
 ((47,7,227,320),(364,8,194,318),(620,10,280,318),(937,12,249,312),
 (28,340,270,357),(347,335,232,362),(683,342,164,353),(989,339,174,355),
 (18,727,293,222),(326,722,273,230),(613,720,295,235),(925,725,288,228),
 (40,962,244,320),(328,962,271,321),(673,964,183,318),(937,961,264,324)),
 ((16,19,244,309),(294,35,236,288),(553,16,260,311),(828,23,250,302),
 (16,347,247,310),(305,374,212,267),(559,346,242,315),(854,357,197,288),
 (72,670,141,374),(337,670,147,375),(587,670,182,376),(857,668,185,378),
 (34,1052,216,392),(334,1052,151,391),(596,1051,163,391),(874,1051,148,391)),
 ((26,49,265,261),(350,35,245,268),(697,4,172,307),(964,63,265,243),
 (33,352,247,271),(358,333,226,291),(652,360,267,252),(963,354,272,264),
 (20,674,274,248),(385,630,172,309),(653,636,258,300),(945,638,299,289),
 (6,1011,303,221),(323,957,293,285),(693,940,180,302),(1004,936,184,309)),
 tuple((x,y,302,h) for y,h in ((55,239),(355,235),(638,270),(950,271)) for x in (11,323,633,940)),
 tuple((x,y,151,h) for y,h in ((5,352),(365,352),(725,356),(1090,355)) for x in (77,343,601,856)),
 tuple((x,y,w,312) for y in (5,327,650,974) for x,w in ((6,247),(258,229),(492,233),(731,233),(968,245))))
define lookup16 = ((1,4,5,6,7,8,9,10,11,12,13),(3,0,1,2,3,4,5,6,7,3,4),(2,10,11,12,13,14,10,8,12,15,14),(2,2,3,4,5,6,7,3,4,0,1),(5,2,3,4,5,6,2,3,1,7,6),(5,10,11,12,13,14,10,11,9,15,14),(3,10,11,12,13,9,8,14,12,15,13),(6,0,1,2,3,4,5,2,6,7,4),(6,8,9,10,11,12,8,13,14,15,15),(4,0,1,2,3,4,5,6,7,8,9),(4,10,11,12,15,13,15,11,14,10,13),(7,0,1,2,3,4,5,6,7,8,9),(7,10,11,12,13,14,15,16,17,18,19))
define base16 = ((1,0),(1,1),(1,2),(1,3),(2,0),(2,1),(2,8),(2,9),(3,8),(3,9),(1,14),(1,15),(5,0),(5,1),(5,8),(5,9))
init python:
    def reference16(j):
        if j<16: return base16[j]
        k,t=raw15[j][1:3]
        return lookup16[k][0],lookup16[k][1+t]
    def cloth16(j,w,h,cut=False):
        if j<146:
            a,b=reference16(j)
            x,y,cw,ch=coords16[a][b]
            path="catalog171/%d.webp"%a
            if not renpy.loadable(path):
                return Text(raw15[j][0],size=12,color="#152732")
            crop=Crop((x//2,y//2,cw//2,ch//2),path)
            hue={34:45,35:-35,41:18,42:-25,43:58,45:125,52:-31,53:73,54:93,55:135,61:40,62:-40,65:56,71:35,72:-37,75:65,81:90,83:-60,85:60,92:40,95:25,101:30,105:-18,122:50,124:65,125:48}.get(j,0)
            return Transform(crop,xysize=(w,h),fit="contain",matrixcolor=HueMatrix(hue) if hue else None)
        slot=pieces13[j][1]
        r=[-1]*12
        r[slot]=j
        if slot in (4,5):
            path=fitted_lingerie16[("hourglass",lingerie_part171(j))][0]
        elif slot==6:
            path=fitted_stockings16[("hourglass",pick_stockings16(r))]
        else:
            path=fitted_outfits16[("hourglass",pick_kind16(r))][0]
        if not renpy.loadable(path):
            return Text(raw15[j][0],size=12,color="#152732")
        y,ch=((280,620),(300,445),(655,600),(275,900),(650,318),(330,295),(750,935))[slot]
        return Transform(Crop((96,y,590,ch),path),xysize=(w,h),fit="contain")

    looks16 = {
        "skirt":         ("art/new_outfits/pink_jacket_skirt.png",              "art/new_masks/mask_skirt.png",                    184),
        "jeans":         ("art/new_outfits/pink_jeans.png",                     "art/new_masks/mask_jeans.png",                    184),
        "dress":         ("art/new_outfits/pink_dress.png",                     "art/new_masks/mask_dress.png",                    184),
        "trench":        ("art/new_outfits/fit_medium_trench.webp",             "art/new_masks/mask_fit_medium_trench.webp",       0),
        "puffer":        ("art/new_outfits/fit_medium_puffer.webp",             "art/new_masks/mask_fit_medium_puffer.webp",       0),
        "hoodie":        ("art/new_outfits/fit_medium_hoodie.webp",             "art/new_masks/mask_fit_medium_hoodie.webp",       0),
        "floral":        ("art/new_outfits/fit_medium_floral.webp",             "art/new_masks/mask_fit_medium_floral.webp",       0),
        "plaid":         ("art/new_outfits/fit_medium_plaid.webp",              "art/new_masks/mask_fit_medium_plaid.webp",        0),
        "club_mini":     ("art/new_outfits/fit_medium_club_mini.webp",          "art/new_masks/mask_fit_medium_club_mini.webp",    0),
        "corset_mini":   ("art/new_outfits/fit_medium_corset_mini.webp",        "art/new_masks/mask_fit_medium_corset_mini.webp",  0),
        "bimbo_glam":    ("art/new_outfits/fit_medium_bimbo_glam.webp",         "art/new_masks/mask_fit_medium_bimbo_glam.webp",   0),
        "goth_lace":     ("art/new_outfits/fit_medium_goth_lace.webp",          "art/new_masks/mask_fit_medium_goth_lace.webp",    0),
        "office_pencil": ("art/new_outfits/fit_medium_office_pencil.webp",      "art/new_masks/mask_fit_medium_office_pencil.webp",0),
        "sport_crop":    ("art/new_outfits/fit_medium_sport_crop.webp",         "art/new_masks/mask_fit_medium_sport_crop.webp",   0),
        "base":          ("art/new_bodies/pink_base.png",                       "art/new_masks/mask_base.png",                     184),
    }

    # Dedicated body-adapted outfits, lingerie, and stockings (783x1728 RGBA .webp + skin masks) for all 10 shapes & 4 builds.
    fitted_bodies16 = (
        "hourglass", "model", "pear", "inv_triangle", "rectangle",
        "soft_fem", "sport_v", "petite", "wide_hips", "lush",
        "slim", "medium", "athletic", "curvy",
    )
    fitted_kinds16 = (
        "skirt", "jeans", "dress", "trench", "puffer", "hoodie", "floral", "plaid",
        "club_mini", "corset_mini", "bimbo_glam", "goth_lace", "office_pencil", "sport_crop",
    )
    fitted_lingerie_kinds16 = ("black_lace", "red_satin", "white_delicate", "strappy_provocative")
    fitted_stocking_kinds16 = ("sheer_black", "fishnet", "lace_garters", "white_thigh")

    fitted_outfits16 = {}
    fitted_lingerie16 = {}
    fitted_stockings16 = {}
    for _bk in fitted_bodies16:
        for _ok in fitted_kinds16:
            if _bk == "medium" and _ok in ("skirt", "jeans", "dress"):
                continue
            fitted_outfits16[(_bk, _ok)] = (
                "art/new_outfits/fit_%s_%s.webp" % (_bk, _ok),
                "art/new_masks/mask_fit_%s_%s.webp" % (_bk, _ok),
            )
        for _lk in fitted_lingerie_kinds16:
            fitted_lingerie16[(_bk, _lk)] = (
                "art/new_lingerie/ling_%s_%s.webp" % (_bk, _lk),
                "art/new_masks/mask_ling_%s_%s.webp" % (_bk, _lk),
            )
        for _sk in fitted_stocking_kinds16:
            fitted_stockings16[(_bk, _sk)] = "art/new_stockings/stock_%s_%s.webp" % (_bk, _sk)

    def pick_kind16(r):
        # Dresses (slot 3)
        if r[3] >= 0:
            if r[3] == 146: return "club_mini"
            if r[3] == 149: return "bimbo_glam"
            if r[3] == 150: return "goth_lace"
            if r[3] in (4, 46, 49, 54, 55):
                return "floral"
            return "dress"
        # Provocative / archetype top & bottom combos
        if r[1] in (147, 168) or r[2] == 148:
            return "corset_mini"
        if r[0] == 167 or r[2] == 151:
            return "office_pencil"
        if r[1] in (152, 169) or r[2] == 153:
            return "sport_crop"
        if r[1] == 166:
            return "plaid"
        # Outerwear (slot 0)
        if r[0] >= 0:
            if r[0] in (1, 18, 20, 23, 24, 25):
                return "trench"
            if r[0] in (0, 3, 16, 19, 21):
                return "puffer"
            if r[0] in (2, 17, 22):
                if r[2] >= 0 and raw15[r[2]][1] == 6:
                    return "jeans"
                return "skirt"
        # Bottoms: pants/jeans or skirts (slot 2)
        if r[2] >= 0:
            if raw15[r[2]][1] == 6:
                if r[2] == 77 or r[1] in (10, 11, 29, 34):
                    return "hoodie"
                if r[2] in (9, 78, 80, 84, 85):
                    return "trench"
                return "jeans"
            else:
                if r[2] in (7, 42):
                    return "skirt"
                return "plaid"
        # Tops only (slot 1)
        if r[1] >= 0:
            if r[1] in (10, 11, 29, 34):
                return "hoodie"
            if r[1] in (28, 30, 35):
                return "plaid"
            return "jeans"
        return "base"

    def lingerie_part171(j):
        if j in (154,155,58,68,63,73): return "black_lace"
        if j in (156,157,60,71): return "red_satin"
        if j in (158,159,64,69): return "white_delicate"
        if j in (160,161): return "strappy_provocative"
        return "pink_basic"

    def pick_lingerie16(r):
        return lingerie_part171(r[4])

    def underwear_render171(r):
        return (lingerie_part171(r[4]),lingerie_part171(r[5]))

    def pick_stockings16(r):
        if r[6] == 162: return "sheer_black"
        if r[6] == 163: return "fishnet"
        if r[6] == 164: return "lace_garters"
        if r[6] == 165: return "white_thigh"
        if r[6] >= 0:
            nm = raw15[r[6]][0].lower()
            if "сетк" in nm or "паутин" in nm: return "fishnet"
            if "круж" in nm or "швом" in nm or "графит" in nm: return "sheer_black"
            if "розов" in nm or "сердеч" in nm or "горох" in nm: return "white_thigh"
            return "sheer_black"
        if r[7] >= 0:
            nm = raw15[r[7]][0].lower()
            if "сетк" in nm: return "fishnet"
            return "sheer_black"
        return "none"

    def look16(r):
        return pick_kind16(r)

    def _hair_matrix16(hid):
        row = _lookup_row(creator_hairs, hid)
        tint, br, ct, sat = row[3], row[4], row[5], row[6]
        if tint is None and br == 0.0 and ct == 1.0 and sat == 1.0:
            return None
        m = IdentityMatrix()
        if tint is not None:
            m = m * TintMatrix(tint)
        if sat != 1.0:
            m = m * SaturationMatrix(sat)
        if ct != 1.0:
            m = m * ContrastMatrix(ct)
        if br != 0.0:
            m = m * BrightnessMatrix(br)
        return m

    def _skin_matrix16(skid):
        row = _lookup_row(creator_skins, skid)
        tint, br, sat = row[3], row[4], row[5]
        if tint is None and br == 0.0 and sat == 1.0:
            return None
        m = IdentityMatrix()
        if tint is not None:
            m = m * TintMatrix(tint)
        if sat != 1.0:
            m = m * SaturationMatrix(sat)
        if br != 0.0:
            m = m * BrightnessMatrix(br)
        return m

    def _active_body_key16(build, shape):
        # 4 builds x 10 shapes map onto 13 active asset sets (14 on disk):
        # "medium" is the canonical baseline build whose anatomy matches "hourglass"
        # (kept on disk for legacy/direct lookups). When build != "medium" and
        # shape == "hourglass", dedicated build assets (slim/athletic/curvy) are used;
        # otherwise the selected shape's assets are used with proportional bxzoom.
        if build != "medium" and shape == "hourglass":
            return build
        return shape

    def hero_displayable16(kind, hair=None, hstyle=None, eye=None, lip=None, build=None, shape=None, skin=None, lingerie=None, stockings=None, wear=None, prefer_creator_hair=False):
        kind = kind or "skirt"
        if wear is not None and visual18_can_render(wear, underwear_only=(kind == "base")):
            return visual18_displayable(wear, hair=hair, hstyle=hstyle, eye=eye, lip=lip, build=build, shape=shape, skin=skin, underwear_only=(kind == "base"), prefer_creator_hair=prefer_creator_hair)
        hair = hair or hair_id
        hstyle = hstyle or hair_style
        eye = eye or eye_color
        lip = lip or lip_shape
        build = build or body_build
        shape = shape or body_shape
        skin = skin or skin_tone
        lingerie = start_lingerie if lingerie is None else lingerie
        stockings = start_stockings if stockings is None else stockings

        # Both halves use the same pose, skin, head and body measurements.
        if isinstance(lingerie,tuple):
            bottom,top = lingerie
            if kind=="base" and top!=bottom:
                args=(kind,hair,hstyle,eye,lip,build,shape,skin)
                upper=hero_displayable16(*args,lingerie=top,stockings=stockings)
                lower=hero_displayable16(*args,lingerie=bottom,stockings=stockings)
                return Composite((783,1728),(0,0),Crop((0,0,783,645),upper),
                                 (0,645),Crop((0,645,783,1083),lower))
            lingerie=bottom
        build_row = _lookup_row(creator_builds, build)
        shape_row = _lookup_row(creator_shapes, shape)
        active_bk = _active_body_key16(build, shape)
        x0 = 184
        is_precrop = False

        if kind == "base":
            if lingerie != "pink_basic" and (active_bk, lingerie) in fitted_lingerie16:
                bpath, mpath = fitted_lingerie16[(active_bk, lingerie)]
                is_precrop = True
                bxzoom = 1.0 if (build == "medium" or shape == "hourglass") else (0.94 if build == "slim" else (1.01 if build == "athletic" else 1.08))
                byzoom = 1.0
            elif build != "medium" and shape == "hourglass":
                bpath, mpath = build_row[3], build_row[4]
                bxzoom, byzoom = 1.0, 1.0
            else:
                bpath, mpath = shape_row[2], shape_row[3]
                is_precrop = True
                bxzoom = 1.0 if build == "medium" else (0.94 if build == "slim" else (1.01 if build == "athletic" else 1.08))
                byzoom = 1.0
        else:
            fit_kind = kind if kind in fitted_kinds16 else "skirt"
            if build != "medium" and shape == "hourglass" and (build, fit_kind) in fitted_outfits16:
                bpath, mpath = fitted_outfits16[(build, fit_kind)]
                is_precrop = True
                bxzoom, byzoom = 1.0, 1.0
            elif (shape, fit_kind) in fitted_outfits16:
                bpath, mpath = fitted_outfits16[(shape, fit_kind)]
                is_precrop = True
                bxzoom = 1.0 if build == "medium" else (0.94 if build == "slim" else (1.01 if build == "athletic" else 1.08))
                byzoom = 1.0
            else:
                bpath, mpath, x0 = looks16.get(kind, looks16["skirt"])
                is_precrop = (x0 == 0)
                if is_precrop:
                    x0 = 184
                bxzoom = build_row[5] * shape_row[4]
                byzoom = shape_row[5]

        base_crop = bpath if is_precrop else Crop((x0, 0, 783, 1728), bpath)
        mask_crop = mpath if is_precrop else Crop((x0, 0, 783, 1728), mpath)
        smat = _skin_matrix16(skin)
        if smat is not None:
            skin_layer = AlphaMask(Transform(base_crop, matrixcolor=smat), mask_crop)
            body_comp = Composite((783, 1728), (0, 0), base_crop, (0, 0), skin_layer)
        else:
            body_comp = base_crop

        # Layer stockings overlay cleanly onto legs (masked by outfit's skin mask when clothed so boots/skirts/pants are never covered!)
        if stockings and stockings != "none" and (active_bk, stockings) in fitted_stockings16:
            stock_path = fitted_stockings16[(active_bk, stockings)]
            stock_disp = stock_path if kind == "base" else AlphaMask(stock_path, mask_crop)
            body_comp = Composite((783, 1728), (0, 0), body_comp, (0, 0), stock_disp)

        # Split at neck y=264 so proportional tweaks scale torso & legs while head/face stays 100% undistorted
        args = []
        if abs(bxzoom - 1.0) > 0.004 or abs(byzoom - 1.0) > 0.004:
            lower = Crop((0, 264, 783, 1464), body_comp)
            lx = int(round((783.0 - 783.0 * bxzoom) * 0.5))
            args.extend([(lx, 264), Transform(lower, xzoom=bxzoom, yzoom=byzoom)])
            args.extend([(0, 0), Crop((0, 0, 783, 272), body_comp)])
        else:
            args.extend([(0, 0), body_comp])

        # Eye color overlay
        erow = _lookup_row(creator_eyes, eye)
        if erow[3]:
            args.extend([(erow[4] - x0, erow[5]), erow[3]])

        # Lip shape overlay
        lrow = _lookup_row(creator_lips, lip)
        if lrow[2]:
            args.extend([(lrow[3] - x0, lrow[4]), lrow[2]])

        # Hair style + color overlay (all 10 hairstyles x 8 colors)
        if hstyle == "long_straight" and hair == "pink":
            args.extend([(407 - x0, 48), "art/new_hair/style_long_straight_pink.png"])
        else:
            hrow = _lookup_row(creator_hairstyles, hstyle)
            hmat = _hair_matrix16(hair)
            hdisp = Transform(hrow[3], matrixcolor=hmat) if hmat is not None else hrow[3]
            args.extend([(hrow[4] - x0, hrow[5]), hdisp])

        return Composite((783, 1728), *args)

    def hero_layers16(kind, hair=None, w=256, h=558, x=29, y=72, face_zoom=False, lingerie=None, stockings=None, wear=None, prefer_creator_hair=False):
        comp = hero_displayable16(kind, hair=hair, lingerie=lingerie, stockings=stockings, wear=wear, prefer_creator_hair=prefer_creator_hair)
        if face_zoom:
            cropped = Crop((186, 0, 412, 620), comp)
            return [(Transform(cropped, xysize=(w, h), fit="contain"), x, y)]
        # Enforce exact native canvas aspect ratio (783:1728) centered horizontally & anchored to floor
        native_aspect = 783.0 / 1728.0
        hz = _lookup_row(creator_heights, height_id)[3]
        fit_h = min(float(h), float(w) / native_aspect)
        sh = int(round(fit_h * (hz / 1.06)))
        sw = int(round(sh * native_aspect))
        sx = x + (w - sw) // 2
        sy = y + (h - sh)
        return [(Transform(comp, xysize=(sw, sh)), sx, sy)]

    def render16(r, kind=None):
        return hero_layers16(kind or look16(r), lingerie=underwear_render171(r), stockings=pick_stockings16(r), wear=r)

    def studio16():
        r=wearing15()
        if underwear15:
            return render16(r,"base")
        if category15 in (11,12):
            return hero_layers16(look16(r),face_zoom=True,w=260,h=365,x=27,y=170,wear=r)
        return render16(r)

screen zoom16():
    modal True
    zorder 190
    key "game_menu" action Hide("zoom16")
    add Solid("#111a28fa")
    add Solid("#fffefe") pos (476,0) xysize (328,720)
    for pic,xx,yy in studio16():
        add Transform(pic,zoom=1.26) pos (int(640+(xx-157)*1.26),int((yy-68)*1.26))
    vbox:
        pos (56,96)
        spacing 10
        text chosen_name() size 30 bold True color "#f2dfcc"
        text ("%d лет  ·  %s" % (years, origins[city_id][0])) size 17 color "#a6bbc9"
        text ("Рост: " + height_label16()) size 16 color "#efebe8"
        text ("Телосложение: " + build_label16()) size 16 color "#efebe8"
        text ("Форма тела: " + shape_label16()) size 16 color "#efebe8"
        text ("Тон кожи: " + skin_label16()) size 16 color "#efebe8"
        text ("Причёска: " + hairstyle_label16()) size 16 color "#91e3cc"
        text ("Цвет волос: " + hair_label16()) size 16 color "#91e3cc"
        text ("Глаза: " + eye_label16()) size 16 color "#efebe8"
        text ("Губы: " + lip_label16()) size 16 color "#efebe8"
        text ("Макияж: " + creator_makeups[start_makeup][0]) size 16 color "#efebe8"
        text ("Бельё: " + (lingerie_label16(pick_lingerie16(wearing15())) if len(set(underwear_render171(wearing15())))==1 else "Смешанный комплект")) size 16 color "#ffb5ce"
        text ("Чулки: " + stockings_label16(pick_stockings16(wearing15()))) size 16 color "#ffb5ce"
    vbox:
        pos (862,100)
        spacing 14
        text "Детали образа" size 27 color "#aaf1dc"
        for j in wearing15():
            if j>=0:
                text raw15[j][0] size 18 color "#efebe8"
        textbutton "К примерке" action Hide("zoom16") style "studio_button" text_style "studio_button_text"

screen lineup16():
    modal True
    zorder 200
    key "game_menu" action Hide("lineup16")
    add Solid("#111a28")
    if renpy.loadable("atelier/8.png"):
        add Transform("atelier/8.png",xysize=(1080,720)) pos (100,0)
    else:
        add Transform(hero_displayable16(cur_o16(),wear=wearing15()),xysize=(316,698)) pos (482,11)
        text "Предпросмотр образа" pos (40,28) size 24 color "#aaf1dc"
    textbutton "×" pos (1200,12) action Hide("lineup16")
