# HUD с реальным modular_v3 манекеном
# Обновляется после смены одежды в шкафу

default hud_visible = True

init python:
    def hud_mannequin():
        # Берём текущий наряд. Если есть raw15 / текущий слот — используем его.
        # Иначе — базовый манекен (пустые слоты = -1)
        try:
            if 'raw15' in globals() and raw15:
                r = list(raw15)[:12] if hasattr(raw15, '__getitem__') else [-1]*12
            else:
                r = [-1]*12
            while len(r) < 12:
                r.append(-1)
            return mv3_displayable(r)
        except:
            return Solid("#2a3a4a", xsize=200, ysize=400)

screen active_hud():
    frame:
        xalign 0.0
        yalign 0.0
        xsize 280
        ysize 720
        background "#0d1722cc"
        padding (16, 12)

        vbox:
            spacing 10

            text "[day] день · [clock//60]:[clock%60:02d]" size 20 color "#adc6d0" xalign 0.5

            # Реальный modular_v3 манекен
            add hud_mannequin() xalign 0.5 ysize 420

            null height 8

            text "Еда" size 16 color "#efd2a8"
            bar value fullness range 100 xsize 240
            text "Вода" size 16 color "#91e3cc"
            bar value water range 100 xsize 240
            text "Энергия" size 16 color "#abeedd"
            bar value gl_last range 100 xsize 240
            text "Гигиена" size 16 color "#c9b6e8"
            bar value (100 - sweat) range 100 xsize 240

# Вызов: show screen active_hud
