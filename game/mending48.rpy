# clothing_view: list_line_repair and view_item_wear_strength_low use different rolls.
init python:
    def repair_divisor48(skill,roll,card):
        if card:
            return 3 if roll<30 else 0
        return 3 if roll<skill//4 else 6 if roll<skill//2 else 0

    def blocked48(i,mode):
        if i==worn46 or i not in strength46 or i not in size46 or i not in outfits46:
            return "Сначала выбери вещь в шкафу."
        if open_date20() or open30() or clock+30>=1440:
            return "Сейчас нельзя выделить 30 минут на шитьё."
        if mode=="resize":
            if abs(size46[i]-hips46())<=8: return "Размер подходит."
            if rating("sewng")<50: return "Для подгонки нужен навык шитья 50."
        elif mode in ("list","card"):
            if strength46[i]>0: return "Вещь ещё пригодна для носки."
            if rating("sewng")<60: return "Для ремонта нужен навык шитья 60."
        else:
            return "Действие недоступно."
        if stock30("sewing_fabric")<1: return "Нужна ткань."
        return ""

    def mend48_action(i,mode):
        global receipt30
        reason=blocked48(i,mode)
        if reason:
            receipt30=reason
            return
        if mode=="resize":
            change30("sewing_fabric",-1)
            size46[i]=hips46()
            receipt30="Наряд подогнан по фигуре. Ткань −1."
        else:
            card=mode=="card"
            roll=renpy.random.randint(1,100) if card else renpy.random.randint(0,99)
            divisor=repair_divisor48(rating("sewng"),roll,card)
            if divisor:
                cap=outfits46[i]["Strength"]
                change30("sewing_fabric",-1)
                strength46[i]=min(cap,strength46[i]+max(1,cap//divisor))
                receipt30="Наряд починен. Прочность %d. Ткань −1."%strength46[i]
            else:
                discard48(i)
                change30("sewing_fabric",3)
                receipt30="Починить не удалось. Наряд разобран на ткань (+3)."
        effort26(30,"inventory30")
        receipt30+=" · 30 мин"

screen mend48(item48):
    modal True
    zorder 150
    style_prefix "life"
    key "game_menu" action Hide("mend48")
    add Solid("#071322df")
    frame:
        align (0.5,0.5)
        xsize 670
        vbox:
            spacing 14
            text garment46(item48) size 25 color "#91e3cc"
            text ("Шитьё %d · ткань %d · работа 30 мин"%(rating("sewng"),stock30("sewing_fabric"))) size 18
            if strength46.get(item48,1)<=0:
                text "При успехе уйдёт 1 ед. ткани. При неудаче наряд будет потерян, останется 3 ед. ткани." size 18 color "#efd2a8"
                $ _why48=blocked48(item48,"list")
                if _why48:
                    text _why48 size 17
                else:
                    textbutton ("Ремонт из списка · %d%%"%(rating("sewng")//2)) action [Function(mend48_action,item48,"list"),Hide("mend48")]
                    textbutton "Ремонт из карточки · 29%" action [Function(mend48_action,item48,"card"),Hide("mend48")]
            if abs(size46.get(item48,hips46())-hips46())>8:
                $ _fit48=blocked48(item48,"resize")
                if _fit48:
                    text _fit48 size 17
                else:
                    textbutton "Перешить вещь · 1 ед. ткани" action [Function(mend48_action,item48,"resize"),Hide("mend48")]
            textbutton "Вернуться в шкаф" action Hide("mend48")
