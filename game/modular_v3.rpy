# NewLife — modular v3.3 wardrobe renderer (visual zone only) [Grok Bot]
# 84/84 clothing & shoe layers (slots 0,1,2,3,8) + 32/32 underwear layers (slots 4,5) on canonical v15 mannequin.
# Catalog cards for those 84 items crop the same layers (mv3_thumb).
# Pure Ren'Py: Composite + AlphaMask over pre-baked lossless WebP layers (no runtime PIL).
# Does NOT touch raw15 indices, wardrobe171, slot order, gameplay or saves.

default mv3_face_piercing = ""
default mv3_navel_piercing = ""

init -2 python:
    MV3_DIR = "art/modular_v3/"
    MV3_FACE_PIERCINGS = (
        ("nose_stud", "Гвоздик в нос", MV3_DIR + "piercings/face_nose_stud.webp"),
        ("nose_ring", "Кольцо в нос", MV3_DIR + "piercings/face_nose_ring.webp"),
        ("septum", "Септум-кликер", MV3_DIR + "piercings/face_septum.webp"),
        ("bridge", "Бридж", MV3_DIR + "piercings/face_bridge.webp"),
        ("eyebrow", "Пирсинг брови", MV3_DIR + "piercings/face_eyebrow.webp"),
        ("monroe", "Монро", MV3_DIR + "piercings/face_monroe.webp"),
        ("lip_ring", "Кольцо в губе", MV3_DIR + "piercings/face_lip_ring.webp"),
        ("snakebites", "Снейкбайтс", MV3_DIR + "piercings/face_snakebites.webp"),
    )
    MV3_NAVEL_PIERCINGS = (
        ("crystal", "Банан с кристаллом", MV3_DIR + "piercings/navel_crystal.webp"),
        ("gold_heart", "Золото с сердечком", MV3_DIR + "piercings/navel_gold_heart.webp"),
        ("chain", "Серебро с цепочкой", MV3_DIR + "piercings/navel_chain.webp"),
        ("onyx", "Тёмное серебро (оникс)", MV3_DIR + "piercings/navel_onyx.webp"),
    )
    MV3_FACE_PIERCING_MAP = {k: (lbl, p) for k, lbl, p in MV3_FACE_PIERCINGS}
    MV3_NAVEL_PIERCING_MAP = {k: (lbl, p) for k, lbl, p in MV3_NAVEL_PIERCINGS}

    def mv3_face_piercing_path(key=None):
        k = mv3_face_piercing if key is None else key
        info = MV3_FACE_PIERCING_MAP.get(k)
        return info[1] if (info and renpy.loadable(info[1])) else None

    def mv3_navel_piercing_path(key=None):
        k = mv3_navel_piercing if key is None else key
        info = MV3_NAVEL_PIERCING_MAP.get(k)
        return info[1] if (info and renpy.loadable(info[1])) else None

    def mv3_face_piercing_label(key=None):
        k = mv3_face_piercing if key is None else key
        info = MV3_FACE_PIERCING_MAP.get(k)
        return info[0] if info else "Нет"

    def mv3_navel_piercing_label(key=None):
        k = mv3_navel_piercing if key is None else key
        info = MV3_NAVEL_PIERCING_MAP.get(k)
        return info[0] if info else "Нет"

    MV3_SPLIT_COATS = (1, 18, 21, 23, 24)
    # Boots sit over skirts, skinny jeans and leggings only.
    # All other trousers, including cropped wide-leg trousers, drape over shoes.
    MV3_BOOTS_OVER = (107, 108, 115)
    MV3_FLOOR_BOTTOMS = (43, 76, 78, 83)
    MV3_BOOTS_FITTED_BOTTOMS = (6, 7, 36, 37, 38, 39, 40, 41, 42, 44, 45, 81, 148, 151, 153, 172, 173, 178, 179, 184)

    mv3_enabled = True

    # Per-item tight crop on the 783x1728 modular layer, for catalog cards.
    MV3_THUMB = {
        0: (142, 296, 512, 579),
        1: (134, 303, 527, 1070),
        2: (146, 299, 502, 598),
        3: (133, 256, 530, 637),
        4: (149, 411, 497, 976),
        5: (189, 341, 425, 1058),
        6: (200, 625, 393, 340),
        7: (201, 634, 391, 337),
        8: (201, 641, 389, 920),
        9: (201, 634, 392, 927),
        10: (161, 307, 475, 570),
        11: (155, 271, 485, 592),
        16: (126, 264, 543, 631),
        17: (150, 279, 493, 614),
        18: (131, 300, 538, 1029),
        19: (119, 301, 556, 634),
        20: (157, 302, 480, 563),
        21: (108, 286, 578, 1047),
        22: (150, 286, 498, 599),
        23: (137, 299, 524, 1042),
        24: (119, 297, 562, 936),
        25: (155, 300, 484, 571),
        26: (254, 377, 302, 242),
        27: (164, 320, 466, 549),
        28: (153, 295, 491, 574),
        29: (160, 306, 476, 569),
        30: (156, 286, 484, 585),
        31: (254, 397, 287, 293),
        32: (163, 251, 467, 613),
        33: (249, 401, 306, 264),
        34: (158, 322, 478, 561),
        35: (162, 283, 470, 588),
        36: (200, 640, 395, 331),
        37: (200, 635, 394, 316),
        38: (180, 627, 437, 768),
        39: (152, 634, 489, 707),
        40: (201, 623, 392, 620),
        41: (202, 633, 391, 332),
        42: (201, 637, 392, 316),
        43: (184, 630, 432, 1025),
        44: (161, 639, 474, 450),
        45: (200, 641, 393, 338),
        46: (200, 405, 394, 610),
        47: (155, 392, 491, 989),
        48: (191, 374, 436, 1253),
        49: (140, 390, 517, 987),
        50: (208, 337, 378, 864),
        51: (203, 407, 389, 588),
        52: (205, 391, 385, 616),
        53: (133, 338, 527, 1257),
        54: (142, 400, 520, 1004),
        55: (153, 355, 495, 1060),
        76: (201, 634, 395, 977),
        77: (200, 634, 393, 881),
        78: (193, 634, 408, 999),
        79: (198, 631, 395, 918),
        80: (201, 629, 392, 920),
        81: (201, 631, 392, 878),
        82: (203, 629, 385, 972),
        83: (205, 629, 384, 986),
        84: (165, 628, 463, 787),
        85: (209, 639, 378, 902),
        106: (247, 1557, 304, 102),
        107: (226, 1346, 342, 317),
        108: (238, 1182, 323, 479),
        109: (236, 1559, 325, 98),
        110: (247, 1563, 303, 97),
        111: (259, 1420, 281, 242),
        112: (232, 1485, 325, 172),
        113: (251, 1391, 296, 269),
        114: (238, 1510, 322, 151),
        115: (235, 991, 330, 669),
        146: (202, 406, 388, 591),
        147: (253, 399, 303, 306),
        148: (201, 621, 392, 384),
        149: (201, 391, 391, 580),
        150: (121, 393, 558, 1012),
        151: (201, 626, 392, 565),
        152: (251, 369, 295, 252),
        153: (201, 635, 392, 872),
        166: (142, 322, 510, 567),
        167: (152, 282, 489, 614),
        168: (249, 395, 297, 256),
        169: (241, 354, 316, 287),
        170: (241, 313, 316, 304),
        171: (237, 408, 318, 223),
        172: (208, 632, 376, 387),
        173: (208, 642, 376, 391),
        174: (208, 393, 376, 639),
        175: (201, 336, 391, 1080),
        176: (237, 352, 318, 260),
        177: (233, 397, 323, 221),
        178: (208, 658, 376, 658),
        179: (208, 619, 376, 909),
        180: (34, 416, 737, 1302),
        181: (201, 342, 383, 1144),
        182: (152, 294, 492, 581),
        183: (237, 357, 318, 257),
        184: (208, 650, 376, 392),
        185: (192, 703, 400, 890),
        186: (208, 292, 398, 791),
        187: (161, 317, 472, 749),
        188: (245, 392, 317, 269),
        189: (128, 304, 545, 605),
        190: (200, 614, 407, 353),
        191: (200, 622, 407, 959),
        192: (200, 391, 407, 582),
        193: (200, 371, 407, 652),
        194: (144, 304, 516, 605),
        195: (175, 304, 457, 353),
        196: (200, 612, 407, 367),
        197: (200, 610, 407, 966),
        198: (200, 376, 407, 621),
        199: (193, 304, 426, 699),
        200: (160, 304, 497, 582),
        201: (154, 304, 511, 585),
        202: (151, 606, 520, 811),
        203: (159, 612, 501, 750),
        204: (143, 304, 519, 1125),
        205: (135, 292, 540, 1083),
        206: (168, 283, 480, 355),
        207: (157, 265, 497, 560),
        208: (142, 625, 518, 1058),
        209: (198, 631, 433, 1046),
        210: (146, 320, 514, 1273),
        211: (181, 292, 478, 1301),
        212: (172, 258, 470, 425),
        213: (161, 253, 485, 582),
        214: (146, 633, 518, 1045),
        215: (163, 595, 484, 1088),
        216: (135, 283, 536, 1310),
        217: (139, 284, 532, 835),
    }

    # Slot windows for catalog cards of the fitted extra layers (lingerie, hose, jewelry, makeup).
    MV3_EXTRA_CROP = {
        4: (204, 700, 384, 190),
        5: (240, 380, 312, 202),
        6: (200, 930, 400, 720),
        7: (213, 658, 367, 984),
        9: (315, 199, 143, 168),
        10: (203, 14, 385, 629),
        11: (319, 134, 131, 118),
    }

    MV3_EXTRA_ITEM_CROP = {
        86: (232, 984, 331, 658),
        87: (232, 984, 331, 658),
        88: (232, 984, 331, 658),
        89: (232, 984, 331, 658),
        90: (232, 984, 331, 658),
        91: (232, 984, 331, 658),
        92: (232, 984, 331, 658),
        93: (232, 985, 330, 657),
        94: (232, 984, 331, 658),
        95: (232, 984, 331, 658),
        96: (213, 658, 367, 984),
        97: (213, 658, 367, 984),
        98: (213, 658, 367, 984),
        99: (213, 658, 367, 984),
        100: (213, 658, 367, 984),
        101: (213, 658, 367, 984),
        102: (213, 658, 367, 984),
        103: (213, 658, 367, 984),
        104: (213, 658, 367, 984),
        105: (213, 658, 367, 984),
        116: (349, 260, 93, 100),
        117: (348, 257, 95, 102),
        118: (348, 259, 94, 41),
        119: (349, 260, 94, 104),
        120: (346, 261, 99, 83),
        121: (349, 261, 93, 103),
        122: (315, 199, 143, 115),
        123: (349, 260, 94, 107),
        124: (318, 199, 136, 162),
        125: (346, 257, 100, 102),
        126: (299, 22, 236, 320),
        127: (224, 65, 346, 440),
        128: (226, 54, 344, 444),
        130: (268, 53, 242, 277),
        132: (249, 14, 257, 301),
        134: (275, 39, 211, 224),
        135: (283, 51, 262, 390),
        136: (323, 156, 124, 93),
        137: (322, 139, 111, 101),
        138: (321, 136, 126, 104),
        139: (322, 139, 126, 101),
        140: (322, 138, 126, 102),
        141: (321, 136, 126, 114),
        142: (321, 137, 126, 103),
        143: (321, 137, 126, 103),
        144: (321, 136, 127, 112),
        145: (321, 136, 126, 104),
        162: (232, 985, 330, 657),
        163: (232, 984, 331, 658),
        164: (232, 984, 331, 658),
        165: (232, 985, 330, 657),
    }

    def mv3_thumb(j, w, h):
        """Catalog card. Clothing uses the canonical layer; lingerie, hose, jewelry,
        hair and makeup use the fitted extra layer."""
        box = MV3_THUMB.get(j)
        if box:
            path = mv3_item(j, "front") if j in MV3_SPLIT_COATS else mv3_item(j)
            if not path:
                return None
            x, y, cw, ch = box
            return Transform(Crop((x, y, cw, ch), path), xysize=(int(w), int(h)), fit="contain")
        meta = V18_ITEMS.get(j)
        crop = (MV3_EXTRA_ITEM_CROP.get(j) or MV3_EXTRA_CROP.get(meta.get("slot"))) if meta else None
        path = mv3_extra(j)
        if not crop or not path:
            return None
        x, y, cw, ch = crop
        if meta.get("slot") == 10:
            if j == 127:
                path = Composite((783, 1728), (0, 0), MV3_DIR + "hair_front.webp", (0, 0), path)
            else:
                back = MV3_DIR + "extra/i%03d_back.webp" % j
                if renpy.loadable(back):
                    path = Composite((783, 1728), (0, 0), back, (0, 0), path)
        return Transform(Crop((x, y, cw, ch), path), xysize=(int(w), int(h)), fit="contain")


    def mv3_item(j, part=None):
        p = MV3_DIR + "items/i%03d%s.webp" % (j, ("_" + part) if part else "")
        return p if renpy.loadable(p) else None

    def mv3_extra(j):
        if j is None or j < 0 or j not in V18_ITEMS:
            return None
        p = MV3_DIR + "extra/i%03d.webp" % j
        if renpy.loadable(p):
            return p
        meta = V18_ITEMS[j]
        sub = meta.get("subtype")
        if sub == "jewelry":
            p = "art/v18_acc/%s.webp" % meta["code"]
        elif sub == "makeup":
            p = "art/v18_makeup/%s.webp" % meta["code"]
        else:
            return None
        return p if renpy.loadable(p) else None

    def mv3_has(j):
        if j is None or j < 0:
            return True
        if j in MV3_SPLIT_COATS:
            return mv3_item(j, "front") is not None
        return mv3_item(j) is not None

    def mv3_can_render(r, bk=None, underwear_only=False):
        if not mv3_enabled:
            return False
        if not r or len(r) < 12:
            return False
        for s in (0, 1, 2, 3, 8):
            j = r[s] if r[s] in V18_ITEMS else -1
            if not mv3_has(j):
                return False
        return True

    def mv3_displayable(r, underwear_only=False):
        def g(s):
            return r[s] if r[s] in V18_ITEMS else -1
        jj, jt, jb, jd, js = g(0), g(1), g(2), g(3), g(8)
        if underwear_only:
            jj = jt = jb = jd = js = -1
        if jd >= 0:
            jb = -1  # dress replaces bottom (same as legacy priority)

        # 1. All bases use canonical v15 skin. Clothed and fallback bases retain opaque
        # fallback coverage; base_underwear is used when modular underwear covers exposed zones.
        lowb = (jt >= 0 or jd >= 0)
        u4 = mv3_extra(g(4))
        u5 = mv3_extra(g(5))
        use_v15 = (
            renpy.loadable(MV3_DIR + "base_underwear.webp")
            and (
                ((not lowb) and (u5 is not None) and (u4 is not None or jb >= 0))
                or ((jt >= 0) and (jd < 0) and (jb < 0) and (u4 is not None))
            )
        )
        tag = "l" if lowb else "m"
        base_img = "base_underwear.webp" if use_v15 else ("base_lowcut.webp" if lowb else "base_mannequin.webp")
        base = [(0, 0), MV3_DIR + base_img]
        tuck_j = jd if jd >= 0 else jb
        if tuck_j >= 0:
            pp = MV3_DIR + "tuck/patch_%s_i%03d.webp" % (tag, tuck_j)
            if renpy.loadable(pp):
                base.extend([(0, 0), pp])
        body = Composite((783, 1728), *base)

        # Slots 9-11. #127 adds pink strands over the default hair.
        hair_j = g(10)
        hair_path = mv3_extra(hair_j) if 126 <= hair_j <= 135 else None
        replace_hair = hair_path is not None and hair_j != 127
        hair_back = None
        if replace_hair:
            extra = MV3_DIR + "extra/"
            variant = base_img[len("base_"):-len(".webp")]
            remove = extra + "hair_remove_mask.webp"
            restore = extra + "hair_restore_%s.webp" % variant
            if renpy.loadable(remove) and renpy.loadable(restore):
                body = Composite((783, 1728), (0, 0), AlphaMask(body, remove), (0, 0), restore)
                back = extra + "i%03d_back.webp" % hair_j
                if renpy.loadable(back):
                    hair_back = back
            else:
                replace_hair = False
                hair_path = None

        # Makeup is applied to the face beneath clothing and hair.
        makeup_j = g(11)
        if makeup_j >= 0:
            makeup = mv3_extra(makeup_j)
            if makeup:
                body = Composite((783, 1728), (0, 0), body, (0, 0), makeup)

        # Face piercing sits right above skin & makeup (visible in full-body, portrait & dossier).
        fp_path = mv3_face_piercing_path()
        if fp_path:
            body = Composite((783, 1728), (0, 0), body, (0, 0), fp_path)

        masks = []
        if tuck_j >= 0:
            masks.append(MV3_DIR + "tuck/erase_%s_i%03d.webp" % (tag, tuck_j))
        # Shoe erase masks (tuck/erase_iNNN) are wider than the shoe sprites and
        # cut the foot out of open toes, pump throats and boot collars. The shoe
        # layer covers the foot; toes do not hang past the sole.
        # Precise masks for shoes whose silhouette is narrower than the underlying foot.
        if js in (108, 110, 111, 113, 115):
            masks.append(MV3_DIR + "tuck/fit_i%03d.webp" % js)
        for ep in masks:
            if renpy.loadable(ep):
                body = AlphaMask(body, ep)

        stack = []
        if hair_back:
            stack.extend([(0, 0), hair_back])
        stack.extend([(0, 0), body])
        def put(p):
            if p:
                stack.extend([(0, 0), p])

        # 2. Long coat back lining, then hose and underwear (under the clothes)
        if jj in MV3_SPLIT_COATS:
            put(mv3_item(jj, "back_lining"))
        hose_path = mv3_extra(g(7) if g(7) >= 0 else g(6))
        if hose_path and js in (108, 110, 111, 113, 115):
            hose_fit = MV3_DIR + "tuck/fit_i%03d.webp" % js
            if renpy.loadable(hose_fit):
                put(AlphaMask(hose_path, hose_fit))
            else:
                put(hose_path)
        else:
            put(hose_path)
        if jb < 0 and jd < 0:
            put(u4)
        if jt < 0 and jd < 0:
            put(u5)

        # Navel piercing sits above base skin/underwear and BELOW bottoms, dresses, tops & outerwear.
        put(mv3_navel_piercing_path())

        # 3-4. Bottom / dress + shoes
        boots_over = (js in MV3_BOOTS_OVER and jb in MV3_BOOTS_FITTED_BOTTOMS)
        if js >= 0 and not boots_over:
            put(mv3_item(js))
        if jd >= 0:
            put(mv3_item(jd))
        elif jb >= 0:
            put(mv3_item(jb))
        if js >= 0 and boots_over:
            put(mv3_item(js))

        # 5. Top, 6. Outerwear, 7. Front hair
        if jt >= 0 and jd < 0:
            put(mv3_item(jt))
        if jj >= 0:
            put(mv3_item(jj, "front") if jj in MV3_SPLIT_COATS else mv3_item(jj))
        put(mv3_extra(g(9)))
        if replace_hair:
            put(hair_path)
        else:
            put(MV3_DIR + "hair_front.webp")
            if hair_j == 127:
                put(hair_path)
        return Composite((783, 1728), *stack)
