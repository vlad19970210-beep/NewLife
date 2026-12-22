init python:
    def cloth16(j,w,h,cut=False):
        r=raw15[j]
        p="atelier/%d.png"%r[4]
        if len(r) < 6 or not renpy.loadable(p):
            return Fixed(Solid("#e6edf2"), xysize=(w, h))
        if cut:
            b=r[5]
            return Transform(Crop((b[0],b[1],b[2]-b[0],b[3]-b[1]),p),xysize=(w,h),fit="contain")
        return Transform(p,xysize=(w,h),fit="contain")

    def paper16(r,kind=None):
        c=r[10] if r[10]>=0 else (130,134,133,131)[city_id]
        o=[("atelier/%d.png"%(city_id+1),0,0)]
        for k,s in ((4,4),(5,5),(8,8),(7,7),(9,9),(6,6)):
            if r[s]>=0: o.append(("atelier/%d.png"%raw15[r[s]][4],0,0))
        if kind!="base":
            for s in (2,1,3,0):
                if r[s]>=0: o.append(("atelier/%d.png"%raw15[r[s]][4],0,0))
        if r[11]>=0: o.append(("atelier/%d.png"%raw15[r[11]][4],0,0))
        o.append(("atelier/%d.png"%raw15[c][4],0,0))
        return [(Transform(p,xysize=(316,580)),0,76) for p,x,y in o]

    # Canonical realistic renders (1152x1728 RGBA or 783x1728 precrop RGBA, clean pulled-back hair base).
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

    def pick_lingerie16(r):
        if r[4] in (160,) or r[5] in (161,):
            return "strappy_provocative"
        if r[4] in (156,) or r[5] in (157,):
            return "red_satin"
        if r[4] in (158,) or r[5] in (159,):
            return "white_delicate"
        if r[4] in (154,) or r[5] in (155,):
            return "black_lace"
        return start_lingerie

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
        if build != "medium" and shape == "hourglass":
            return build
        return shape

    def hero_displayable16(kind, hair=None, hstyle=None, eye=None, lip=None, build=None, shape=None, skin=None, lingerie=None, stockings=None):
        kind = kind or "skirt"
        hair = hair or hair_id
        hstyle = hstyle or hair_style
        eye = eye or eye_color
        lip = lip or lip_shape
        build = build or body_build
        shape = shape or body_shape
        skin = skin or skin_tone
        lingerie = start_lingerie if lingerie is None else lingerie
        stockings = start_stockings if stockings is None else stockings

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

    def hero_layers16(kind, hair=None, w=262, h=578, x=26, y=76, face_zoom=False, lingerie=None, stockings=None):
        comp = hero_displayable16(kind, hair=hair, lingerie=lingerie, stockings=stockings)
        if face_zoom:
            cropped = Crop((186, 0, 412, 620), comp)
            return [(Transform(cropped, xysize=(w, h), fit="contain"), x, y)]
        hz = _lookup_row(creator_heights, height_id)[3]
        sw = int(round(w * hz))
        sh = int(round(h * hz))
        sx = x + (w - sw) // 2
        sy = y + (h - sh)
        return [(Transform(comp, xysize=(sw, sh)), sx, sy)]

    def render16(r, kind=None):
        return hero_layers16(kind or look16(r), lingerie=pick_lingerie16(r), stockings=pick_stockings16(r))

    def studio16():
        r=wearing15()
        if underwear15:
            return render16(r,"base")
        if category15 in (11,12):
            j=r[category15-1]
            if j<0: j=139
            return [(cloth16(j,260,365,True),27,170)]
        return render16(r)

screen zoom16():
    modal True
    zorder 190
    key "game_menu" action Hide("zoom16")
    add Solid("#111a28fa")
    add Solid("#fffefe") pos (476,0) xysize (328,720)
    for pic,xx,yy in studio16():
        add Transform(pic,zoom=1.24) pos (int(640+(xx-157)*1.24),int((yy-76)*1.24))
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
        text ("Бельё: " + lingerie_label16(pick_lingerie16(wearing15()))) size 16 color "#ffb5ce"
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
    textbutton "×" pos (1200,12) action Hide("lineup16")
