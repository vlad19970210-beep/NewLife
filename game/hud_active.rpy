# Активное окно: панель слева + локация справа
# Манекен обновляется после смены одежды в шкафу

default hud_visible = True

screen active_hud():
    # Левая панель
    frame:
        xalign 0.0
        yalign 0.0
        xsize 280
        ysize 720
        background "#0d1722cc"
        padding (16, 12)

        vbox:
            spacing 10

            # Дата и время
            text "[day] день · [clock//60]:[clock%60:02d]" size 20 color "#adc6d0" xalign 0.5

            # Манекен (текущая одежда / волосы)
            # Здесь подставляется LiveComposite / modular_v3
            add "mannequin_current" xalign 0.5 ysize 420

            null height 8

            # Статы
            text "Еда" size 16 color "#efd2a8"
            bar value fullness range 100 xsize 240
            text "Вода" size 16 color "#91e3cc"
            bar value water range 100 xsize 240
            text "Энергия" size 16 color "#abeedd"
            bar value gl_last range 100 xsize 240
            text "Гигиена" size 16 color "#c9b6e8"
            bar value (100 - sweat) range 100 xsize 240

# Пример вызова поверх игры
# show screen active_hud

# Заглушка манекена (заменить на реальный modular_v3)
image mannequin_current = Solid("#2a3a4a", xsize=200, ysize=400)
