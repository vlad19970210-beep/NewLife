# NewLife visual-0.18 — Independent Per-Item Layered Wardrobe Renderer (Stage 2: All 170/170 Items)
# Zone: visualization only. Does NOT modify raw15, wardrobe171, archetypes, economy, or saves.

init -1 python:
    # Complete 170-item registry: maps every raw15[j] index (0..169) -> independent RGBA layer metadata.
    # Assets live in:
    #   game/art/v18_items/wide_hips_<code>.webp    (retained canonical fallback layers)
    #   game/art/new_stockings/stock_<bk>_<code>.webp (retained canonical and thumbnail fallbacks)
    #   game/art/v18_acc/acc_j<id>.webp             (10 canonical jewelry overlays)
    #   game/art/v18_makeup/mk_j<id>.webp           (10 canonical makeup overlays)
    #   game/art/v18_aux/<bk>_*.webp                (retained canonical hands, chest, thigh and occlusion masks)
    V18_ITEMS = {
        # =====================================================================
        # CAT 0: Куртки и пальто (slot 0 — 15 items)
        # =====================================================================
        0:   {"code": "j002",       "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#90a078", "br": 0.14, "sat": 0.85},  # Бомбер (хаки)
        1:   {"code": "j001",       "slot": 0, "subtype": "jacket", "sleeves": True},                                                # Тренч (беж)
        2:   {"code": "j002",       "slot": 0, "subtype": "jacket", "sleeves": True},                                                # Косуха (чёрная кожа)
        3:   {"code": "j003",       "slot": 0, "subtype": "jacket", "sleeves": True},                                                # Пуховик голубой
        16:  {"code": "j003",       "slot": 0, "subtype": "jacket", "sleeves": True, "hue": 145, "tint": "#ffd0e4", "sat": 1.15},    # Пуховик (Bimbo розовый)
        17:  {"code": "j002",       "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#9e3c4c", "br": 0.08, "con": 1.12},    # Байкерка (бордо панк)
        18:  {"code": "j001",       "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#4a505c", "sat": 0.18, "br": -0.30, "con": 1.18}, # Шинель (графит)
        19:  {"code": "j003",       "slot": 0, "subtype": "jacket", "sleeves": True, "hue": -105, "tint": "#8ea078", "br": -0.14},   # Парка (олива)
        20:  {"code": "tpl_blazer", "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#ede4d6", "br": 0.06, "con": 1.05},    # Жакет (кремовый)
        21:  {"code": "j001",       "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#f8e2ec", "br": 0.14, "con": 0.92},    # Меховое пальто (пудровое)
        22:  {"code": "j002",       "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#7294cc", "br": 0.22, "sat": 1.20},    # Джинсовка (индиго)
        23:  {"code": "j001",       "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#363842", "sat": 0.12, "br": -0.38, "con": 1.22}, # Плащ (чёрный гот)
        24:  {"code": "j001",       "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#cc9866", "sat": 1.25, "br": -0.08},   # Дафлкот (кэмел)
        25:  {"code": "tpl_blazer", "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#445a84", "br": -0.22, "con": 1.12},   # Блейзер (тёмно-синий)
        167: {"code": "tpl_blazer", "slot": 0, "subtype": "jacket", "sleeves": True, "tint": "#4a4e5a", "sat": 0.14, "br": -0.18, "con": 1.10}, # Блейзер карьеристки

        # =====================================================================
        # CAT 1: Верх (slot 1 — 17 items)
        # =====================================================================
        10:  {"code": "j011", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": False, "low_cut": False, "tint": "#d8c4b0", "br": 0.04},         # Джемпер (тёплый беж)
        11:  {"code": "j011", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": False, "low_cut": False},                                         # Худи
        26:  {"code": "j152", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": True, "cropped": True,  "tint": "#ffb8d6", "br": 0.18, "sat": 1.35}, # Топ с бантом (розовый)
        27:  {"code": "j030", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": True,  "low_cut": False, "tint": "#3c3e48", "br": -0.45, "con": 1.15}, # Лонгслив (чёрный)
        28:  {"code": "j030", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": True,  "low_cut": False, "tint": "#6e3850", "br": -0.32, "con": 1.12}, # Блуза (бордо гот)
        29:  {"code": "j011", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": False, "low_cut": False, "tint": "#96a89c", "br": 0.02},         # Свитер (шалфей)
        30:  {"code": "j030", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": True,  "low_cut": True},                                         # Рубашка (белая шёлк)
        31:  {"code": "j147", "slot": 1, "subtype": "top", "sleeves": False, "tuck": True,  "low_cut": True,  "tint": "#f498c0", "br": 0.36, "sat": 1.35}, # Бюстье (розовое)
        32:  {"code": "tpl_turtleneck", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": False, "low_cut": False, "tint": "#525864", "br": -0.28, "con": 1.16}, # Водолазка (графит)
        33:  {"code": "j147", "slot": 1, "subtype": "top", "sleeves": False, "tuck": True,  "low_cut": True,  "tint": "#842640", "br": 0.08, "con": 1.15}, # Корсаж (винный)
        34:  {"code": "j011", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": False, "low_cut": False, "tint": "#c8b0c8", "br": 0.06},         # Кардиган (лавандовый)
        35:  {"code": "j030", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": True,  "low_cut": False, "tint": "#b8d0ee", "br": -0.05},        # Поло (небесно-голубое)
        147: {"code": "j147", "slot": 1, "subtype": "top", "sleeves": False, "tuck": True,  "low_cut": True},                                          # Корсет со шнуровкой
        152: {"code": "j152", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": False, "cropped": True},                                         # Фитнес кроп-топ
        166: {"code": "j011", "slot": 1, "subtype": "top", "sleeves": True,  "tuck": False, "low_cut": False, "tint": "#a882ee", "br": 0.02, "sat": 1.35}, # Стримерский оверсайз-топ
        168: {"code": "j147", "slot": 1, "subtype": "top", "sleeves": False, "tuck": True,  "low_cut": True,  "tint": "#26222c", "con": 1.38, "br": -0.04}, # VIP латекс-корсет
        169: {"code": "j152", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": False, "cropped": True, "tint": "#44a8c8", "br": 0.04, "sat": 1.35}, # Про-компрессионный топ

        # =====================================================================
        # CAT 2: Юбки (slot 2 — 14 items)
        # =====================================================================
        6:   {"code": "j006",     "slot": 2, "subtype": "skirt"},                                                      # Юбка в клетку
        7:   {"code": "j007",     "slot": 2, "subtype": "skirt"},                                                      # Джинсовая юбка
        36:  {"code": "j006",     "slot": 2, "subtype": "skirt", "tint": "#f8b4d4", "br": 0.22, "sat": 1.25},          # Баллон (розовая)
        37:  {"code": "j006",     "slot": 2, "subtype": "skirt", "tint": "#c44454", "sat": 1.30},                      # Шотландка (красная клетка)
        38:  {"code": "j151",     "slot": 2, "subtype": "skirt", "tint": "#4e3454", "br": 0.04, "con": 1.10},          # Годе (сливовая)
        39:  {"code": "j151",     "slot": 2, "subtype": "skirt", "tint": "#8a9a8c", "br": 0.26},                       # Миди (оливковая)
        40:  {"code": "j151",     "slot": 2, "subtype": "skirt", "tint": "#485c82", "br": 0.14},                       # Карандаш (синяя)
        41:  {"code": "j007",     "slot": 2, "subtype": "skirt", "tint": "#f2a8c2", "hue": 145, "br": 0.16},           # Тюльпан (нежно-розовая)
        42:  {"code": "j148",     "slot": 2, "subtype": "skirt", "tint": "#4e4856", "con": 1.22, "br": 0.04},          # Мини с цепью (чёрная панк)
        43:  {"code": "tpl_maxi", "slot": 2, "subtype": "skirt"},                                                      # Макси (длинная гот)
        44:  {"code": "j006",     "slot": 2, "subtype": "skirt", "tint": "#e8d6b8", "br": 0.18, "sat": 0.85},          # Солнце (кремовая)
        45:  {"code": "j007",     "slot": 2, "subtype": "skirt", "tint": "#b49e8a", "sat": 0.55, "br": 0.08},          # Твидовая (коричневый твид)
        148: {"code": "j148",     "slot": 2, "subtype": "skirt"},                                                      # Кожаная мини-юбка
        151: {"code": "j151",     "slot": 2, "subtype": "skirt"},                                                      # Юбка-карандаш офисная

        # =====================================================================
        # CAT 3: Платья (slot 3 — 15 items)
        # =====================================================================
        4:   {"code": "j004", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": False},                                          # Платье в цветах
        5:   {"code": "j005", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": False},                                          # Платье из сатина
        46:  {"code": "j149", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": True,   "tint": "#ffe0f0", "br": 0.08},           # Зефир (нежно-розовое)
        47:  {"code": "j150", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": False, "tint": "#843648", "br": 0.08},           # Гранж (тёмно-бордовое)
        48:  {"code": "j005", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": False, "tint": "#7c2642", "br": 0.14, "con": 1.15}, # Вечернее (бордовый бархат)
        49:  {"code": "j004", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": False, "tint": "#c8e0f8", "hue": -35},           # Сарафан (голубой летний)
        50:  {"code": "j005", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": False, "tint": "#445a88", "br": 0.16},           # Футляр (тёмно-синий)
        51:  {"code": "j146", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": True,  "tint": "#c8385c", "br": 0.18, "sat": 1.30}, # Коктейльное (рубиновое)
        52:  {"code": "j146", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": True,  "tint": "#d838c8", "br": 0.22, "sat": 1.45}, # Неон (фуксия)
        53:  {"code": "j005", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": False, "tint": "#383e66", "br": 0.08, "con": 1.15}, # Полночь (ночной синий)
        54:  {"code": "j004", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": False, "tint": "#e6d0f4", "hue": 45},            # Прованс (лавандовое)
        55:  {"code": "j005", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": False, "tint": "#ece4da", "br": 0.42, "sat": 0.35}, # Жемчуг (жемчужно-белое)
        146: {"code": "j146", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": True},                                           # Клубное мини-платье
        149: {"code": "j149", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": True},                                           # Розовое атласное мини
        150: {"code": "j150", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True,  "high_hem": False},                                          # Готическое кружевное

        # =====================================================================
        # CAT 4: Трусы (slot 4 — 16 items)
        # =====================================================================
        12:  {"code": "j158", "slot": 4, "subtype": "panties", "tint": "#f4d8e2"},                                    # Трусы из хлопка (нежно-розовые)
        13:  {"code": "j154", "slot": 4, "subtype": "panties"},                                                       # Кружевные трусы (чёрные)
        56:  {"code": "j158", "slot": 4, "subtype": "panties", "tint": "#ffb8d8", "sat": 1.30},                       # Слипы (розовые)
        57:  {"code": "j160", "slot": 4, "subtype": "panties", "tint": "#524c62", "br": 0.08},                        # Контраст (панк)
        58:  {"code": "j154", "slot": 4, "subtype": "panties", "tint": "#4a3254", "br": 0.06},                        # Гипюр (тёмно-сливовый)
        59:  {"code": "j158", "slot": 4, "subtype": "panties", "tint": "#e8dfd2"},                                    # Рубчик (кремовые)
        60:  {"code": "j156", "slot": 4, "subtype": "panties", "tint": "#e8c4a8", "hue": 35, "br": 0.14},             # Атлас (шампань)
        61:  {"code": "j158", "slot": 4, "subtype": "panties", "tint": "#f8a8c4", "sat": 1.25},                       # Бантик (розовые)
        62:  {"code": "j156", "slot": 4, "subtype": "panties", "tint": "#a83444", "con": 1.15},                       # Клетка (красные панк)
        63:  {"code": "j154", "slot": 4, "subtype": "panties", "con": 1.18, "alpha": 0.88},                           # Сеточка (полупрозрачные)
        64:  {"code": "j158", "slot": 4, "subtype": "panties", "tint": "#fff6d8"},                                    # Ромашки (молочные)
        65:  {"code": "j158", "slot": 4, "subtype": "panties", "tint": "#c8daf0"},                                    # Кант (небесно-голубые)
        154: {"code": "j154", "slot": 4, "subtype": "panties"},                                                       # Чёрное кружево (трусы)
        156: {"code": "j156", "slot": 4, "subtype": "panties"},                                                       # Красный атлас (трусы)
        158: {"code": "j158", "slot": 4, "subtype": "panties"},                                                       # Белое кружево (трусы)
        160: {"code": "j160", "slot": 4, "subtype": "panties"},                                                       # Стрепы откровенные (трусы)

        # =====================================================================
        # CAT 5: Бюстгальтеры (slot 5 — 16 items)
        # =====================================================================
        14:  {"code": "j159", "slot": 5, "subtype": "bra", "tint": "#f4d8e2"},                                        # Бюстгальтер (хлопок)
        15:  {"code": "j155", "slot": 5, "subtype": "bra"},                                                           # Кружевной лиф (чёрный)
        66:  {"code": "j159", "slot": 5, "subtype": "bra", "tint": "#ffb8d8", "sat": 1.30},                           # Балконет (розовый)
        67:  {"code": "j161", "slot": 5, "subtype": "bra", "tint": "#524c62", "br": 0.08},                            # Спортивный (панк)
        68:  {"code": "j155", "slot": 5, "subtype": "bra", "tint": "#4a3254", "br": 0.06},                            # Гипюр (тёмно-сливовый)
        69:  {"code": "j159", "slot": 5, "subtype": "bra", "tint": "#e8dfd2"},                                        # Хлопок (кремовый)
        70:  {"code": "j159", "slot": 5, "subtype": "bra", "tint": "#c8daf0"},                                        # Классика (голубой)
        71:  {"code": "j157", "slot": 5, "subtype": "bra", "tint": "#f292b8", "hue": -18, "br": 0.14},                # Пуш-ап (розовый атлас)
        72:  {"code": "j157", "slot": 5, "subtype": "bra", "tint": "#a83444", "con": 1.15},                           # Топ в клетку (панк)
        73:  {"code": "j155", "slot": 5, "subtype": "bra", "con": 1.18, "alpha": 0.90},                               # Бралетт (кружевной)
        74:  {"code": "j159", "slot": 5, "subtype": "bra", "tint": "#fff6d8"},                                        # Мягкая чашка (молочный)
        75:  {"code": "j157", "slot": 5, "subtype": "bra", "tint": "#e8c4a8", "hue": 35, "br": 0.14},                 # Бандо (шампань)
        155: {"code": "j155", "slot": 5, "subtype": "bra"},                                                           # Чёрное кружево (бра)
        157: {"code": "j157", "slot": 5, "subtype": "bra"},                                                           # Красный атлас (бра)
        159: {"code": "j159", "slot": 5, "subtype": "bra"},                                                           # Белое кружево (бра)
        161: {"code": "j161", "slot": 5, "subtype": "bra"},                                                           # Стрепы откровенные (бра)

        # =====================================================================
        # CAT 6: Брюки и джинсы (slot 2 — 13 items)
        # =====================================================================
        8:   {"code": "j008",         "slot": 2, "subtype": "pants", "pant_fit": "straight"},                                                    # Джинсы
        9:   {"code": "j009",         "slot": 2, "subtype": "pants", "pant_fit": "straight"},                                                    # Брюки (чёрные)
        76:  {"code": "tpl_flare",    "slot": 2, "subtype": "pants", "pant_fit": "wide",     "tint": "#c4dcff", "br": 0.08, "sat": 1.12},         # Клёш (голубой деним)
        77:  {"code": "j077",         "slot": 2, "subtype": "pants", "pant_fit": "straight"},                                                    # Карго (хаки)
        78:  {"code": "tpl_palazzo",  "slot": 2, "subtype": "pants", "pant_fit": "wide",     "tint": "#606472", "sat": 0.18, "br": 0.08},         # Палаццо (графит)
        79:  {"code": "j008",         "slot": 2, "subtype": "pants", "pant_fit": "straight", "tint": "#b8c6d8", "br": 0.16, "sat": 0.65},        # Прямые (светлый деним)
        80:  {"code": "j009",         "slot": 2, "subtype": "pants", "pant_fit": "straight", "tint": "#687898", "br": 0.12},                     # Со стрелкой (тёмно-синие)
        81:  {"code": "j153",         "slot": 2, "subtype": "pants", "pant_fit": "slim",     "tint": "#6e88b8", "br": 0.16},                     # Скинни (синие)
        82:  {"code": "j008",         "slot": 2, "subtype": "pants", "pant_fit": "straight", "tint": "#586070", "sat": 0.35, "br": -0.14, "con": 1.18}, # Джинсы гранж
        83:  {"code": "j009",         "slot": 2, "subtype": "pants", "pant_fit": "straight", "tint": "#843652", "br": 0.12, "con": 1.15},        # Бархат (винный)
        84:  {"code": "tpl_culottes", "slot": 2, "subtype": "pants", "pant_fit": "straight", "short_legs": True, "tint": "#c4b098", "br": 0.12},                     # Кюлоты (бежевые)
        85:  {"code": "j009",         "slot": 2, "subtype": "pants", "pant_fit": "straight", "tint": "#c8b294", "br": 0.32},                     # Чиносы (песочные)
        153: {"code": "j153",         "slot": 2, "subtype": "pants", "pant_fit": "slim"},                                                        # Леггинсы спортивные

        # =====================================================================
        # CAT 7: Чулки (slot 6 — 14 items)
        # =====================================================================
        86:  {"code": "white_thigh",  "slot": 6, "subtype": "stockings", "tint": "#ffb8d8", "alpha": 0.85},           # Розовый шёлк
        87:  {"code": "sheer_black",  "slot": 6, "subtype": "stockings", "tint": "#6e5288", "con": 1.20},             # Полосатые (панк)
        88:  {"code": "fishnet",      "slot": 6, "subtype": "stockings", "con": 1.25},                                # Паутинка
        89:  {"code": "white_thigh",  "slot": 6, "subtype": "stockings", "tint": "#e6dcc8", "alpha": 0.92},           # Вязаные (кремовые)
        90:  {"code": "sheer_black",  "slot": 6, "subtype": "stockings", "tint": "#9098a8", "br": 0.12},              # Графит
        91:  {"code": "white_thigh",  "slot": 6, "subtype": "stockings", "tint": "#f8c8dc", "alpha": 0.88},           # С сердечками
        92:  {"code": "fishnet",      "slot": 6, "subtype": "stockings"},                                             # Сетка
        93:  {"code": "lace_garters", "slot": 6, "subtype": "stockings"},                                             # Кружево
        94:  {"code": "sheer_black",  "slot": 6, "subtype": "stockings", "alpha": 0.80},                              # В горох
        95:  {"code": "sheer_black",  "slot": 6, "subtype": "stockings", "con": 1.15},                                # Со швом
        162: {"code": "sheer_black",  "slot": 6, "subtype": "stockings"},                                             # Чёрные чулки с кружевом
        163: {"code": "fishnet",      "slot": 6, "subtype": "stockings"},                                             # Чулки в сетку
        164: {"code": "lace_garters", "slot": 6, "subtype": "stockings"},                                             # Чулки с подвязками
        165: {"code": "white_thigh",  "slot": 6, "subtype": "stockings"},                                             # Белые высокие чулки

        # =====================================================================
        # CAT 8: Колготки (slot 7 — 10 items)
        # =====================================================================
        96:  {"code": "tights_sheer",   "slot": 7, "subtype": "tights", "tint": "#f4bcc8", "alpha": 0.72},              # Пудровые
        97:  {"code": "tights_plaid",   "slot": 7, "subtype": "tights"},                                                # В клетку
        98:  {"code": "fishnet",        "slot": 7, "subtype": "stockings"},                                             # Сетка (колготки)
        99:  {"code": "tights_ribbed",  "slot": 7, "subtype": "tights"},                                                # Лапша (плотные)
        100: {"code": "tights_sheer",   "slot": 7, "subtype": "tights", "tint": "#4a5264", "alpha": 0.76},              # Дымчатые
        101: {"code": "tights_sparkle", "slot": 7, "subtype": "tights"},                                                # С искрами
        102: {"code": "tights_diamond", "slot": 7, "subtype": "tights"},                                                # Ромбики
        103: {"code": "tights_opaque",  "slot": 7, "subtype": "tights"},                                                # Ночные (чёрные плотные)
        104: {"code": "tights_polka",   "slot": 7, "subtype": "tights"},                                                # Горошек
        105: {"code": "tights_sheer",   "slot": 7, "subtype": "tights", "tint": "#8a5c3e", "alpha": 0.84},              # Капучино

        # =====================================================================
        # CAT 9: Обувь (slot 8 — 10 items)
        # =====================================================================
        106: {"code": "j106", "slot": 8, "subtype": "shoes", "shoe_height": "low",  "foot_mode": "pump"},             # Туфли с бантом (розовые)
        107: {"code": "j107", "slot": 8, "subtype": "shoes", "shoe_height": "high", "foot_mode": "closed"},           # Берцы
        108: {"code": "j108", "slot": 8, "subtype": "shoes", "shoe_height": "high", "foot_mode": "closed"},           # Сапоги (до колена)
        109: {"code": "j109", "slot": 8, "subtype": "shoes", "shoe_height": "low",  "foot_mode": "pump"},             # Балетки
        110: {"code": "j110", "slot": 8, "subtype": "shoes", "shoe_height": "low",  "foot_mode": "pump"},             # Лодочки
        111: {"code": "j111", "slot": 8, "subtype": "shoes", "shoe_height": "low",  "foot_mode": "open"},             # Платформа (босоножки на каблуке)
        112: {"code": "j112", "slot": 8, "subtype": "shoes", "shoe_height": "low",  "foot_mode": "closed"},           # Кеды
        113: {"code": "j113", "slot": 8, "subtype": "shoes", "shoe_height": "high", "foot_mode": "closed"},           # Ботильоны
        114: {"code": "j114", "slot": 8, "subtype": "shoes", "shoe_height": "low",  "foot_mode": "closed"},           # Лоферы
        115: {"code": "j115", "slot": 8, "subtype": "shoes", "shoe_height": "high", "foot_mode": "closed"},           # Ботфорты (выше колена)

        # =====================================================================
        # CAT 10: Украшения (slot 9 — 10 items)
        # =====================================================================
        116: {"code": "acc_j116", "slot": 9, "subtype": "jewelry"},  # Сердце
        117: {"code": "acc_j117", "slot": 9, "subtype": "jewelry"},  # Цепочка
        118: {"code": "acc_j118", "slot": 9, "subtype": "jewelry"},  # Чокер
        119: {"code": "acc_j119", "slot": 9, "subtype": "jewelry"},  # Камея
        120: {"code": "acc_j120", "slot": 9, "subtype": "jewelry"},  # Жемчуг
        121: {"code": "acc_j121", "slot": 9, "subtype": "jewelry"},  # Кристалл
        122: {"code": "acc_j122", "slot": 9, "subtype": "jewelry"},  # Кольца
        123: {"code": "acc_j123", "slot": 9, "subtype": "jewelry"},  # Крест
        124: {"code": "acc_j124", "slot": 9, "subtype": "jewelry"},  # Цветок
        125: {"code": "acc_j125", "slot": 9, "subtype": "jewelry"},  # Соты

        # =====================================================================
        # CAT 11: Причёски (slot 10 — 10 items -> mapped to canonical hair overlays)
        # =====================================================================
        126: {"code": "high_pony",     "slot": 10, "subtype": "hair"},                 # Высокий хвост
        127: {"code": "long_straight", "slot": 10, "subtype": "hair", "pink_hint": True}, # Розовые пряди
        128: {"code": "bangs_layers",  "slot": 10, "subtype": "hair"},                 # Чёлка
        129: {"code": "twin_tails",    "slot": 10, "subtype": "hair"},                 # Коса / два хвоста
        130: {"code": "shoulder_bob",  "slot": 10, "subtype": "hair"},                 # Каре
        131: {"code": "long_waves",    "slot": 10, "subtype": "hair"},                 # Волны
        132: {"code": "messy_bun",     "slot": 10, "subtype": "hair"},                 # Два пучка / пучок
        133: {"code": "long_straight", "slot": 10, "subtype": "hair", "no_pink_shortcut": True}, # Длинные (в выбранном цвете)
        134: {"code": "pixie",         "slot": 10, "subtype": "hair"},                 # Пикси
        135: {"code": "short_bob",     "slot": 10, "subtype": "hair"},                 # Низкий хвост / боб

        # =====================================================================
        # CAT 12: Макияж (slot 11 — 10 items)
        # =====================================================================
        136: {"code": "mk_j136", "slot": 11, "subtype": "makeup"},  # Глянец
        137: {"code": "mk_j137", "slot": 11, "subtype": "makeup"},  # Стрелки
        138: {"code": "mk_j138", "slot": 11, "subtype": "makeup"},  # Смоки
        139: {"code": "mk_j139", "slot": 11, "subtype": "makeup"},  # Нюд
        140: {"code": "mk_j140", "slot": 11, "subtype": "makeup"},  # Классика
        141: {"code": "mk_j141", "slot": 11, "subtype": "makeup"},  # Сияние
        142: {"code": "mk_j142", "slot": 11, "subtype": "makeup"},  # Неон
        143: {"code": "mk_j143", "slot": 11, "subtype": "makeup"},  # Вишня
        144: {"code": "mk_j144", "slot": 11, "subtype": "makeup"},  # Персик
        145: {"code": "mk_j145", "slot": 11, "subtype": "makeup"},  # Вино

        # =====================================================================
        # WAVE 1: Новая одежда архетипов Slut / Domina / Alt (170..187)
        # =====================================================================
        170: {"code": "i170", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": False},  # Атласный халтер (рубин) (Slut)
        171: {"code": "i171", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": True},  # Кроп-корсет с люрексом (Slut)
        172: {"code": "i172", "slot": 2, "subtype": "skirt"},  # Лаковая мини-юбка (бордо) (Slut)
        173: {"code": "i173", "slot": 2, "subtype": "skirt"},  # Мини со шнуровкой (чёрн.) (Slut)
        174: {"code": "i174", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True, "high_hem": True},  # Мини в пайетках (серебро) (Slut)
        175: {"code": "i175", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": False},  # Миди с вырезом (алое) (Slut)
        176: {"code": "i176", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": True},  # Асимметр. кожаный топ (Domina)
        177: {"code": "i177", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": True},  # Бархатный корсет (винный) (Domina)
        178: {"code": "i178", "slot": 2, "subtype": "skirt"},  # Лаковая юбка-карандаш (Domina)
        179: {"code": "i179", "slot": 2, "subtype": "pants"},  # Кожаные брюки (чёрные) (Domina)
        180: {"code": "i180", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True, "high_hem": False},  # Бюстье в пол с разрезом (Domina)
        181: {"code": "i181", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": False},  # Атласное миди (бордо) (Domina)
        182: {"code": "i182", "slot": 1, "subtype": "top", "sleeves": True, "tuck": False, "low_cut": False},  # Тишка + полосатый лонг (Alt)
        183: {"code": "i183", "slot": 1, "subtype": "top", "sleeves": False, "tuck": False, "low_cut": True},  # Кроп-топ с ремешками (Alt)
        184: {"code": "i184", "slot": 2, "subtype": "skirt"},  # Юбка в складку с ремнём (Alt)
        185: {"code": "i185", "slot": 2, "subtype": "pants"},  # Карго-парашюты (хаки) (Alt)
        186: {"code": "i186", "slot": 3, "subtype": "dress", "sleeves": True, "low_cut": False, "high_hem": True},  # Сарафан + белая футболка (Alt)
        187: {"code": "i187", "slot": 3, "subtype": "dress", "sleeves": True, "low_cut": False, "high_hem": True},  # Туника с сеткой (сирень) (Alt)
        # WAVE 2: Новая одежда архетипов Bimbo / Prep / Prude (188..205)
        188: {"code": "i188", "slot": 1, "subtype": "top", "sleeves": False, "low_cut": True, "high_hem": False},  # Розовый атласный бюстье (Bimbo)
        189: {"code": "i189", "slot": 1, "subtype": "top", "sleeves": True, "low_cut": False, "high_hem": False},  # Кардиган с меховой отделкой (Bimbo)
        190: {"code": "i190", "slot": 2, "subtype": "skirt", "sleeves": False, "low_cut": False, "high_hem": True},  # Джинсовая мини со стразами (Bimbo)
        191: {"code": "i191", "slot": 2, "subtype": "pants", "sleeves": False, "low_cut": False, "high_hem": False},  # Велюровые клёш-брюки (Bimbo)
        192: {"code": "i192", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True, "high_hem": True},  # Розовое мини со сборкой (Bimbo)
        193: {"code": "i193", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True, "high_hem": True},  # Блестящее мини на запах (Bimbo)
        194: {"code": "i194", "slot": 1, "subtype": "top", "sleeves": True, "low_cut": False, "high_hem": False},  # Укороченный твидовый жакет (Prep)
        195: {"code": "i195", "slot": 1, "subtype": "top", "sleeves": True, "low_cut": False, "high_hem": False},  # Жилет аргайл с рубашкой (Prep)
        196: {"code": "i196", "slot": 2, "subtype": "skirt", "sleeves": False, "low_cut": False, "high_hem": True},  # Клетчатая теннисная юбка (Prep)
        197: {"code": "i197", "slot": 2, "subtype": "pants", "sleeves": False, "low_cut": False, "high_hem": False},  # Кремовые классические брюки (Prep)
        198: {"code": "i198", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": True},  # Твидовое мини с пуговицами (Prep)
        199: {"code": "i199", "slot": 3, "subtype": "dress", "sleeves": True, "low_cut": False, "high_hem": True},  # Трикотажное платье-поло (Prep)
        200: {"code": "i200", "slot": 1, "subtype": "top", "sleeves": True, "low_cut": False, "high_hem": False},  # Блузка с воротничком (Prude)
        201: {"code": "i201", "slot": 1, "subtype": "top", "sleeves": True, "low_cut": False, "high_hem": False},  # Свитер крупной вязки (Prude)
        202: {"code": "i202", "slot": 2, "subtype": "skirt", "sleeves": False, "low_cut": False, "high_hem": False},  # Цветочная юбка-миди (Prude)
        203: {"code": "i203", "slot": 2, "subtype": "skirt", "sleeves": False, "low_cut": False, "high_hem": False},  # Вельветовая юбка-миди (Prude)
        204: {"code": "i204", "slot": 3, "subtype": "dress", "sleeves": True, "low_cut": False, "high_hem": False},  # Скромное миди (шалфей) (Prude)
        205: {"code": "i205", "slot": 3, "subtype": "dress", "sleeves": True, "low_cut": False, "high_hem": False},  # Синий сарафан-миди с блузкой (Prude)
        # WAVE 3: Новая одежда архетипов Punk / Goth (206..217)
        206: {"code": "i206", "slot": 1, "subtype": "top", "sleeves": False, "low_cut": False, "high_hem": False},  # Гранж-кроп-футболка (Punk)
        207: {"code": "i207", "slot": 1, "subtype": "top", "sleeves": True, "low_cut": False, "high_hem": False},  # Косуха-жилетка с шипами (Punk)
        208: {"code": "i208", "slot": 2, "subtype": "skirt", "sleeves": False, "low_cut": False, "high_hem": True},  # Клетчатая панк-мини с цепью (Punk)
        209: {"code": "i209", "slot": 2, "subtype": "pants", "sleeves": False, "low_cut": False, "high_hem": False},  # Рваные гранж-джинсы (Punk)
        210: {"code": "i210", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True, "high_hem": True},  # Клетчатое мини на молнии (Punk)
        211: {"code": "i211", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": False, "high_hem": True},  # Деним-мини со шнуровкой (Punk)
        212: {"code": "i212", "slot": 1, "subtype": "top", "sleeves": False, "low_cut": True, "high_hem": False},  # Бархатный корсет с кружевом (Goth)
        213: {"code": "i213", "slot": 1, "subtype": "top", "sleeves": True, "low_cut": False, "high_hem": False},  # Сливовый бархатный лонгслив (Goth)
        214: {"code": "i214", "slot": 2, "subtype": "skirt", "sleeves": False, "low_cut": False, "high_hem": True},  # Кружевная асимметричная мини (Goth)
        215: {"code": "i215", "slot": 2, "subtype": "pants", "sleeves": False, "low_cut": False, "high_hem": False},  # Бархатные брюки-палаццо (Goth)
        216: {"code": "i216", "slot": 3, "subtype": "dress", "sleeves": True, "low_cut": False, "high_hem": False},  # Викторианское бархатное миди (Goth)
        217: {"code": "i217", "slot": 3, "subtype": "dress", "sleeves": False, "low_cut": True, "high_hem": True},  # Брокатовое мини с корсетом (Goth)
    }

    def visual18_physiology_state():
        """
        Read-only visual adapter for physiology parameters calculated by [GPT Chat].
        Reads optional store attributes safely without mutating gameplay state or inventing formulas:
          - phys_weight   (float, kg, baseline ~56.0)
          - phys_body_fat (float, %,  baseline ~22.0)
          - phys_muscle   (float, 0..100, baseline ~35.0)
          - phys_bust     (float, cm, baseline ~88.0)
          - phys_waist    (float, cm, baseline ~62.0)
          - phys_hips     (float, cm, baseline ~92.0)
          - phys_tan      (float, 0..100, optional skin tan hook)
          - phys_blush    (float, 0..100, optional blush hook)
          - phys_fatigue  (float, 0..100, optional fatigue hook)
        Returns read-only dict of visual hints.
        """
        raw = {
            "weight":   getattr(store, "phys_weight", None),
            "body_fat": getattr(store, "phys_body_fat", None),
            "muscle":   getattr(store, "phys_muscle", None),
            "bust":     getattr(store, "phys_bust", None),
            "waist":    getattr(store, "phys_waist", None),
            "hips":     getattr(store, "phys_hips", None),
            "tan":      getattr(store, "phys_tan", None),
            "blush":    getattr(store, "phys_blush", None),
            "fatigue":  getattr(store, "phys_fatigue", None),
        }
        active = any(v is not None for v in raw.values())
        if not active:
            return {
                "active": False, "xzoom": 1.0, "yzoom": 1.0,
                "suggested_shape": None, "tan_br": 0.0, "blush_alpha": 0.0, "fatigue_alpha": 0.0,
                "raw": raw,
            }

        xzoom = 1.0
        if raw["weight"] is not None:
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

        tan_br = 0.0
        if raw["tan"] is not None:
            tan_br = -0.10 * max(0.0, min(1.0, float(raw["tan"]) / 100.0))
        blush_alpha = max(0.0, min(1.0, float(raw["blush"]) / 100.0)) if raw["blush"] is not None else 0.0
        fatigue_alpha = max(0.0, min(1.0, float(raw["fatigue"]) / 100.0)) if raw["fatigue"] is not None else 0.0

        return {
            "active": True, "xzoom": xzoom, "yzoom": 1.0,
            "suggested_shape": suggested, "tan_br": tan_br,
            "blush_alpha": blush_alpha, "fatigue_alpha": fatigue_alpha,
            "raw": raw,
        }

    def visual18_item_path(bk, j):
        meta = V18_ITEMS.get(j)
        if not meta:
            return None
        sub = meta["subtype"]
        if sub == "jewelry":
            return "art/v18_acc/%s.webp" % meta["code"]
        if sub == "makeup":
            return "art/v18_makeup/%s.webp" % meta["code"]
        if sub == "hair":
            return None
        # Legacy multi-body layers were retired; only the canonical fallback remains.
        if bk != "wide_hips":
            return None
        if sub == "stockings":
            path = "art/new_stockings/stock_wide_hips_%s.webp" % meta["code"]
        else:
            path = "art/v18_items/wide_hips_%s.webp" % meta["code"]
        return path if renpy.loadable(path) else None

    def _v18_styled(path, j):
        """Wrap an item layer path with per-item Ren'Py color/material/alpha Transform when defined."""
        meta = V18_ITEMS.get(j)
        if not meta:
            return path
        tint = meta.get("tint")
        hue = meta.get("hue", 0)
        sat = meta.get("sat", 1.0)
        con = meta.get("con", 1.0)
        br = meta.get("br", 0.0)
        alp = meta.get("alpha", 1.0)
        has_mat = (tint is not None) or (hue != 0) or (sat != 1.0) or (con != 1.0) or (br != 0.0)
        if not has_mat and alp >= 0.999:
            return path
        m = IdentityMatrix()
        if hue != 0:
            m = m * HueMatrix(hue)
        if tint is not None:
            m = m * TintMatrix(tint)
        if sat != 1.0:
            m = m * SaturationMatrix(sat)
        if con != 1.0:
            m = m * ContrastMatrix(con)
        if br != 0.0:
            m = m * BrightnessMatrix(br)
        return Transform(path, matrixcolor=(m if has_mat else None), alpha=alp)

    def visual18_can_render(r, underwear_only=False):
        """
        Stage 2: All 170/170 raw15 items are registered in V18_ITEMS, so any valid wear13
        array renders natively through the independent per-item layered renderer.
        """
        if not r or len(r) < 12:
            return False
        return True

    def visual18_displayable(r, hair=None, hstyle=None, eye=None, lip=None, build=None, shape=None, skin=None, underwear_only=False, prefer_creator_hair=False):
        hair = hair or hair_id
        hstyle = hstyle or hair_style
        eye = eye or eye_color
        lip = lip or lip_shape
        build = "medium"
        shape = "wide_hips"
        skin = skin or skin_tone

        phys = visual18_physiology_state()
        if phys["suggested_shape"] and shape == "hourglass" and build == "medium":
            shape = phys["suggested_shape"]

        build_row = _lookup_row(creator_builds, build)
        shape_row = _lookup_row(creator_shapes, shape)
        active_bk = _active_body_key16(build, shape)
        x0 = 184

        # Single canonical modular v3.2b wardrobe renderer (see modular_v3.rpy)
        if mv3_can_render(r, active_bk, underwear_only):
            return mv3_displayable(r, underwear_only)

        # Canonical fallback body & skin mask (this renderer always uses wide_hips).
        bpath, mpath = shape_row[2], shape_row[3]
        is_precrop = True
        bxzoom = phys["xzoom"]
        byzoom = 1.0 * phys["yzoom"]

        # Unpack wear13 slots safely
        j_jacket  = -1 if underwear_only else (r[0] if r[0] in V18_ITEMS else -1)
        j_top     = -1 if underwear_only else (r[1] if r[1] in V18_ITEMS else -1)
        j_bottom  = -1 if underwear_only else (r[2] if r[2] in V18_ITEMS else -1)
        j_dress   = -1 if underwear_only else (r[3] if r[3] in V18_ITEMS else -1)
        j_panties = r[4] if r[4] in V18_ITEMS else -1
        j_bra     = r[5] if r[5] in V18_ITEMS else -1
        j_stock   = r[6] if r[6] in V18_ITEMS else -1
        j_tights  = r[7] if r[7] in V18_ITEMS else -1
        j_shoes   = -1 if underwear_only else (r[8] if r[8] in V18_ITEMS else -1)
        j_jewelry = r[9] if r[9] in V18_ITEMS else -1
        j_hair    = r[10] if r[10] in V18_ITEMS else -1
        j_makeup  = r[11] if r[11] in V18_ITEMS else -1

        meta_bot   = V18_ITEMS.get(j_bottom)
        meta_dress = V18_ITEMS.get(j_dress)
        meta_top   = V18_ITEMS.get(j_top)
        meta_shoe  = V18_ITEMS.get(j_shoes)
        meta_jack  = V18_ITEMS.get(j_jacket)

        is_pants = bool(meta_bot and meta_bot["subtype"] == "pants")
        is_skirt = bool(meta_bot and meta_bot["subtype"] == "skirt")
        low_cut  = bool((meta_top and meta_top.get("low_cut")) or (meta_dress and meta_dress.get("low_cut")))
        high_hem = bool(meta_dress and meta_dress.get("high_hem"))
        hide_arms = bool((meta_jack and meta_jack.get("sleeves")) or (meta_top and meta_top.get("sleeves")))

        # Occlusion band for base body
        if is_pants and not meta_bot.get("short_legs"):
            lower_occ = "legs"
        elif is_skirt or is_pants or (meta_dress and not high_hem):
            lower_occ = "hips"
        else:
            lower_occ = "none"

        # 1. Base body + skin tone recoloring (plus read-only physiology tan hook if active)
        base_crop = bpath if is_precrop else Crop((x0, 0, 783, 1728), bpath)
        mask_crop = mpath if is_precrop else Crop((x0, 0, 783, 1728), mpath)
        smat = _skin_matrix16(skin)
        if phys["tan_br"] != 0.0:
            smat = (smat if smat is not None else IdentityMatrix()) * BrightnessMatrix(phys["tan_br"])

        base_args = [(0, 0), base_crop]
        if low_cut:
            cpath = "art/v18_aux/%s_chest.webp" % active_bk
            if renpy.loadable(cpath):
                base_args.extend([(0, 0), cpath])
        if high_hem:
            tpath = "art/v18_aux/%s_thigh.webp" % active_bk
            if renpy.loadable(tpath):
                base_args.extend([(0, 0), tpath])

        base_comp = Composite((783, 1728), *base_args) if len(base_args) > 2 else base_crop
        if smat is not None:
            skin_layer = AlphaMask(Transform(base_crop, matrixcolor=smat), mask_crop)
            recolor_args = [(0, 0), base_comp, (0, 0), skin_layer]
            if low_cut:
                cpath = "art/v18_aux/%s_chest.webp" % active_bk
                if renpy.loadable(cpath):
                    recolor_args.extend([(0, 0), Transform(cpath, matrixcolor=smat)])
            if high_hem:
                tpath = "art/v18_aux/%s_thigh.webp" % active_bk
                if renpy.loadable(tpath):
                    recolor_args.extend([(0, 0), Transform(tpath, matrixcolor=smat)])
            base_comp = Composite((783, 1728), *recolor_args)

        # Apply anatomical base-body occlusion mask
        occ_path = "art/v18_aux/%s_occ_%s_%s.webp" % (active_bk, "a1" if hide_arms else "a0", lower_occ)
        if (hide_arms or lower_occ != "none") and renpy.loadable(occ_path):
            base_comp = AlphaMask(base_comp, occ_path)

        # Geometry-aware per-shoe-type foot occlusion (continuous ankle/instep for pumps & real toes for open sandals)
        shoe_occ_path = None
        if j_shoes >= 0:
            fmode = meta_shoe.get("foot_mode", "closed") if meta_shoe else "closed"
            cand = "art/v18_aux/%s_occ_shoe_%s.webp" % (active_bk, fmode)
            if renpy.loadable(cand):
                shoe_occ_path = cand
            else:
                nf_path = "art/v18_aux/%s_occ_nofeet.webp" % active_bk
                if renpy.loadable(nf_path):
                    shoe_occ_path = nf_path
            if shoe_occ_path:
                base_comp = AlphaMask(base_comp, shoe_occ_path)

        # 2. Build independent Z-order garment stack
        stack = [(0, 0), base_comp]

        # Restore natural bare midriff skin ONLY when wearing a crop-top or no top over pants/skirt
        show_midriff = (j_dress < 0 and lower_occ != "none" and (j_top < 0 or (meta_top and meta_top.get("cropped"))))
        if show_midriff:
            mpath_mid = "art/v18_aux/%s_midriff.webp" % active_bk
            if renpy.loadable(mpath_mid):
                mdisp = Transform(mpath_mid, matrixcolor=smat) if smat is not None else mpath_mid
                stack.extend([(0, 0), mdisp])

        # Panties (slot 4) — visible when not covered by opaque pants/skirt/dress
        if j_panties >= 0 and lower_occ == "none" and not high_hem:
            p = visual18_item_path(active_bk, j_panties)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), _v18_styled(p, j_panties)])

        # Bra (slot 5) — visible when no top/dress covers bust
        if j_bra >= 0 and j_top < 0 and j_dress < 0:
            p = visual18_item_path(active_bk, j_bra)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), _v18_styled(p, j_bra)])

        # Stockings (slot 6) or Full Tights (slot 7) — hidden under opaque pants, masked cleanly with foot_mode when wearing shoes
        if not is_pants:
            leg_j = j_stock if j_stock >= 0 else j_tights
            if leg_j >= 0:
                p = visual18_item_path(active_bk, leg_j)
                if p and renpy.loadable(p):
                    leg_disp = _v18_styled(p, leg_j)
                    if shoe_occ_path:
                        leg_disp = AlphaMask(leg_disp, shoe_occ_path)
                    stack.extend([(0, 0), leg_disp])

        # High boots go ABOVE slim pants/leggings only; dresses, skirts, and straight/wide pants drape OVER boots
        boots_over_pants = bool(
            meta_shoe and meta_shoe.get("shoe_height") == "high"
            and is_pants and meta_bot.get("pant_fit") == "slim"
        )

        if j_shoes >= 0 and not boots_over_pants:
            p = visual18_item_path(active_bk, j_shoes)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), _v18_styled(p, j_shoes)])

        # Mask outer sleeves of under-layer top/dress when wearing closed-sleeve outerwear (preserves center chest, hood, collar & hands)
        mask_under_sleeves = bool(j_jacket >= 0 and meta_jack and meta_jack.get("sleeves"))
        under_sl_path = ("art/v18_aux/%s_occ_under_sleeves.webp" % active_bk) if mask_under_sleeves else None
        if under_sl_path and not renpy.loadable(under_sl_path):
            under_sl_path = None

        def _maybe_mask_sleeves(disp, meta_item):
            if under_sl_path and meta_item and meta_item.get("sleeves"):
                return AlphaMask(disp, under_sl_path)
            return disp

        # Dress OR Top + Bottom
        if j_dress >= 0:
            p = visual18_item_path(active_bk, j_dress)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), _maybe_mask_sleeves(_v18_styled(p, j_dress), meta_dress)])
        else:
            tuck = True if (meta_top is None or meta_top.get("tuck", True)) else False
            if tuck:
                if j_top >= 0:
                    p = visual18_item_path(active_bk, j_top)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), _maybe_mask_sleeves(_v18_styled(p, j_top), meta_top)])
                if j_bottom >= 0:
                    p = visual18_item_path(active_bk, j_bottom)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), _v18_styled(p, j_bottom)])
            else:
                if j_bottom >= 0:
                    p = visual18_item_path(active_bk, j_bottom)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), _v18_styled(p, j_bottom)])
                if j_top >= 0:
                    p = visual18_item_path(active_bk, j_top)
                    if p and renpy.loadable(p):
                        stack.extend([(0, 0), _maybe_mask_sleeves(_v18_styled(p, j_top), meta_top)])

        if j_shoes >= 0 and boots_over_pants:
            p = visual18_item_path(active_bk, j_shoes)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), _v18_styled(p, j_shoes)])

        # Outerwear / Jacket (slot 0)
        if j_jacket >= 0:
            p = visual18_item_path(active_bk, j_jacket)
            if p and renpy.loadable(p):
                stack.extend([(0, 0), _v18_styled(p, j_jacket)])

        # Foreground hands (recolored with skin tone!)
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

        # 4. Jewelry (slot 9) — sits cleanly on canonical neck/collarbone/ears above neckline
        if j_jewelry >= 0:
            jp = visual18_item_path(active_bk, j_jewelry)
            if jp and renpy.loadable(jp):
                args.extend([(0, 0), jp])

        # 5. Eyes, Lips, Makeup (slot 11)
        erow = _lookup_row(creator_eyes, eye)
        if erow[3]:
            args.extend([(erow[4] - x0, erow[5]), erow[3]])

        lrow = _lookup_row(creator_lips, lip)
        if lrow[2]:
            args.extend([(lrow[3] - x0, lrow[4]), lrow[2]])

        if j_makeup >= 0:
            mp = visual18_item_path(active_bk, j_makeup)
            if mp and renpy.loadable(mp):
                args.extend([(0, 0), mp])

        # 6. Hair (slot 10 overrides hstyle when in wardrobe/game; Creator UI preserves hair_style)
        eff_hstyle = hstyle
        eff_hair = hair
        use_pink_shortcut = (eff_hstyle == "long_straight" and eff_hair == "pink")
        if (not prefer_creator_hair) and j_hair >= 0:
            hmeta = V18_ITEMS.get(j_hair)
            if hmeta:
                eff_hstyle = hmeta["code"]
                if hmeta.get("pink_hint"):
                    eff_hair = "pink"
                    use_pink_shortcut = True
                elif hmeta.get("no_pink_shortcut"):
                    use_pink_shortcut = False
                else:
                    use_pink_shortcut = (eff_hstyle == "long_straight" and eff_hair == "pink")

        if use_pink_shortcut:
            args.extend([(407 - x0, 48), "art/new_hair/style_long_straight_pink.png"])
        else:
            hrow = _lookup_row(creator_hairstyles, eff_hstyle)
            hmat = _hair_matrix16(eff_hair)
            hdisp = Transform(hrow[3], matrixcolor=hmat) if hmat is not None else hrow[3]
            args.extend([(hrow[4] - x0, hrow[5]), hdisp])

        return Composite((783, 1728), *args)

# atelier.rpy and creator.rpy initialize their legacy tables at priority 0.
# Clear retired paths afterwards, retaining tuple positions and all live fallback entries.
init 1 python:
    def _v18_clear_retired_paths():
        global creator_builds, creator_shapes

        canonical_body = "art/new_bodies/shape_wide_hips.png"
        canonical_mask = "art/new_masks/mask_shape_wide_hips.png"

        def clear_rows(rows, indices):
            result = []
            for row in rows:
                row = list(row)
                for i in indices:
                    if isinstance(row[i], str) and not renpy.loadable(row[i]):
                        row[i] = None
                result.append(tuple(row))
            return tuple(result)

        creator_builds = clear_rows(creator_builds, (3, 4))
        creator_shapes = clear_rows(creator_shapes, (2, 3))

        for key, row in list(looks16.items()):
            if any(not renpy.loadable(p) for p in row[:2]):
                looks16[key] = (canonical_body, canonical_mask, 0)

        # Thumbnail fallbacks use the first image; some paired masks were retired.
        for table in (fitted_outfits16, fitted_lingerie16):
            for key, row in list(table.items()):
                if not renpy.loadable(row[0]):
                    del table[key]
                elif not renpy.loadable(row[1]):
                    table[key] = (row[0], None)
        for key, path in list(fitted_stockings16.items()):
            if not renpy.loadable(path):
                del fitted_stockings16[key]

    _v18_clear_retired_paths()

    def hero_displayable16(kind, hair=None, hstyle=None, eye=None, lip=None, build=None, shape=None, skin=None, lingerie=None, stockings=None, wear=None, prefer_creator_hair=False):
        """Compatibility entry point: all character rendering uses the canonical renderer."""
        kind = kind or "skirt"
        if wear is None or not visual18_can_render(wear, underwear_only=(kind == "base")):
            if kind == "base":
                wear = [-1] * 12
                selected = start_lingerie if lingerie is None else lingerie
                bottom, top = selected if isinstance(selected, tuple) else (selected, selected)
                parts = {"black_lace": 154, "red_satin": 156, "white_delicate": 158, "strappy_provocative": 160}
                wear[4] = parts.get(bottom, 13)
                wear[5] = parts[top] + 1 if top in parts else 15
            else:
                presets = {row[0]: row[2] for row in creator_outfits}
                wear = list(presets.get(kind, presets["skirt"]))
            selected_stockings = start_stockings if stockings is None else stockings
            stocking_ids = {"sheer_black": 162, "fishnet": 163, "lace_garters": 164, "white_thigh": 165}
            if kind == "base" or stockings is not None:
                wear[6] = stocking_ids.get(selected_stockings, -1)
        return visual18_displayable(wear, hair=hair, hstyle=hstyle, eye=eye, lip=lip, build=build, shape=shape, skin=skin, underwear_only=(kind == "base"), prefer_creator_hair=prefer_creator_hair)
