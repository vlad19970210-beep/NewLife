# Интеграция Павловска в основную игру
# Чистый перенос. Москва не трогается.
# Вызов: jump pavlovsk_enter

label pavlovsk_enter:
    "[IMG: pav_map_bg — вход в Павловск, заглушка]"
    "Ты в Павловске."
    call pavlovsk_main
    return

# Для быстрого теста из консоли Ren'Py:
# jump pavlovsk_enter
