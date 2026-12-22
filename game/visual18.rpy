# NewLife visual-0.18 — Independent Per-Item Layered Wardrobe Renderer (Stage 1 Prototype)
# Zone: visualization only. Does NOT modify raw15, wardrobe171, archetypes, economy, or saves.

init -1 python:
    # Stage 1 prototype item registry: maps raw15[j] index -> independent RGBA layer metadata.
    # Assets live in:
    #   game/art/v18_items/<body_key>_<code>.webp  (783x1728 RGBA, aligned to canonical pose)
    #   game/art/v18_aux/<body_key>_hands.webp     (foreground hands)
    #   game/art/v18_aux/<body_key>_chest.webp     (bare upper-chest patch for low-cut tops/dresses)
    #   game/art/v18_aux/<body_key>_thigh.webp     (bare upper-thigh patch for ultra-mini hems)
    #   game/art/v18_aux/<body_key>_occ_<a0|a1>_<none|hips|legs>.webp (base-body occlusion masks)
    V18_ITEMS = {
        # 3 Jackets (slot 0)
        1:   {"code": "j001", "slot": 0, "subtype": "jacket", "sleeves": True},   # Тренч
        2:   {"code": "j002", "slot": 0, "subtype": "jacket", "sleeves": True},   # Косуха
        3:   {"code": "j003", "slot": 0, "subtype": "jacket", "sleeves": True},   # Пуховик голубой
        # 3 Tops (slot 1)
        11:  {"code": "j011", "slot": 1, "subtype": "top",    "sleeves": True,  "tuck": False, "low_cut": False}, # Худи
        30:  {"code": "j030", "slot": 1, "subtype": "top",    "sleeves": True,  "tuck": True,  "low_cut": False}, # Рубашка
        147: {"code": "j147", "slot": 1, "subtype": "top",    "sleeves": False, "tuck": True,  "low_cut": True},  # Корсет со шнуровкой
        # 3 Skirts (slot 2, k=2)
        6:   {"code": "j006", "slot": 2, "subtype": "skirt"},  # Юбка в клетку
        7:   {"code": "j007", "slot": 2, "subtype": "skirt"},  # Джинсовая юбка
        151: {"code": "j151", "slot": 2, "subtype": "skirt"},  # Юбка-карандаш офисная
        # 3 Pants (slot 2, k=6)
        8:   {"code": "j008", "slot": 2, "subtype": "pants",  "pant_fit": "straight"}, # Джинсы
        77:  {"code": "j077", "slot": 2, "subtype": "pants",  "pant_fit": "straight"}, # Карго
        153: {"code": "j153", "slot": 2, "subtype": "pants",  "pant_fit": "slim"},     # Леггинсы спортивные
        # 3 Dresses (slot 3)
        4:   {"code": "j004", "slot": 3, "subtype": "dress",  "sleeves": False, "low_cut": True,  "high_hem": False}, # Платье в цветах
        5:   {"code": "j005", "slot": 3, "subtype": "dress",  "sleeves": False, "low_cut": False, "high_hem": False}, # Платье из сатина
        146: {"code": "j146", "slot": 3, "subtype": "dress",  "sleeves": False, "low_cut": True,  "high_hem": True},  # Клубное мини-платье
        # 3 Lingerie Sets — independent Panties (slot 4) & Bra (slot 5)
        154: {"code": "j154", "slot": 4, "subtype": "panties"}, # Чёрное кружево (трусы)
        155: {"code": "j155", "slot": 5, "subtype": "bra"},     # Чёрное кружево (бра)
        156: {"code": "j156", "slot": 4, "subtype": "panties"}, # Красный атлас (трусы)
        157: {"code": "j157", "slot": 5, "subtype": "bra"},     # Красный атлас (бра)
        158: {"code": "j158", "slot": 4, "subtype": "panties"}, # Белое кружево (трусы)
        159: {"code": "j159", "slot": 5, "subtype": "bra"},     # Белое кружево (бра)
        # 3 Stockings (slot 6) — reuse existing fitted_stockings16 RGBA leg overlays
        162: {"code": "sheer_black",  "slot": 6, "subtype": "stockings"}, # Чёрные чулки с кружевом
        163: {"code": "fishnet",      "slot": 6, "subtype": "stockings"}, # Чулки в сетку
        164: {"code": "lace_garters", "slot": 6, "subtype": "stockings"}, # Чулки с подвязками
        # 3 Pairs of Shoes (slot 8)
        107: {"code": "j107", "slot": 8, "subtype": "shoes",  "shoe_height": "high"}, # Берцы
        110: {"code": "j110", "slot": 8, "subtype": "shoes",  "shoe_height": "low"},  # Лодочки
        112: {"code": "j112", "slot": 8, "subtype": "shoes",  "shoe_height": "low"},  # Кеды
    }

    def visual18_physiology_state():
        """
        Read-only visual adapter for future physiology parameters calculated by [GPT Chat].
        Reads optional store attributes without mutating gameplay state or inventing formulas:
          - phys_weight   (float, kg, baseline ~56.0)
          - phys_body_fat (float, %,  baseline ~22.0)
          - phys_muscle   (float, 0..100, baseline ~35.0)
          - phys_bust     (float, cm, baseline ~88.0)
          - phys_waist    (float, cm, baseline ~62.0)
          - phys_hips     (float, cm, baseline ~92.0)
        Returns dict: {"active": bool, "xzoom": float, "yzoom": float, "suggested_shape": str|None, "raw": dict}
        """
        raw = {
            "weight":   getattr(store, "phys_weight", None),
            "body_fat": getattr(store, "phys_body_fat", None),
            "muscle":   getattr(store, "phys_muscle", None),
            "bust":     getattr(store, "phys_bust", None),
            "waist":    getattr(store, "phys_waist", None),
            "hips":     getattr(store, "phys_hips", None),
        }
        active = any(v is not None for v in raw.values())
        if not active:
            return {"active": False, "xzoom": 1.0, "yzoom": 1.0, "suggested_shape": None, "raw": raw}

        xzoom = 1.0
        if raw["weight"] is not None:
            # Gentle clamped visual horizontal scale around 56 kg baseline
            delta = (float(raw["weight"]) - 56.0) / 140.0
            xzoom = max(0.90, min(1.14, 1.0 + delta))
        elif raw["body_fat"] is not None:
            delta = (float(raw["body_fat"]) - 22.0) / 120.0
            xzoom = max(0.92, min(1.12, 1.0 + delta))

        suggested = None
        bust, waist, hips = raw["bust"], raw["waist"], raw["hips"]
        if bust is not None and waist is not None and hips is not None:
            b, w, h = float(bust), float(waist), float(hips)
            if h - b >= 8.0:
                suggested = "pear"
            elif b - h >= 7.0:
                suggested = "inv_triangle"
            elif (b - w >= 22.0) and (h - w >= 24.0):
                suggested = "hourglass"
            elif w / max(1.0, h) >= 0.78:
                suggested = "rectangle"
        elif raw["muscle"] is not None and float(raw["muscle"]) >= 65.0:
            suggested = "sport_v"

        return {"active": True, "xzoom": xzoom, "yzoom": 1.0, "suggested_shape": suggested, "raw": raw}

    def visual18_item_path(bk, j):
        meta = V18_ITEMS.get(j)
        if not meta:
            return None
        if meta["subtype"] == "stockings":
            return "art/new_stockings/stock_%s_%s.webp" % (bk, meta["code"])
        return "art/v18_items/%s_%s.webp" % (bk, meta["code"])

    def visual18_can_render(r, underwear_only=False):
        """
        Returns True when the equipped outfit r (wear13) can be rendered natively by the
        Stage 1 independent layered renderer (all equipped main slots in V18_ITEMS, and at
        least one V18_ITEMS garment is active). Falls back gracefully to legacy atelier16
        for unmigrated Stage 2 items so all 170 items remain functional.
        """
        if not r or len(r) < 12:
            return False
        if underwear_only:
            return (r[4] in V18_ITEMS) or (r[5] in V18_ITEMS) or (r[6] in V18_ITEMS)
        # Main clothing slots: 0=jacket, 1=top, 2=bottom, 3=dress
        has_v18 = False
        for s in (0, 1, 2, 3):
            j = r[s]
            if j >= 0:
                if j not in V18_ITEMS:
                    return False
                has_v18 = True
        if not has_v18:
            # Pure underwear / stockings / shoes combo
            for s in (4, 5, 6, 8):
                if r[s] in V18_ITEMS:
                    has_v18 = True
        return has_v18

    def visual18_displayable(r, hair=None, hstyle=None, eye=None, lip=None, build=None, shape=None, skin=None, underwear_only=False):
        hair = hair or hair_id
        hstyle = hstyle or hair_style
        eye = eye or eye_color
        lip = lip or lip_shape
        build = build or body_build
        shape = shape or body_shape
        skin = skin or skin_tone

        phys = visual18_physiology_state()
        eff_shape = phys["suggested_shape"] if (phys["active"] and phys["suggested_shape"] and shape == "hourglass") else shape

        build_row = _lookup_row(creator_builds, build)
        shape_row = _lookup_row(creator_shapes, eff_shape)
        active_bk = _active_body_key16(build, eff_shape)
        x0 = 184

        # Base body path + skin mask (cropped to canonical 783x1728)
        if build != "medium" and eff_shape == "hourglass":
            bpath, mpath = build_row[3], build_row[4]
            base_crop = Crop((x0, 0, 783, 1728), bpath)
            mask_crop = Crop((x0, 0, 783, 1728), mpath)
            bxzoom = 1.0 * phys["xzoom"]
            byzoom = 1.0 * phys["yzoom"]
        else:
            bpath, mpath = shape_row[2], shape_row[3]
            base_crop = bpath
            mask_crop = mpath
            b_scale = 1.0 if build == "medium" else (0.94 if build == "slim" else (1.01 if build == "athletic" else 1.08))
            bxzoom = b_scale * phys["xzoom"]
            byzoom = 1.0 * phys["yzoom"]

        # Resolve active V18 items by slot
        j_jacket  = -1 if underwear_only else (r[0] if r[0] in V18_ITEMS else -1)
        j_top     = -1 if underwear_only else (r[1] if r[1] in V18_ITEMS else -1)
        j_bottom  = -1 if underwear_only else (r[2] if r[2] in V18_ITEMS else -1)
        j_dress   = -1 if underwear_only else (r[3] if r[3] in V18_ITEMS else -1)
        j_panties = r[4] if r[4] in V18_ITEMS else -1
        j_bra     = r[5] if r[5] in V18_ITEMS else -1
        j_stock   = r[6] if r[6] in V18_ITEMS else -1
        j_shoes   = -1 if underwear_only else (r[8] if r[8] in V18_ITEMS else -1)

        m_jacket = V18_ITEMS.get(j_jacket)
        m_top    = V18_ITEMS.get(j_top)
        m_bottom = V18_ITEMS.get(j_bottom)
        m_dress  = V18_ITEMS.get(j_dress)
        m_shoes  = V18_ITEMS.get(j_shoes)

        is_pants = bool(m_bottom and m_bottom["subtype"] == "pants")
        is_skirt = bool(m_bottom and m_bottom["subtype"] == "skirt")
        low_cut  = bool((m_top and m_top.get("low_cut")) or (m_dress and m_dress.get("low_cut")))
        high_hem = bool(m_dress and m_dress.get("high_hem"))
        hide_arms = bool((m_jacket and m_jacket.get("sleeves")) or (m_top and m_top.get("sleeves")) or (m_dress and m_dress.get("sleeves")))
        lower_occ = "legs" if is_pants else ("hips" if (is_skirt or (m_dress and not high_hem)) else "none")

        # 1. Base body + optional bare-chest/upper-thigh skin patches BEFORE skin-tone recolor
        base_layers = [(0, 0), base_crop]
        if low_cut:
            cpath = "art/v18_aux/%s_chest.webp" % active_bk
            if renpy.loadable(cpath):
                base_layers.extend([(0, 0), cpath])
        if high_hem:
            tpath = "art/v18_aux/%s_thigh.webp" % active_bk
            if renpy.loadable(tpath):
                base_layers.extend([(0, 0), tpath])

        base_comp = Composite((783, 1728), *base_layers) if len(base_layers) > 2 else base_crop

        # Apply skin-tone recolor to skin pixels (base + chest/thigh patches)
        smat = _skin_matrix16(skin)
        if smat is not None:
            # Recolor base skin via mask_crop, plus recolor chest/thigh patches directly
            recolor_args = [(0, 0), base_comp, (0, 0), AlphaMask(Transform(base_crop, matrixcolor=smat), mask_crop)]
            if low_cut:
                cpath = "art/v18_aux/%s_chest.webp" % active_bk
                if renpy.loadable(cpath):
                    recolor_args.extend([(0, 0), Transform(cpath, matrixcolor=smat)])
            if high_hem:
                tpath = "art/v18_aux/%s_thigh.webp" % active_bk
                if renpy.loadable(tpath):
                    recolor_args.extend([(0, 0), Transform(tpath, matrixcolor=smat)])
            base_comp = Composite((783, 1728), *recolor_args)

        # Apply anatomical base-body occlusion mask (prevents skin/shorts/arm bleed-through!)
        occ_path = "art/v18_aux/%s_occ_%s_%s.webp" % (active_bk, "a1" if hide_arms else "a0", lower_occ)
        if (hide_arms or lower_occ != "none") and renpy.loadable(occ_path):
            base_comp = AlphaMask(base_comp, occ_path)

        # Hide flat bare feet beneath closed/heeled shoes so bare toes NEVER stick out beside shoes!
        if j_shoes >= 0:
            nf_path = "art/v18_aux/%s_occ_nofeet.webp" % active_bk
            if renpy.loadable(nf_path):
                base_comp = AlphaMask(base_comp, nf_path)

        # 2. Build independent Z-order garment stack
        stack = [(0, 0), base_comp]

        # Panties (slot 4) — only visible when not covered by opaque pants/skirt/dress
        if j_panties >= 0 and lower_occ == "none" and not high_hem:
            p = visual18_item_path(active_bk, j_panties)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), p])

        # Bra (slot 5) — only visible when no top/dress covers bust
        if j_bra >= 0 and j_top < 0 and j_dress < 0:
            p = visual18_item_path(active_bk, j_bra)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), p])

        # Stockings (slot 6) — hidden under opaque pants; sits cleanly BELOW shoes/boots/skirts/dresses!
        if not is_pants:
            stock_key = None
            if j_stock >= 0:
                stock_key = V18_ITEMS[j_stock]["code"]
            else:
                # Support non-Stage1 stocking items via existing pick_stockings16 fallback
                sk_fb = pick_stockings16(r)
                if sk_fb and sk_fb != "none":
                    stock_key = sk_fb
            if stock_key and (active_bk, stock_key) in fitted_stockings16:
                sp = fitted_stockings16[(active_bk, stock_key)]
                if renpy.loadable(sp):
                    stack.extend([(0, 0), sp])

        # Pants vs Shoe height Z-order interaction:
        #   - High boots (Берцы) + slim leggings -> boots render OVER leggings!
        #   - High boots + straight jeans/cargo -> pants drape OVER boot shaft!
        #   - Low shoes (sneakers/pumps) + any pants -> pants drape OVER shoe collar!
        boots_over_pants = bool(
            m_shoes and m_shoes.get("shoe_height") == "high" and (
                not is_pants or (m_bottom and m_bottom.get("pant_fit") == "slim")
            )
        )

        # Arched instep skin for heeled pumps (recolored to active skin tone!)
        if j_shoes == 110:
            ps_path = "art/v18_aux/%s_j110_skin.webp" % active_bk
            if renpy.loadable(ps_path):
                ps_disp = Transform(ps_path, matrixcolor=smat) if smat is not None else ps_path
                stack.extend([(0, 0), ps_disp])

        # Shoes under pants (if low shoes or straight pants over boots)
        if j_shoes >= 0 and not boots_over_pants:
            p = visual18_item_path(active_bk, j_shoes)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), p])

        # Dress OR Top + Bottom (with waist tucking Z-order!)
        if j_dress >= 0:
            p = visual18_item_path(active_bk, j_dress)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), p])
        else:
            tuck_top = bool(m_top and m_top.get("tuck", True))
            if tuck_top:
                if j_top >= 0:
                    p = visual18_item_path(active_bk, j_top)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), p])
                if j_bottom >= 0:
                    p = visual18_item_path(active_bk, j_bottom)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), p])
            else:
                if j_bottom >= 0:
                    p = visual18_item_path(active_bk, j_bottom)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), p])
                if j_top >= 0:
                    p = visual18_item_path(active_bk, j_top)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), p])

        # Shoes over leggings / bare legs / skirts / dresses
        if j_shoes >= 0 and boots_over_pants:
            p = visual18_item_path(active_bk, j_shoes)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), p])

        # Outerwear / Jacket (slot 0) — always above tops, bottoms, dresses
        if j_jacket >= 0:
            p = visual18_item_path(active_bk, j_jacket)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), p])

        # Foreground hands (recolored with skin tone!) so hands never get clipped by skirts/coats
        hpath = "art/v18_aux/%s_hands.webp" % active_bk
        if renpy.loadable(hpath):
            hdisp = Transform(hpath, matrixcolor=smat) if smat is not None else hpath
            stack.extend([(0, 0), hdisp])

        body_comp = Composite((783, 1728), *stack)

        # 3. Neck-split proportional scaling (y=264) so head/face stays 100% undistorted
        args = []
        if abs(bxzoom - 1.0) > 0.004 or abs(byzoom - 1.0) > 0.004:
            lower = Crop((0, 264, 783, 1464), body_comp)
            lx = int(round((783.0 - 783.0 * bxzoom) * 0.5))
            args.extend([(lx, 264), Transform(lower, xzoom=bxzoom, yzoom=byzoom)])
            args.extend([(0, 0), Crop((0, 0, 783, 272), body_comp)])
        else:
            args.extend([(0, 0), body_comp])

        # 4. Eyes, Lips, Hair (canonical Creator v9 overlays)
        erow = _lookup_row(creator_eyes, eye)
        if erow[3]:
            args.extend([(erow[4] - x0, erow[5]), erow[3]])

        lrow = _lookup_row(creator_lips, lip)
        if lrow[2]:
            args.extend([(lrow[3] - x0, lrow[4]), lrow[2]])

        if hstyle == "long_straight" and hair == "pink":
            args.extend([(407 - x0, 48), "art/new_hair/style_long_straight_pink.png"])
        else:
            hrow = _lookup_row(creator_hairstyles, hstyle)
            hmat = _hair_matrix16(hair)
            hdisp = Transform(hrow[3], matrixcolor=hmat) if hmat is not None else hrow[3]
            args.extend([(hrow[4] - x0, hrow[5]), hdisp])

        return Composite((783, 1728), *args)
