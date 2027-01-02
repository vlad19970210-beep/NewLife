# Pavlovsk 18+ — единый модуль
# Чистый перенос. Москва исключена.

label pavlovsk_18plus_main:
    "[IMG: pav_18_bg — 18+ заглушка]"
    menu:
        "Дискотека (Катя)":
            call pav_18_katja_disco
        "Отель":
            call pav_18_hotel
        "Озеро":
            call pav_18_lake
        "Дом":
            call pav_18_home
        "Уйти":
            return
    return

label pav_18_katja_disco:
    "[IMG: pav_disco_bg — дискотека, заглушка]"
    "Катя на дискотеке."
    $ gl_gain("humint", 10)
    return

label pav_18_hotel:
    "[IMG: pav_hotel_room — номер, заглушка]"
    "В номере отеля."
    $ gl_gain("humint", 8)
    return

label pav_18_lake:
    "[IMG: pav_lake_bg — озеро, заглушка]"
    "На озере."
    $ gl_gain("humint", 6)
    return

label pav_18_home:
    "[IMG: pav_home_bg — дом, заглушка]"
    "Дома."
    $ gl_gain("humint", 5)
    return

label pav_disco_katja_full:
    "[IMG: pav_disco_bg — дискотека, заглушка]"
    "Катя на дискотеке. Полная сцена."
    $ gl_gain("humint", 12)
    return
