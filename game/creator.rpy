# Expanded Character Editor (Редактор персонажа v3) using canonical realistic renders.
default hair_id = "pink"
default hair_style = "long_straight"
default eye_color = "brown"
default lip_shape = "natural"
default body_build = "medium"
default body_shape = "wide_hips"
default skin_tone = "natural"
default height_id = "168"
default start_outfit = "skirt"
default start_lingerie = "pink_basic"
default start_stockings = "none"
default start_stockings_manual = False
default start_makeup = 0
default creator_tab = 0
default creator_face_zoom = False
default creator_show_lingerie = False

# 10 Hairstyles: (code, label, legacy_look5_idx, overlay_path, x, y)
define creator_hairstyles = (
    ("long_straight", "Длинные прямые",  2, "art/new_hair/style_long_straight.png", 419, 46),
    ("long_waves",    "Длинные волны",   2, "art/new_hair/style_long_waves.png",    404, 47),
    ("shoulder_bob",  "Каре до плеч",    0, "art/new_hair/style_shoulder_bob.png",  412, 47),
    ("short_bob", "Короткий боб", 0, "art/new_hair/style_short_bob.png", 479, 56),
    ("high_pony", "Высокий хвост", 5, "art/new_hair/style_high_pony.png", 406, 38),
    ("twin_tails", "Два хвоста", 5, "art/new_hair/style_twin_tails.png", 408, 57),
    ("messy_bun", "Небрежный пучок", 5, "art/new_hair/style_messy_bun.png", 489, 15),
    ("bangs_layers", "Каскад с чёлкой", 2, "art/new_hair/style_bangs_layers.png", 407, 52),
    ("pixie", "Короткая пикси", 1, "art/new_hair/style_pixie.png", 483, 39),
    ("big_curls",     "Объёмные кудри",  3, "art/new_hair/style_big_curls.png",     403, 45),
)

# 8 Hair colors: pure multiplicative TintMatrix + ContrastMatrix (NO negative brightness crushing highlights!)
# (code, label, legacy_look4_idx, tint_hex, brightness, contrast, saturation)
define creator_hairs = (
    ("pink",     "Розовые пряди", 5, "#e28cb0",  0.00, 1.04, 0.96),
    ("brunette", "Брюнетка",      2, "#604030",  0.00, 1.08, 0.88),
    ("chestnut", "Каштановые",    2, "#926044",  0.00, 1.05, 0.96),
    ("blonde",   "Блондинка",     4, None,       0.00, 1.00, 1.00),
    ("platinum", "Платиновый",    6, "#f2f4fa",  0.08, 1.03, 0.30),
    ("redhead",  "Рыжая",         3, "#c66c3e",  0.00, 1.05, 1.02),
    ("ash",      "Пепельный",     0, "#c2c6ce",  0.00, 1.04, 0.25),
    ("black",    "Чёрный",        1, "#444856",  0.00, 1.10, 0.35),
)

# 6 Eye colors: (code, label, legacy_look3_idx, overlay_path, x, y)
define creator_eyes = (
    ("brown", "Карие",    2, None,                        515, 140),
    ("green", "Зелёные",  0, "art/new_eyes/eye_green.png", 515, 140),
    ("grey",  "Серые",    1, "art/new_eyes/eye_grey.png",  515, 140),
    ("blue",  "Голубые",  3, "art/new_eyes/eye_blue.png",  515, 140),
    ("hazel", "Ореховые", 4, "art/new_eyes/eye_hazel.png", 515, 140),
    ("amber", "Янтарные", 4, "art/new_eyes/eye_amber.png", 515, 140),
)

# 10 Lip shapes/sizes: (code, label, overlay_path, x, y)
define creator_lips = (
    ("natural",    "Естественные",      None,                             540, 194),
    ("thin",       "Тонкие аккуратные", "art/new_lips/lip_thin.png",       540, 194),
    ("plump",      "Пухлые мягкие",     "art/new_lips/lip_plump.png",      540, 194),
    ("heart",      "Сердечком",         "art/new_lips/lip_heart.png",      540, 194),
    ("wide",       "Широкие классика",  "art/new_lips/lip_wide.png",       540, 194),
    ("voluminous", "Пышные объёмные",   "art/new_lips/lip_voluminous.png", 540, 194),
    ("narrow",     "Узкие нежные",      "art/new_lips/lip_narrow.png",     540, 194),
    ("lower_full", "Припухлая нижняя",  "art/new_lips/lip_lower_full.png", 540, 194),
    ("parted",     "Приоткрытые",       "art/new_lips/lip_parted.png",     540, 194),
    ("glossy",     "Глянцевые сочные",  "art/new_lips/lip_glossy.png",     540, 194),
)

# 4 Body builds: (code, label, legacy_look1_idx, base_body_path, mask_path, clothed_xzoom)
define creator_builds = (
    ("slim",     "Стройное",   1, "art/new_bodies/pink_base_slim.png",     "art/new_masks/mask_slim.png",     0.92),
    ("medium",   "Среднее",    0, "art/new_bodies/pink_base.png",          "art/new_masks/mask_base.png",     1.00),
    ("athletic", "Атлетичное", 2, "art/new_bodies/pink_base_athletic.png", "art/new_masks/mask_athletic.png", 1.02),
    ("curvy",    "Пышное",     3, "art/new_bodies/pink_base_curvy.png",    "art/new_masks/mask_curvy.png",    1.12),
)

# 10 Dedicated anatomical Body Shapes: (code, label, shape_body_path_783, shape_mask_path_783, clothed_xzoom, clothed_yzoom)
define creator_shapes = (
    ("hourglass",    "Песочные часы",      "art/new_bodies/shape_hourglass.png",    "art/new_masks/mask_shape_hourglass.png",    1.01, 1.00),
    ("model",        "Стройная модельная", "art/new_bodies/shape_model.png",        "art/new_masks/mask_shape_model.png",        0.92, 1.03),
    ("pear",         "Груша",              "art/new_bodies/shape_pear.png",         "art/new_masks/mask_shape_pear.png",         1.05, 0.99),
    ("inv_triangle", "Перевёрн. треуг.",   "art/new_bodies/shape_inv_triangle.png", "art/new_masks/mask_shape_inv_triangle.png", 1.02, 1.01),
    ("rectangle",    "Прямоугольник",      "art/new_bodies/shape_rectangle.png",    "art/new_masks/mask_shape_rectangle.png",    0.96, 1.00),
    ("soft_fem",     "Мягкая женственная", "art/new_bodies/shape_soft_fem.png",     "art/new_masks/mask_shape_soft_fem.png",     1.04, 0.99),
    ("sport_v",      "Спортивная V-форма", "art/new_bodies/shape_sport_v.png",      "art/new_masks/mask_shape_sport_v.png",      1.01, 1.02),
    ("petite",       "Хрупкая",            "art/new_bodies/shape_petite.png",       "art/new_masks/mask_shape_petite.png",       0.90, 0.96),
    ("wide_hips",    "Выраженные бёдра",   "art/new_bodies/shape_wide_hips.png",    "art/new_masks/mask_shape_wide_hips.png",    1.08, 0.98),
    ("lush",         "Пышные пропорции",   "art/new_bodies/shape_lush.png",         "art/new_masks/mask_shape_lush.png",         1.12, 0.97),
)

# 6 Skin tones: (code, label, legacy_look2_idx, tint_hex, brightness, saturation)
define creator_skins = (
    ("porcelain", "Светлый фарфор",   4, "#fff6f8",  0.07, 0.85),
    ("natural",   "Натуральный",      0, None,       0.00, 1.00),
    ("peach",     "Тёплый персик",    0, "#ffe4cc",  0.01, 1.08),
    ("olive",     "Оливковый",        1, "#eadcc0", -0.04, 0.94),
    ("tan",       "Лёгкий загар",     2, "#dfb490", -0.08, 1.12),
    ("deep_tan",  "Смуглый",          3, "#b88262", -0.17, 1.14),
)

# 8 Heights: (code, label, legacy_look0_idx, scale_factor)
define creator_heights = (
    ("155", "155 см", 1, 0.89),
    ("160", "160 см", 2, 0.92),
    ("164", "164 см", 3, 0.95),
    ("168", "168 см", 0, 0.98),
    ("172", "172 см", 4, 1.00),
    ("176", "176 см", 5, 1.02),
    ("180", "180 см", 6, 1.04),
    ("185", "185 см", 7, 1.06),
)

define creator_outfits = (
    ("skirt",         "Косуха и юбка · Панк",   [2, 32, 7, -1, 13, 15, -1, 104, 107, 117, 127, -1]),
    ("jeans",         "Джинсы и топ",           [-1, 27, 8, -1, 12, 14, -1, -1, 112, 117, 127, -1]),
    ("dress",         "Чёрное платье · Готка",  [-1, -1, -1, 5, 13, 15, -1, 104, 110, 117, 127, -1]),
    ("trench",        "Тренч и брюки · Преппи", [1, 30, 9, -1, 12, 14, -1, -1, 113, 120, 127, -1]),
    ("puffer",        "Пуховик · Скромница",    [3, 32, 8, -1, 12, 14, -1, -1, 108, 116, 127, -1]),
    ("hoodie",        "Худи и карго",           [-1, 11, 77, -1, 12, 14, -1, -1, 112, 116, 127, -1]),
    ("floral",        "В цветах · Скромница",   [-1, -1, -1, 4, 12, 14, -1, -1, 109, 124, 127, -1]),
    ("plaid",         "Блуза и клетка · Преппи",[-1, 30, 6, -1, 12, 14, -1, 97, 114, 120, 127, -1]),
    ("club_mini",     "Клубное мини · Шлюха",   [-1, -1, -1, 146, 160, 161, 164, -1, 106, 116, 127, -1]),
    ("corset_mini",   "Корсет и кожа · Шлюха",  [-1, 147, 148, -1, 154, 155, 163, -1, 107, 117, 127, -1]),
    ("bimbo_glam",    "Розовый гламур · Бимбо", [-1, -1, -1, 149, 13, 15, -1, -1, 106, 116, 127, -1]),
    ("goth_lace",     "Готик кружево · Готка",  [-1, -1, -1, 150, 154, 155, 163, -1, 108, 118, 127, -1]),
    ("office_pencil", "Офис карандаш · Преппи", [-1, 30, 151, -1, 12, 14, 162, -1, 110, 120, 127, -1]),
    ("sport_crop",    "Фитнес кроп · Панк",     [-1, 152, 153, -1, 12, 14, -1, -1, 112, 116, 127, -1]),
    ("base",          "Только бельё",           [-1, -1, -1, -1, 13, 15, -1, -1, -1, -1, 127, -1]),
)

define creator_lingeries = (
    ("pink_basic",          "Базовое",          13,  15),
    ("black_lace",          "Чёрное кружево",   154, 155),
    ("red_satin",           "Красный атлас",    156, 157),
    ("white_delicate",      "Белое кружево",    158, 159),
    ("strappy_provocative", "Со стрепами",      160, 161),
)

define creator_stockings = (
    ("none",         "Без чулок",    -1),
    ("sheer_black",  "Чёрные чулки", 162),
    ("fishnet",      "В сетку",      163),
    ("lace_garters", "С подвязками", 164),
    ("white_thigh",  "Белые чулки",  165),
)

define creator_makeups = (
    ("Нет",     -1, False, 1),
    ("Нюд",    139, True,  2),
    ("Стрелки",137, True,  3),
    ("Смоки",  138, True,  7),
    ("Яркий",  136, True,  6),
)

init python:
    def _lookup_row(table, code):
        for row in table:
            if row[0] == code:
                return row
        return table[0]

    def hair_label16(hid=None):
        return _lookup_row(creator_hairs, hid or hair_id)[1]

    def hairstyle_label16(hsid=None):
        return _lookup_row(creator_hairstyles, hsid or hair_style)[1]

    def eye_label16(eid=None):
        return _lookup_row(creator_eyes, eid or eye_color)[1]

    def lip_label16(lid=None):
        return _lookup_row(creator_lips, lid or lip_shape)[1]

    def build_label16(bid=None):
        return _lookup_row(creator_builds, bid or body_build)[1]

    def shape_label16(sid=None):
        return _lookup_row(creator_shapes, sid or body_shape)[1]

    def skin_label16(skid=None):
        return _lookup_row(creator_skins, skid or skin_tone)[1]

    def height_label16(htid=None):
        return _lookup_row(creator_heights, htid or height_id)[1]

    def outfit_label16(oid=None):
        return _lookup_row(creator_outfits, oid or start_outfit)[1]

    def lingerie_label16(lid=None):
        return _lookup_row(creator_lingeries, lid or start_lingerie)[1]

    def stockings_label16(sid=None):
        return _lookup_row(creator_stockings, sid or start_stockings)[1]

    _HAIRSTYLE_TO_ITEM18 = {
        "high_pony":     126,
        "bangs_layers":  128,
        "twin_tails":    129,
        "shoulder_bob":  130,
        "long_waves":    131,
        "big_curls":     131,
        "messy_bun":     132,
        "pixie":         134,
        "short_bob":     135,
    }

    def creator_outfit_wear(oid=None, mk=None, lid=None, sid=None):
        oid = oid or start_outfit
        mk = start_makeup if mk is None else mk
        lid = lid or start_lingerie
        base_set = _lookup_row(creator_outfits, oid)[2]
        w = list(base_set)
        lrow = _lookup_row(creator_lingeries, lid)
        w[4], w[5] = lrow[2], lrow[3]
        # Preserve preset tights/stockings unless the player explicitly picked stockings or "Без чулок"
        if sid is not None or start_stockings_manual:
            eff_sid = start_stockings if sid is None else sid
            if eff_sid == "none":
                w[6] = -1
                w[7] = -1
            else:
                srow = _lookup_row(creator_stockings, eff_sid)
                w[6] = srow[2]
                w[7] = -1
        if hair_style == "long_straight":
            w[10] = 127 if hair_id == "pink" else 133
        else:
            w[10] = _HAIRSTYLE_TO_ITEM18.get(hair_style, 127)
        w[11] = creator_makeups[mk % len(creator_makeups)][1]
        return w

    def set_hair16(code):
        global hair_id, look
        hair_id = code
        idx = _lookup_row(creator_hairs, code)[2]
        look = look[:4] + [idx] + look[5:]

    def set_hairstyle16(code):
        global hair_style, look
        hair_style = code
        idx = _lookup_row(creator_hairstyles, code)[2]
        look = look[:5] + [idx] + look[6:]

    def set_eye16(code):
        global eye_color, look
        eye_color = code
        idx = _lookup_row(creator_eyes, code)[2]
        look = look[:3] + [idx] + look[4:]

    def set_lip16(code):
        global lip_shape
        lip_shape = code

    def set_build16(code):
        global body_build, look
        body_build = code
        idx = _lookup_row(creator_builds, code)[2]
        look = look[:1] + [idx] + look[2:]

    def set_shape16(code):
        global body_shape
        body_shape = "wide_hips"

    def set_skin16(code):
        global skin_tone, look
        skin_tone = code
        idx = _lookup_row(creator_skins, code)[2]
        look = look[:2] + [idx] + look[3:]

    def set_height16(code):
        global height_id, look
        height_id = code
        idx = _lookup_row(creator_heights, code)[2]
        look = [idx] + look[1:]

    def set_outfit16(code, apply_now=False):
        global start_outfit, creator_show_lingerie, start_stockings_manual, wear13
        start_outfit = code
        start_stockings_manual = False
        creator_show_lingerie = (code == "base")

    def set_lingerie16(code, apply_now=False):
        global start_lingerie, creator_show_lingerie, wear13
        start_lingerie = code
        creator_show_lingerie = True

    def set_stockings16(code, apply_now=False):
        global start_stockings, start_stockings_manual, wear13
        start_stockings = code
        start_stockings_manual = True

    def set_makeup16(idx, apply_now=False):
        global start_makeup, madeup, cosmetic9, wear13
        start_makeup = idx
        title, item_id, is_on, code9 = creator_makeups[idx]

    def step_trait16(i, delta):
        global look
        n = len(traits[i][1])
        look = look[:i] + [(look[i] + delta) % n] + look[i+1:]

    def randomize_creator16(apply_now=False):
        global start_lingerie, start_stockings
        global look, hair_id, hair_style, eye_color, lip_shape, body_build, body_shape, skin_tone, height_id, start_outfit, start_makeup
        look = [renpy.random.randrange(len(v)) for title, v in traits]
        set_hair16(renpy.random.choice(creator_hairs)[0])
        set_hairstyle16(renpy.random.choice(creator_hairstyles)[0])
        set_eye16(renpy.random.choice(creator_eyes)[0])
        set_lip16(renpy.random.choice(creator_lips)[0])
        set_build16(renpy.random.choice(creator_builds)[0])
        set_shape16("wide_hips")
        set_skin16(renpy.random.choice(creator_skins)[0])
        set_height16(renpy.random.choice(creator_heights)[0])
        start_outfit = renpy.random.choice(creator_outfits)[0]
        start_lingerie = renpy.random.choice(creator_lingeries)[0]
        start_stockings = renpy.random.choice(creator_stockings)[0]
        start_makeup = renpy.random.randrange(len(creator_makeups))
        global mv3_face_piercing, mv3_navel_piercing
        mv3_face_piercing = renpy.random.choice(["", "", "", ""] + [k for k, _, _ in MV3_FACE_PIERCINGS])
        mv3_navel_piercing = renpy.random.choice(["", "", ""] + [k for k, _, _ in MV3_NAVEL_PIERCINGS])

    def apply_creator_to_game(in_game=False):
        global hero, wear13, madeup, cosmetic9, owned15
        hero = chosen_name()
        title, item_id, is_on, code9 = creator_makeups[start_makeup]
        if in_game:
            request_set171(creator_outfit_wear(), "Образ из редактора", True)
        else:
            madeup = is_on
            cosmetic9 = code9

define creator_ui_hair_swatches = {
    "pink": "#e28cb0", "brunette": "#604030", "chestnut": "#926044", "blonde": "#dcc59c",
    "platinum": "#f2f4fa", "redhead": "#c66c3e", "ash": "#c2c6ce", "black": "#292b33",
}
define creator_ui_eye_swatches = {
    "brown": "#79502f", "green": "#5d9468", "grey": "#929ca5",
    "blue": "#5c9bc5", "hazel": "#9b8145", "amber": "#c98c32",
}
define creator_ui_skin_swatches = {
    "porcelain": "#f6e2dc", "natural": "#e8c3a8", "peach": "#efc09f",
    "olive": "#c9ad83", "tan": "#c99570", "deep_tan": "#986344",
}

style creator_chip is edit_button:
    padding (9, 5)
    background Frame("art/ui/btn_dark_idle.webp", 12, 12)
    hover_background Frame("art/ui/btn_dark_hover.webp", 12, 12)
    selected_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_idle_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_hover_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    insensitive_background Frame("art/ui/btn_dark_idle.webp", 12, 12)

style creator_chip_text is edit_button_text:
    size 14
    color "#edf3f7"
    hover_color "#ffffff"
    selected_color "#e0fff3"
    selected_hover_color "#ffffff"
    insensitive_color "#aab8c5"
    xalign 0.5
    text_align 0.5

style creator_tab is edit_button:
    padding (18, 9)
    background Frame("art/ui/btn_dark_idle.webp", 12, 12)
    hover_background Frame("art/ui/btn_dark_hover.webp", 12, 12)
    selected_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_idle_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    selected_hover_background Frame("art/ui/btn_dark_selected.webp", 12, 12)
    insensitive_background Frame("art/ui/btn_dark_idle.webp", 12, 12)

style creator_tab_text is edit_button_text:
    size 16
    bold True
    color "#dce5ec"
    hover_color "#ffffff"
    selected_color "#e0fff3"
    selected_hover_color "#ffffff"

style creator_card_text is creator_chip_text:
    size 14
    line_spacing 0

init python:
    # Visual-only mappings for creator thumbnail cards.
    # Tighter framing for hairstyles that otherwise use the generic slot crop.
    _CREATOR_UI_HAIR_CROP = {
        129: (242, 54, 279, 494),
        131: (206, 52, 381, 484),
        133: (204, 43, 380, 597),
    }

    def creator_ui_scaled_crop(path, box, w, h):
        x, y, cw, ch = box
        w, h = int(w), int(h)
        # Scale from the cropped dimensions, not the original full-body layer.
        scaled = Transform(
            Crop((x, y, cw, ch), path),
            zoom=min(float(w) / cw, float(h) / ch),
            align=(0.5, 0.5),
            subpixel=True,
        )
        container = Fixed(xsize=w, ysize=h)
        container.add(scaled)
        return container

    def creator_ui_thumb(j, w, h):
        if j is None or j < 0:
            return None
        box = MV3_THUMB.get(j)
        if box:
            path = mv3_item(j, "front") if j in MV3_SPLIT_COATS else mv3_item(j)
            if not path:
                return None
            return creator_ui_scaled_crop(path, box, w, h)

        meta = V18_ITEMS.get(j)
        crop = (MV3_EXTRA_ITEM_CROP.get(j) or MV3_EXTRA_CROP.get(meta.get("slot"))) if meta else None
        path = mv3_extra(j)
        if not crop or not path:
            return None
        if meta.get("slot") == 10:
            crop = _CREATOR_UI_HAIR_CROP.get(j, crop)
            if j == 127:
                path = Composite((783, 1728), (0, 0), MV3_DIR + "hair_front.webp", (0, 0), path)
            else:
                back = MV3_DIR + "extra/i%03d_back.webp" % j
                if renpy.loadable(back):
                    path = Composite((783, 1728), (0, 0), back, (0, 0), path)
        elif meta.get("slot") == 11:
            return creator_ui_makeup_thumb(j, w, h)
        return creator_ui_scaled_crop(path, crop, w, h)

    def creator_ui_makeup_thumb(j, w, h):
        layers = [(0, 0), MV3_DIR + "base_mannequin.webp"]
        if j is not None and j >= 0:
            path = mv3_extra(j)
            if not path:
                return None
            layers.extend([(0, 0), path])
        face = Composite((783, 1728), *layers)
        return creator_ui_scaled_crop(face, (310, 91, 148, 164), w, h)

    def creator_ui_hair_thumb(code, w, h):
        if code == "long_straight":
            j = 127 if hair_id == "pink" else 133
        else:
            j = _HAIRSTYLE_TO_ITEM18.get(code, 127)
        return creator_ui_thumb(j, w, h)

    def creator_ui_outfit_thumbs(items):
        if items[3] >= 0:
            ids = [items[3]]
        elif items[0] >= 0 or items[1] >= 0 or items[2] >= 0:
            top = items[0] if items[0] >= 0 else items[1]
            ids = [j for j in (top, items[2]) if j >= 0]
        else:
            ids = [j for j in (items[5], items[4]) if j >= 0]
        result = []
        for j in ids:
            t = creator_ui_thumb(j, 98 if len(ids) == 1 else 48, 54)
            if t is not None:
                result.append(t)
        return result

    def creator_ui_outfit_label(label):
        if " · " in label:
            garment, archetype = label.split(" · ", 1)
            return garment + "\n{size=13}{color=#c0ced9}" + archetype + "{/color}{/size}"
        return label

screen creator_thumb_card(label, thumb, action_value, is_selected, cw=170, ch=90, tw=154, th=50, horizontal=False):
    if thumb is None:
        button:
            style "creator_chip"
            xysize (cw, ch)
            selected is_selected
            action action_value
            fixed:
                text label style "creator_card_text" align (0.5, 0.5) text_align 0.5
    else:
        button:
            style "creator_chip"
            xysize (cw, ch)
            padding (7, 6)
            selected is_selected
            action action_value
            if horizontal:
                hbox:
                    yalign 0.5
                    spacing 8
                    frame:
                        xysize (tw + 4, th + 4)
                        padding (2, 2)
                        yalign 0.5
                        background Frame("art/ui/creator_thumb_bg.webp", 10, 10)
                        add thumb align (0.5, 0.5)
                    text label style "creator_card_text" xalign 0.0 text_align 0.0 yalign 0.5 xmaximum (cw - tw - 26)
            else:
                vbox:
                    align (0.5, 0.5)
                    spacing 4
                    frame:
                        xysize (tw + 4, th + 4)
                        padding (2, 2)
                        xalign 0.5
                        background Frame("art/ui/creator_thumb_bg.webp", 10, 10)
                        add thumb align (0.5, 0.5)
                    text label style "creator_card_text" xalign 0.5 text_align 0.5 xmaximum (cw - 14)

screen creator_outfit_card(label, items, action_value, is_selected):
    $ thumbs = creator_ui_outfit_thumbs(items)
    if not thumbs:
        button:
            style "creator_chip"
            xysize (288, 72)
            selected is_selected
            action action_value
            fixed:
                text creator_ui_outfit_label(label) style "creator_card_text" align (0.5, 0.5) text_align 0.5
    else:
        button:
            style "creator_chip"
            xysize (288, 72)
            padding (6, 5)
            selected is_selected
            action action_value
            hbox:
                yalign 0.5
                spacing 10
                frame:
                    xysize (108, 62)
                    padding (4, 4)
                    yalign 0.5
                    background Frame("art/ui/creator_thumb_bg.webp", 10, 10)
                    hbox:
                        align (0.5, 0.5)
                        spacing 2
                        for thumb in thumbs:
                            add thumb yalign 0.5
                text creator_ui_outfit_label(label) style "creator_card_text" xalign 0.0 text_align 0.0 yalign 0.5 xmaximum 156

screen creator_ui(in_game=False):
    style_prefix "edit"
    add "art/ui/studio_bg_1280.webp"
    # Header
    text "МОСКВА   /   НОВАЯ ЖИЗНЬ" pos (28, 14) color "#91e3cc" size 14 bold True
    text "Редактор персонажа" pos (28, 32) size 28 bold True color "#f6f3ef"
    hbox:
        xpos 1252
        xanchor 1.0
        ypos 22
        spacing 10
        textbutton "Случайный образ" action Function(randomize_creator16, in_game) text_size 15 padding (14, 7) style "creator_chip" text_style "creator_chip_text"
        if in_game:
            textbutton "Закрыть" action Hide("creator_modal") text_size 15 padding (14, 7) style "creator_chip" text_style "creator_chip_text"
        else:
            textbutton "В меню" action MainMenu(confirm=True) text_size 15 padding (14, 7) style "creator_chip" text_style "creator_chip_text"

    # Left live realistic preview column
    hbox:
        pos (28, 76)
        spacing 6
        textbutton "Рост" style "creator_chip" text_style "creator_chip_text" xsize 92 selected (not creator_face_zoom and not creator_show_lingerie) action [SetVariable("creator_face_zoom", False), SetVariable("creator_show_lingerie", False)]
        textbutton "Лицо" style "creator_chip" text_style "creator_chip_text" xsize 92 selected creator_face_zoom action [SetVariable("creator_face_zoom", True), SetVariable("creator_show_lingerie", False)]
        textbutton "Бельё" style "creator_chip" text_style "creator_chip_text" xsize 92 selected (creator_show_lingerie and not creator_face_zoom) action [SetVariable("creator_face_zoom", False), SetVariable("creator_show_lingerie", True)]

    frame:
        pos (28, 112)
        xysize (288, 536)
        padding (6, 4)
        background "art/ui/pedestal_creator.webp"
        fixed:
            xysize (276, 528)
            for pic, xx, yy in hero_layers16("base" if creator_show_lingerie else start_outfit, hair_id, 258, 518, 9, 4, face_zoom=creator_face_zoom, lingerie=start_lingerie, stockings=start_stockings, wear=creator_outfit_wear(), prefer_creator_hair=True):
                add pic pos (xx, yy)

    frame:
        pos (28, 654)
        xysize (288, 50)
        padding (8, 5)
        background Frame("art/ui/panel_dark.webp", 22, 22)
        vbox:
            align (0.5, 0.5)
            spacing 1
            text ("%s, %d  ·  %s" % (chosen_name(), years, height_label16())) size 14 color "#91e3cc" xalign 0.5

    # Right tabbed panel
    hbox:
        pos (332, 74)
        spacing 8
        textbutton "1. Лицо и волосы" style "creator_tab" text_style "creator_tab_text" selected (creator_tab == 0) action SetVariable("creator_tab", 0)
        textbutton "2. Рост, кожа и пирсинг" style "creator_tab" text_style "creator_tab_text" selected (creator_tab == 1) action SetVariable("creator_tab", 1)
        textbutton "3. Гардероб и архетип" style "creator_tab" text_style "creator_tab_text" selected (creator_tab == 2) action SetVariable("creator_tab", 2)

    frame:
        pos (332, 116)
        xysize (920, 526)
        padding (14, 14)
        background Frame("art/ui/panel_dark.webp", 22, 22)
        if creator_tab == 0:
            viewport:
                id "creator_ui_scroll_0"
                xysize (892, 498)
                mousewheel True
                draggable True
                scrollbars "vertical"
                spacing 8
                vscrollbar_xsize 7
                vscrollbar_unscrollable "hide"
                vscrollbar_base_bar Solid("#2c3d4e")
                vscrollbar_thumb Solid("#91b8ae")
                vscrollbar_hover_thumb Solid("#c2f5e5")
                vbox:
                    spacing 8
                    hbox:
                        spacing 14
                        vbox:
                            spacing 3
                            text "Имя" size 14 color "#c0ced9"
                            frame:
                                background Frame("art/ui/input_dark.webp", 12, 12)
                                padding (10, 5)
                                xysize (220, 38)
                                input value VariableInputValue("hero") length 14 pixel_width 198 allow "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюяABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz- " size 18 color "#91e3cc"
                        vbox:
                            spacing 3
                            text "Возраст" size 14 color "#c0ced9"
                            hbox:
                                spacing 8
                                textbutton "−" action SetVariable("years", max(18, years - 1)) sensitive (years > 18) padding (11, 5) text_size 17 style "creator_chip" text_style "creator_chip_text"
                                text str(years) size 20 yalign 0.5 color "#f6f3ef"
                                textbutton "+" action SetVariable("years", min(29, years + 1)) sensitive (years < 29) padding (11, 5) text_size 17 style "creator_chip" text_style "creator_chip_text"
                        vbox:
                            spacing 3
                            text "Макияж" size 14 color "#c0ced9"
                            hbox:
                                spacing 6
                                for idx, mk in enumerate(creator_makeups):
                                    use creator_thumb_card(mk[0], creator_ui_makeup_thumb(mk[1], 80, 62), Function(set_makeup16, idx, in_game), start_makeup == idx, cw=94, ch=102, tw=80, th=62)

                    text ("Причёска (10):  " + hairstyle_label16()) size 15 bold True color "#f6f3ef"
                    grid 5 2:
                        spacing 6
                        for row in creator_hairstyles:
                            use creator_thumb_card(row[1], creator_ui_hair_thumb(row[0], 154, 52), Function(set_hairstyle16, row[0]), hair_style == row[0], cw=170, ch=92, tw=154, th=52)

                    text ("Цвет волос (8):  " + hair_label16()) size 15 bold True color "#f6f3ef"
                    grid 4 2:
                        spacing 7
                        for row in creator_hairs:
                            button:
                                style "creator_chip"
                                xysize (212, 34)
                                padding (12, 4)
                                selected (hair_id == row[0])
                                action Function(set_hair16, row[0])
                                hbox:
                                    yalign 0.5
                                    spacing 10
                                    fixed:
                                        xysize (20, 20)
                                        yalign 0.5
                                        add AlphaMask(Transform(Solid(creator_ui_hair_swatches[row[0]]), xysize=(20, 20)), "art/ui/swatch_mask.webp")
                                        add "art/ui/swatch_ring.webp"
                                    text row[1] style "creator_chip_text" yalign 0.5

                    text ("Цвет глаз (6):  " + eye_label16()) size 15 bold True color "#f6f3ef"
                    hbox:
                        spacing 7
                        for row in creator_eyes:
                            button:
                                style "creator_chip"
                                xysize (140, 34)
                                padding (12, 4)
                                selected (eye_color == row[0])
                                action Function(set_eye16, row[0])
                                hbox:
                                    yalign 0.5
                                    spacing 10
                                    fixed:
                                        xysize (20, 20)
                                        yalign 0.5
                                        add AlphaMask(Transform(Solid(creator_ui_eye_swatches[row[0]]), xysize=(20, 20)), "art/ui/swatch_mask.webp")
                                        add "art/ui/swatch_ring.webp"
                                    text row[1] style "creator_chip_text" yalign 0.5

                    text ("Форма и размер губ (10):  " + lip_label16()) size 15 bold True color "#f6f3ef"
                    grid 5 2:
                        spacing 6
                        for row in creator_lips:
                            textbutton row[1] style "creator_chip" text_style "creator_chip_text" xsize 170 selected (lip_shape == row[0]) action Function(set_lip16, row[0])

        elif creator_tab == 1:
            viewport:
                id "creator_ui_scroll_1"
                xysize (892, 498)
                mousewheel True
                draggable True
                scrollbars "vertical"
                spacing 8
                vscrollbar_xsize 7
                vscrollbar_unscrollable "hide"
                vscrollbar_base_bar Solid("#2c3d4e")
                vscrollbar_thumb Solid("#91b8ae")
                vscrollbar_hover_thumb Solid("#c2f5e5")
                vbox:
                    spacing 16
                    hbox:
                        spacing 14
                        text ("Рост:  " + height_label16()) size 16 bold True color "#f6f3ef" yalign 0.5

                    hbox:
                        spacing 6
                        for row in creator_heights:
                            textbutton row[1] style "creator_chip" text_style "creator_chip_text" xsize 103 ysize 42 selected (height_id == row[0]) action Function(set_height16, row[0])

                    text ("Тон кожи (6):  " + skin_label16()) size 15 bold True color "#f6f3ef"
                    grid 3 2:
                        spacing 8
                        for row in creator_skins:
                            button:
                                style "creator_chip"
                                xysize (282, 54)
                                padding (12, 4)
                                selected (skin_tone == row[0])
                                action Function(set_skin16, row[0])
                                hbox:
                                    yalign 0.5
                                    spacing 10
                                    fixed:
                                        xysize (20, 20)
                                        yalign 0.5
                                        add AlphaMask(Transform(Solid(creator_ui_skin_swatches[row[0]]), xysize=(20, 20)), "art/ui/swatch_mask.webp")
                                        add "art/ui/swatch_ring.webp"
                                    text row[1] style "creator_chip_text" yalign 0.5

                    text ("Пирсинг лица (8):  " + mv3_face_piercing_label()) size 15 bold True color "#f6f3ef"
                    grid 3 3:
                        spacing 6
                        textbutton "Нет" style "creator_chip" text_style "creator_chip_text" xsize 282 ysize 36 selected (mv3_face_piercing == "") action SetVariable("mv3_face_piercing", "")
                        for pk, plbl, _pp in MV3_FACE_PIERCINGS:
                            textbutton plbl style "creator_chip" text_style "creator_chip_text" xsize 282 ysize 36 selected (mv3_face_piercing == pk) action SetVariable("mv3_face_piercing", pk)

                    text ("Пирсинг пупка (4):  " + mv3_navel_piercing_label()) size 15 bold True color "#f6f3ef"
                    hbox:
                        spacing 6
                        textbutton "Нет" style "creator_chip" text_style "creator_chip_text" xsize 120 ysize 36 selected (mv3_navel_piercing == "") action SetVariable("mv3_navel_piercing", "")
                        for pk, plbl, _pp in MV3_NAVEL_PIERCINGS:
                            textbutton plbl style "creator_chip" text_style "creator_chip_text" xsize 184 ysize 36 selected (mv3_navel_piercing == pk) action SetVariable("mv3_navel_piercing", pk)

        elif creator_tab == 2:
            viewport:
                id "creator_ui_scroll_2"
                xysize (892, 498)
                mousewheel True
                draggable True
                scrollbars "vertical"
                spacing 8
                vscrollbar_xsize 7
                vscrollbar_unscrollable "hide"
                vscrollbar_base_bar Solid("#2c3d4e")
                vscrollbar_thumb Solid("#91b8ae")
                vscrollbar_hover_thumb Solid("#c2f5e5")
                vbox:
                    spacing 8
                    text ("1. Основная одежда (15):  " + outfit_label16()) size 15 bold True color "#f6f3ef"
                    grid 3 5:
                        spacing 5
                        for code, title, items in creator_outfits:
                            use creator_outfit_card(title, items, Function(set_outfit16, code, in_game), start_outfit == code)

                    text ("2. Нижнее бельё (5):  " + lingerie_label16()) size 15 bold True color "#ffb5ce"
                    hbox:
                        spacing 6
                        for code, title, brf_id, bra_id in creator_lingeries:
                            use creator_thumb_card(title, creator_ui_thumb(bra_id, 154, 48), Function(set_lingerie16, code, in_game), start_lingerie == code, cw=170, ch=88, tw=154, th=48)

                    text ("3. Чулки (5):  " + stockings_label16()) size 15 bold True color "#ffb5ce"
                    hbox:
                        spacing 6
                        for code, title, st_id in creator_stockings:
                            use creator_thumb_card(title, creator_ui_thumb(st_id, 154, 48), Function(set_stockings16, code, in_game), start_stockings == code, cw=170, ch=88, tw=154, th=48)

                    $ _cfset = check_full_set_bonus(creator_outfit_wear())
                    if _cfset["active"]:
                        text ("★ " + _cfset["label"]) size 13 bold True color "#ffe08a"
                    if not in_game:
                        hbox:
                            spacing 10
                            text ("Архетип (8 шаблонов / 10 в игре):  " + types_ru[persona] + "  ·  " + path_hints[persona]) size 13 bold True color types_accent[persona] yalign 0.5
                            textbutton "Очки (10)" action Show("score_editor") style "creator_chip" text_style "creator_chip_text"
                            textbutton "Характер" action Show("personality10") style "creator_chip" text_style "creator_chip_text"
                        grid 4 2:
                            spacing 5
                            for i, title in enumerate(types_ru):
                                textbutton title style "creator_chip" text_style "creator_chip_text" xsize 214 selected (persona == i) action Function(select_template, i)
                        hbox:
                            spacing 6
                            text "Город:" size 13 color "#c0ced9" yalign 0.5
                            for i, row in enumerate(origins):
                                textbutton row[0] style "creator_chip" text_style "creator_chip_text" selected (city_id == i) action Function(origin14, i)

    # Bottom action bar
    if in_game:
        textbutton "Сохранить изменения" pos (984, 654) action Function(apply_creator_to_game, True) background Frame("art/ui/btn_dark_selected.webp", 12, 12) hover_background Frame("art/ui/btn_dark_hover.webp", 12, 12) text_color "#ffffff" padding (26, 12) text_size 18
    else:
        frame:
            pos (332, 654)
            xysize (590, 50)
            padding (14, 0)
            background Frame("art/ui/panel_dark.webp", 22, 22)
            text "Бирюлёво Восточное  ·  800 ₽  ·  7 дней до оплаты аренды" yalign 0.5 size 15 color "#d5e0e8"
        textbutton "Начать игру в Москве  →" pos (946, 652) action [Function(apply_creator_to_game, False), Return(True)] background Frame("art/ui/btn_dark_selected.webp", 12, 12) hover_background Frame("art/ui/btn_dark_hover.webp", 12, 12) text_color "#ffffff" padding (26, 12) text_size 18

screen creator_modal():
    modal True
    zorder 140
    key "game_menu" action Hide("creator_modal")
    use creator_ui(in_game=True)
