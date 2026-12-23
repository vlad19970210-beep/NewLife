# NewLife — modular v3.2b wardrobe renderer (visual zone only) [Grok Bot]
# 84/84 clothing & shoe layers (slots 0,1,2,3,8) on the canonical +3 "wide_hips" body.
# Pure Ren'Py: Composite + AlphaMask over pre-baked lossless WebP layers (no runtime PIL).
# Does NOT touch raw15 indices, wardrobe171, slot order, gameplay or saves.
# Other 13 body keys and slots 4-7 / 9-11 keep the legacy visual18 renderer.

init -2 python:
    MV3_DIR = "art/modular_v3/"
    MV3_BODY_KEYS = ("wide_hips",)
    MV3_SPLIT_COATS = (1, 18, 21, 23, 24)
    # Boots that sit OVER fitted/straight trousers; floor-length bottoms always drape over shoes.
    MV3_BOOTS_OVER = (107, 108, 115)
    MV3_FLOOR_BOTTOMS = (43, 76, 78, 83)
    mv3_enabled = True

    def mv3_item(j, part=None):
        p = MV3_DIR + "items/i%03d%s.webp" % (j, ("_" + part) if part else "")
        return p if renpy.loadable(p) else None

    def mv3_has(j):
        if j is None or j < 0:
            return True
        if j in MV3_SPLIT_COATS:
            return mv3_item(j, "front") is not None
        return mv3_item(j) is not None

    def mv3_can_render(r, bk, underwear_only=False):
        if not mv3_enabled or underwear_only or bk not in MV3_BODY_KEYS:
            return False
        if not r or len(r) < 12:
            return False
        for s in (0, 1, 2, 3, 8):
            j = r[s] if r[s] in V18_ITEMS else -1
            if not mv3_has(j):
                return False
        return True

    def mv3_displayable(r):
        def g(s):
            return r[s] if r[s] in V18_ITEMS else -1
        jj, jt, jb, jd, js = g(0), g(1), g(2), g(3), g(8)
        if jd >= 0:
            jb = -1  # dress replaces bottom (same as legacy priority)

        # 1. Base body: low-cut (bare-skin chest) under any top/dress, else neutral mannequin
        lowb = (jt >= 0 or jd >= 0)
        tag = "l" if lowb else "m"
        base = [(0, 0), MV3_DIR + ("base_lowcut.webp" if lowb else "base_mannequin.webp")]
        tuck_j = jd if jd >= 0 else jb
        if tuck_j >= 0:
            pp = MV3_DIR + "tuck/patch_%s_i%03d.webp" % (tag, tuck_j)
            if renpy.loadable(pp):
                base.extend([(0, 0), pp])
        body = Composite((783, 1728), *base)
        masks = []
        if tuck_j >= 0:
            masks.append(MV3_DIR + "tuck/erase_%s_i%03d.webp" % (tag, tuck_j))
        if js >= 0:
            masks.append(MV3_DIR + "tuck/erase_i%03d.webp" % js)
        for ep in masks:
            if renpy.loadable(ep):
                body = AlphaMask(body, ep)

        stack = [(0, 0), body]
        def put(p):
            if p:
                stack.extend([(0, 0), p])

        # 2. Long coat back lining
        if jj in MV3_SPLIT_COATS:
            put(mv3_item(jj, "back_lining"))

        # 3-4. Bottom / dress + shoes
        boots_over = (js in MV3_BOOTS_OVER and jb >= 0 and jb not in MV3_FLOOR_BOTTOMS)
        if js >= 0 and not boots_over:
            put(mv3_item(js))
        if jd >= 0:
            put(mv3_item(jd))
        elif jb >= 0:
            put(mv3_item(jb))
        if js >= 0 and boots_over:
            put(mv3_item(js))

        # 5. Top, 6. Outerwear, 7. Front hair
        if jt >= 0 and jd < 0:
            put(mv3_item(jt))
        if jj >= 0:
            put(mv3_item(jj, "front") if jj in MV3_SPLIT_COATS else mv3_item(jj))
        put(MV3_DIR + "hair_front.webp")
        return Composite((783, 1728), *stack)
