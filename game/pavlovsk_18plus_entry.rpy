# Pavlovsk 18+ entry — чистый перенос
# Все 18+ сцены вызываются через этот файл.
# Москва исключена.

label pavlovsk_18plus_main:
    "[IMG: pav_18_bg — 18+ заглушка]"
    menu:
        "Дискотека (Катя)":
            call call_pavlovsk_18plus_massive("katja_disco")
        "Отель":
            call call_pavlovsk_18plus_massive("hotel")
        "Озеро":
            call call_pavlovsk_18plus_massive("lake")
        "Дом":
            call call_pavlovsk_18plus_massive("home")
        "Уйти":
            return
    return
