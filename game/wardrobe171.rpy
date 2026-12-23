# The first outfit is included once. Later outfit changes go through the store.
default initial_wear171 = None
default dress_days171 = {}

init python:
    def quote_set171(items):
        missing = []
        for j in items:
            if j < 0 or j in owned15 or j in missing:
                continue
            lock = item_lock15(j)
            if lock:
                return [], 0, raw15[j][0] + " · " + lock
            missing.append(j)
        return missing, sum(item_price15(j) for j in missing), ""

    def request_set171(items, title, editor=False):
        items = tuple(items)
        missing, price, error = quote_set171(items)
        if error:
            renpy.notify(error)
        elif price:
            renpy.show_screen("checkout171", items=items, title=title, editor=editor, amount=price)
        else:
            equip_set171(items, title, editor, 0)

    def equip_set171(items, title, editor, amount):
        global wear13, preview15, money, hidecoat15, underwear15
        missing, price, error = quote_set171(items)
        if error or price != amount or price > money:
            renpy.notify(error or "Проверь цену и баланс")
            return
        money -= price
        owned15.extend(missing)
        wear13 = list(items)
        preview15 = -1
        hidecoat15 = underwear15 = False
        activate13(title + (" · покупка на %d ₽" % price if price else ""))
        if editor:
            renpy.hide_screen("creator_modal")

screen checkout171(items, title, editor, amount):
    modal True
    zorder 250
    key "game_menu" action Hide("checkout171")
    add Solid("#071322db")
    frame:
        align (0.5, 0.5)
        xsize 550
        padding (24,20)
        background "#18293b"
        vbox:
            spacing 10
            text title size 24 bold True
            text "Купить недостающие вещи?" color "#95e7cc"
            for j in items:
                if j>=0 and item_price15(j)>0:
                    text ("%s   ·   %d ₽" % (raw15[j][0],item_price15(j))) size 16
            text ("Итого %d ₽   /   В кошельке %d ₽"%(amount,money)) size 19
            if amount>money:
                text ("Не хватает %d ₽"%(amount-money)) color "#ffb998" size 17
            hbox:
                spacing 12
                textbutton "Купить и надеть" sensitive (amount<=money) action [Function(equip_set171,items,title,editor,amount),Hide("checkout171")] style "life_button" text_style "life_button_text"
                textbutton "Отмена" action Hide("checkout171") style "life_button" text_style "life_button_text"

init python:
    def migrate171():
        global initial_wear171, past9, log9, preview15
        ensure_inclinations9()
        n = len(arch_names)
        def padded(row):
            return tuple(row) + (0,)*max(0,n-len(row))
        if initial_wear171 is None:
            initial_wear171 = tuple(creator_outfit_wear())
            past9 = [padded(row) for row in past9] or [tuple(inclinations)]*7
            log9 = [(d,t,why,padded(row)) for d,t,why,row in log9]
            preview15 = -1
            for j in range(len(raw15)):
                if not raw15[j][4] and j not in owned15:
                    owned15.append(j)
            # Old presets could leave an unpurchased VIP item equipped.
            for slot,j in enumerate(wear13):
                if j in vip_items15 and j not in owned15:
                    wear13[slot] = -1
            renpy.block_rollback()

    def legacy_slots171():
        import os
        root = renpy.__main__.path_to_saves(config.gamedir, "NewLife-Moscow-016")
        return [(i,os.path.join(root,"1-%d-LT1.save"%i)) for i in range(1,5)
                if os.path.isfile(os.path.join(root,"1-%d-LT1.save"%i))]

    def import171():
        # Copy to a separate page. Never mirror writes back to the old directory.
        import os, shutil, zipfile
        count = 0
        for i,src in legacy_slots171():
            slot = "16-%d"%i
            dest = os.path.join(config.savedir,slot+"-LT1.save")
            if renpy.can_load(slot) or os.path.exists(dest): continue
            try:
                with zipfile.ZipFile(src) as z:
                    if "log" not in z.namelist() or z.testzip() is not None: continue
                with open(src,"rb") as source, open(dest,"xb") as target:
                    try:
                        shutil.copyfileobj(source,target)
                    except OSError:
                        target.close()
                        os.remove(dest)
                        raise
                count += 1
            except (OSError,zipfile.BadZipFile):
                continue
        renpy.loadsave.location.scan()
        renpy.notify("Скопировано сохранений 0.16 — %d" % count)

label after_load:
    $ migrate171()
    $ lock22()
    return
