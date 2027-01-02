# The first outfit is included once. Later outfit changes go through the store.
default initial_wear171 = None
default dress_days171 = {}

init python:
    ARCH_SHORT171 = {
        "Bimbo": "Бимбо",
        "Prep": "Преппи",
        "Prude": "Скромн.",
        "Punk": "Панк",
        "Goth": "Готка",
        "Slut": "Шлюха",
        "Domina": "Роковая",
        "Alt": "Альт",
    }

    def item_arch_bonus171(j):
        if j is None or j < 0 or j >= len(raw15):
            return ("", 0)
        tag = raw15[j][3]
        if not tag or tag not in arch_keys:
            return ("", 0)
        slot = pieces13[j][1]
        if slot in (0, 3):
            pts = 3
        elif slot in (1, 2):
            pts = 2
        else:
            pts = 1
        return (tag, pts)

    def item_arch_badge171(j):
        tag, pts = item_arch_bonus171(j)
        if not tag or pts <= 0:
            return ("", "")
        idx = arch_keys.index(tag)
        return ("+%d %s" % (pts, ARCH_SHORT171.get(tag, tag)), arch_colors[idx])

    def outfit_arch_bonuses171(r=None):
        if r is None:
            if not use13 or hidden13:
                return {}
            cur = wear13
        else:
            cur = r
        totals = {}
        seen = set()
        for j in cur:
            if j is None or j < 0 or j in seen:
                continue
            seen.add(j)
            tag, pts = item_arch_bonus171(j)
            if tag and pts > 0:
                totals[tag] = totals.get(tag, 0) + pts
        return totals

    def outfit_arch_vector171(r=None):
        totals = outfit_arch_bonuses171(r)
        return [totals.get(k, 0) for k in arch_keys]

    def outfit_arch_bonus_for171(key, r=None):
        if isinstance(key, int):
            if 0 <= key < len(arch_keys):
                k = arch_keys[key]
            else:
                return 0
        else:
            k = str(key)
        return outfit_arch_bonuses171(r).get(k, 0)

    def outfit_arch_bonus_text171(r=None):
        totals = outfit_arch_bonuses171(r)
        if not totals:
            return ""
        ordered = sorted(
            totals.items(),
            key=lambda kv: (-kv[1], arch_keys.index(kv[0]) if kv[0] in arch_keys else 99),
        )
        return " · ".join("%s +%d" % (ARCH_SHORT171.get(k, k), v) for k, v in ordered)

    def compact_arch_vec171(row):
        n = len(arch_names)
        seq = list(row)
        if len(seq) == 10 and n == 8:
            # Drop legacy Sport (6) and Career (7); shift Domina (8->6) and Alt (9->7).
            seq = seq[:6] + seq[8:10]
        elif len(seq) < n:
            seq = seq + [0] * (n - len(seq))
        elif len(seq) > n:
            seq = seq[:n]
        return tuple(seq)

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
    def _remap_legacy_wish18(idx):
        if idx < 0:
            return -1
        # Legacy 27-item paths18 -> 23-item paths18 (drop 6,7 and 20,21)
        if idx in (6, 7, 20, 21):
            return -1
        if idx < 6:
            return idx
        if idx < 20:
            return idx - 2
        if idx < 27:
            return idx - 4
        return -1

    def migrate171():
        global initial_wear171, past9, log9, preview15, filter15, persona, wish18, recent18
        was_legacy_10 = (len(inclinations) == 10)
        ensure_inclinations9()
        past9 = [compact_arch_vec171(row) for row in past9] or [tuple(inclinations)]*7
        log9 = [(d,t,why,compact_arch_vec171(row)) for d,t,why,row in log9]
        if len(log9) > 200:
            del log9[:-200]
        # Remap legacy wardrobe9 indices if Sport(6)/Career(7)/Domina(8)/Alt(9) were worn
        for c in range(min(2, len(wardrobe9))):
            ix = wardrobe9[c]
            if was_legacy_10 and ix in (6, 7):
                wardrobe9[c] = -1
            elif was_legacy_10 and ix in (8, 9):
                wardrobe9[c] = ix - 2
            elif ix >= len(items9[c]):
                wardrobe9[c] = -1
        if filter15 >= len(marks15):
            filter15 = -1
        if persona < 0 or persona >= len(types_ru):
            persona = 3
        if was_legacy_10:
            wish18 = _remap_legacy_wish18(wish18)
            recent18 = _remap_legacy_wish18(recent18)
        else:
            if wish18 >= len(paths18):
                wish18 = -1
            if recent18 >= len(paths18):
                recent18 = -1
        if initial_wear171 is None:
            initial_wear171 = tuple(creator_outfit_wear())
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
    return
