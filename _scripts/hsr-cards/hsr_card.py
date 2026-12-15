"""LuvBytes "star card" compositor (HSR-style promo card homage, original design).

Takes a square character render and lays the card graphics on top:
light leaks, ripple rings, holo particles, HUD fragments, glyph row,
big serif title with glow + chromatic split + slice glitch + sparkle flare,
optional giant back-word behind the character (needs a cutout), grain.

Usage:
  python hsr_card.py cards.json            # build every card in the list
Card dict keys (see CHARS / LAYOUTS below for defaults):
  src, out, layout (splash|wanted|banner|duo), char (lumi|milky|duo),
  seed (int), size (default 1024), cutout (optional RGBA png path)
"""
import json, math, random, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")
F_TITLE = os.path.join(FONTS, "Cinzel.ttf")
F_DECO = os.path.join(FONTS, "CinzelDecorative-Bold.ttf")
F_SUB = os.path.join(FONTS, "Cormorant.ttf")
F_MONO = os.path.join(FONTS, "ShareTechMono-Regular.ttf")

CHARS = {
    "lumi": dict(
        name="LUMI", sub="THE UNFORGETTABLE", spot=(255, 38, 52), spot2=(255, 120, 90),
        holo=[(255, 40, 60), (255, 90, 140), (200, 60, 255), (255, 200, 210)],
        glyphs=["wing", "star", "crack", "xeye", "thorn", "knife", "heart"],
        hud=["SIGNAL // UNSTABLE", "FORM: TRUE", "WINGS 6/6", "ID  LM-RED-00"],
        bounty="404,404,404,404", particles="shards", back="WANTED",
    ),
    "milky": dict(
        name="MILKY", sub="GOD EATER", spot=(235, 30, 45), spot2=(255, 196, 92),
        holo=[(255, 50, 60), (255, 205, 110), (255, 240, 230), (255, 120, 150)],
        glyphs=["antler", "halo", "cup", "redeye", "star", "fang", "heart"],
        hud=["CAFE CORE: NONE", "HALO: BROKEN", "APPETITE ▌▌▌▌▌▌▌▏", "ID  MK-404"],
        bounty="6,660,000,000", particles="pixels", back="WANTED",
    ),
    "duo": dict(
        name="LUMI & MILKY", sub="PARTNERS IN RED", spot=(245, 30, 48), spot2=(255, 196, 92),
        holo=[(255, 40, 60), (255, 205, 110), (200, 60, 255), (255, 235, 235)],
        glyphs=["wing", "antler", "xeye", "heart", "redeye", "halo", "knife"],
        hud=["LINK: ESTABLISHED", "THREAT: ★★★★★", "ID  LM-00 / MK-404"],
        bounty="808,808,808,808", particles="shards", back="WANTED",
    ),
}


# ---------- helpers ----------
def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def var_font(path, size, weight):
    f = font(path, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def screen(base, layer):
    return ImageChops.screen(base, layer)


def blur_q(img, radius):
    """wide blur done at quarter size"""
    w, h = img.size
    small = img.resize((max(1, w // 4), max(1, h // 4)), Image.BILINEAR)
    small = small.filter(ImageFilter.GaussianBlur(max(1, radius / 4)))
    return small.resize((w, h), Image.BILINEAR)


def tint(mask_l, color):
    """L mask -> RGB layer of color scaled by mask"""
    a = np.asarray(mask_l, dtype=np.uint16)
    out = np.zeros(a.shape + (3,), np.uint8)
    for i in range(3):
        out[..., i] = (a * color[i] // 255).astype(np.uint8)
    return Image.fromarray(out, "RGB")


# ---------- layers ----------
def grade(img, spot, S):
    """push the plate toward near-monochrome, keep the spot colour alive, vignette"""
    a = np.asarray(img, dtype=np.int16)
    gray = (a[..., 0] * 30 + a[..., 1] * 59 + a[..., 2] * 11) // 100
    # how close each pixel is to the spot hue (keep reds/golds)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    sat = (np.max(a, axis=2) - np.min(a, axis=2))
    keep = np.clip((r - np.maximum(g, b)) * 3 + (sat > 60) * 40, 0, 255) / 255.0
    keep = np.maximum(keep, 0.45)
    out = a * keep[..., None] + gray[..., None] * (1 - keep[..., None])
    # cool the shadows slightly, crush blacks a touch
    out = (out - 10) * 1.08
    out[..., 2] += 6
    out = np.clip(out, 0, 255).astype(np.uint8)
    im = Image.fromarray(out, "RGB")
    w, h = im.size
    vig = Image.new("L", (w // 4, h // 4), 0)
    d = ImageDraw.Draw(vig)
    d.ellipse((-w // 16, -h // 16, w // 4 + w // 16, h // 4 + h // 16), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(w // 20)).resize((w, h), Image.BILINEAR)
    black = Image.new("RGB", (w, h), (6, 4, 10))
    return Image.composite(im, black, vig.point(lambda v: 70 + v * 185 // 255))


def light_leak(img, color, center, radius, strength):
    w, h = img.size
    q = Image.new("L", (w // 4, h // 4), 0)
    d = ImageDraw.Draw(q)
    cx, cy, r = center[0] / 4, center[1] / 4, radius / 4
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=int(255 * strength))
    q = q.filter(ImageFilter.GaussianBlur(r * 0.6)).resize((w, h), Image.BILINEAR)
    return screen(img, tint(q, color))


def ripples(img, center, S, color=(200, 200, 215), n=14, alpha=26):
    w, h = img.size
    lay = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(lay)
    for i in range(n):
        r = (90 + i * 26) * S
        d.ellipse((center[0] - r, center[1] - r * 0.92, center[0] + r, center[1] + r * 0.92),
                  outline=alpha, width=max(1, int(1.2 * S)))
    return screen(img, tint(lay, color))


def star4(d, x, y, r, fill, thin=0.18):
    t = r * thin
    d.polygon([(x, y - r), (x + t, y - t), (x + r, y), (x + t, y + t),
               (x, y + r), (x - t, y + t), (x - r, y), (x - t, y - t)], fill=fill)


def particles(img, kind, holo, rng, S, avoid=None, count=70):
    w, h = img.size
    glow = Image.new("RGB", (w, h), 0)
    sharp = Image.new("RGB", (w, h), 0)
    dg, ds = ImageDraw.Draw(glow), ImageDraw.Draw(sharp)
    for _ in range(count):
        # bias to the edges / upper corners like the refs
        x = rng.random() * w
        y = rng.random() * h
        if avoid and abs(x - w / 2) < w * 0.18 and h * 0.15 < y < h * 0.75 and rng.random() < 0.8:
            continue
        c = rng.choice(holo)
        sz = rng.choice([2, 3, 4, 6, 9, 14]) * S
        if kind == "pixels" and rng.random() < 0.65:
            ds.rectangle((x, y, x + sz, y + sz), fill=c)
            dg.rectangle((x - sz, y - sz, x + 2 * sz, y + 2 * sz), fill=tuple(v // 2 for v in c))
        elif kind == "shards" and rng.random() < 0.6:
            a = rng.random() * math.tau
            L = sz * rng.uniform(1.5, 3.5)
            pts = [(x + math.cos(a) * L, y + math.sin(a) * L),
                   (x + math.cos(a + 2.6) * sz * .7, y + math.sin(a + 2.6) * sz * .7),
                   (x + math.cos(a - 2.4) * sz * .5, y + math.sin(a - 2.4) * sz * .5)]
            ds.polygon(pts, fill=c)
            dg.polygon(pts, fill=c)
        else:
            star4(ds, x, y, sz * 1.3, c)
            dg.ellipse((x - sz * 2, y - sz * 2, x + sz * 2, y + sz * 2), fill=tuple(v // 3 for v in c))
    glow = blur_q(glow, 18 * S)
    sharp_rgb = chroma(sharp, int(3 * S))
    return screen(screen(img, glow), sharp_rgb)


def chroma(layer, off):
    """RGB split: red left, blue right"""
    r, g, b = layer.split()
    r = ImageChops.offset(r, -off, 0)
    b = ImageChops.offset(b, off, 0)
    return Image.merge("RGB", (r, g, b))


def slice_glitch(layer, rng, S, bands=5, maxshift=26):
    w, h = layer.size
    out = layer.copy()
    for _ in range(bands):
        y0 = rng.randint(0, h - 4)
        bh = int(rng.choice([2, 3, 5, 8, 12]) * S)
        dx = int(rng.uniform(-maxshift, maxshift) * S)
        strip = layer.crop((0, y0, w, min(h, y0 + bh)))
        out.paste(ImageChops.offset(strip, dx, 0), (0, y0))
    return out


def flare(img, x, y, color, S, length=380, angle=-18):
    """thin long cross rays + 4-point star, like the title sparkle in the refs"""
    w, h = img.size
    lay = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(lay)
    for ang, L, wd in [(angle, length, 2.2), (angle + 90 - 32, length * 0.55, 1.6), (angle + 58, length * .4, 1.2)]:
        a = math.radians(ang)
        dx, dy = math.cos(a) * L * S, math.sin(a) * L * S
        # tapered ray drawn as a long thin diamond
        nx, ny = -math.sin(a) * wd * S, math.cos(a) * wd * S
        d.polygon([(x - dx, y - dy), (x + nx, y + ny), (x + dx, y + dy), (x - nx, y - ny)], fill=255)
    star4(d, x, y, 34 * S, 255, thin=0.12)
    core = lay.filter(ImageFilter.GaussianBlur(0.8 * S))
    glow = blur_q(lay, 22 * S)
    img = screen(img, tint(glow, color))
    img = screen(img, tint(core, (255, 240, 245)))
    return img


def text_layer(size, txt, fnt, xy, anchor="la", spacing=0):
    lay = Image.new("L", size, 0)
    d = ImageDraw.Draw(lay)
    if spacing:
        # manual letter spacing
        x, y = xy
        widths = [d.textlength(ch, font=fnt) for ch in txt]
        total = sum(widths) + spacing * (len(txt) - 1)
        if anchor[0] == "m":
            x -= total / 2
        elif anchor[0] == "r":
            x -= total
        for ch, wd in zip(txt, widths):
            d.text((x, y), ch, font=fnt, fill=255, anchor="l" + anchor[1])
            x += wd + spacing
    else:
        d.text(xy, txt, font=fnt, fill=255, anchor=anchor)
    return lay


def glitch_title(img, txt, fnt, xy, spot, rng, S, anchor="la", spacing=0, face=(246, 232, 238),
                 glow_amt=1.0, slices=4):
    w, h = img.size
    m = text_layer((w, h), txt, fnt, xy, anchor, spacing)
    glow = blur_q(m, 26 * S).point(lambda v: min(255, int(v * 1.6 * glow_amt)))
    img = screen(img, tint(glow, spot))
    # chromatic ghost copies
    ghost = Image.merge("RGB", (ImageChops.offset(m, int(-5 * S), 0),
                                Image.new("L", (w, h), 0),
                                ImageChops.offset(m, int(5 * S), 0)))
    ghost = ghost.point(lambda v: v * 0.55)
    img = screen(img, ghost)
    face_l = slice_glitch(m, rng, S, bands=slices) if slices else m
    # face: subtle vertical gradient
    grad = Image.linear_gradient("L").resize((w, h))
    top = Image.new("RGB", (w, h), face)
    bot = Image.new("RGB", (w, h), tuple(int(c * .78) for c in face))
    facec = Image.composite(bot, top, grad)
    img.paste(facec, (0, 0), face_l)
    # thin inner edge highlight
    edge = face_l.filter(ImageFilter.FIND_EDGES).point(lambda v: v // 2)
    return screen(img, tint(edge, spot))


def hud(img, lines, rng, S, spot, corner="tr"):
    w, h = img.size
    lay = Image.new("RGB", (w, h), 0)
    d = ImageDraw.Draw(lay)
    f = font(F_MONO, int(15 * S))
    grey = (178, 176, 190)
    m = 26 * S
    # corner brackets
    L = 34 * S
    for (cx, cy, sx, sy) in [(m, m, 1, 1), (w - m, m, -1, 1), (m, h - m, 1, -1), (w - m, h - m, -1, -1)]:
        d.line([(cx, cy + sy * L), (cx, cy), (cx + sx * L, cy)], fill=grey, width=max(1, int(1.4 * S)))
    # text block
    if corner == "tr":
        x, y, an = w - m - 8 * S, m + 44 * S, "ra"
    else:
        x, y, an = m + 8 * S, m + 44 * S, "la"
    for i, ln in enumerate(lines):
        d.text((x, y + i * 20 * S), ln, font=f, fill=spot if i == 0 else grey, anchor=an)
    # thin rule + ticks
    yy = y + len(lines) * 20 * S + 8 * S
    x0, x1 = (x - 190 * S, x) if an == "ra" else (x, x + 190 * S)
    d.line([(x0, yy), (x1, yy)], fill=grey, width=1)
    for i in range(12):
        tx = x0 + i * (x1 - x0) / 11
        d.line([(tx, yy), (tx, yy + (8 if i % 4 == 0 else 4) * S)], fill=grey, width=1)
    # barcode bottom right
    bx, by = w - m - 150 * S, h - m - 30 * S
    xx = bx
    while xx < bx + 140 * S:
        wd = rng.choice([1, 1, 2, 3]) * S
        d.rectangle((xx, by, xx + wd - 1, by + 18 * S), fill=grey)
        xx += wd + rng.choice([1, 2, 3]) * S
    return screen(img, lay.point(lambda v: int(v * .85)))


def dot_grid(img, S, x0, y0, cols=14, rows=9, gap=13, color=(200, 200, 212)):
    lay = Image.new("RGB", img.size, 0)
    d = ImageDraw.Draw(lay)
    rng = random.Random(7)
    for r in range(rows):
        for c in range(cols):
            if rng.random() < 0.82:
                x, y = x0 + c * gap * S, y0 + r * gap * S
                rr = rng.choice([1.2, 1.6, 2.2]) * S
                d.rectangle((x - rr, y - rr, x + rr, y + rr), fill=color)
    return screen(img, lay.point(lambda v: v // 2))


# original glyphs (line icons) for the element row
def glyph(d, kind, cx, cy, r, col, wd):
    def ln(pts):
        d.line(pts, fill=col, width=wd, joint="curve")
    if kind == "wing":
        for k in range(3):
            ln([(cx - r * .9, cy + r * .5 - k * r * .35), (cx, cy + r * .2), (cx + r * .9, cy + r * .5 - k * r * .35)])
    elif kind == "star":
        star4(d, cx, cy, r, col, thin=0.2)
    elif kind == "crack":
        ln([(cx - r * .2, cy - r), (cx + r * .2, cy - r * .3), (cx - r * .25, cy + r * .15), (cx + r * .15, cy + r)])
        ln([(cx + r * .2, cy - r * .3), (cx + r * .7, cy - r * .1)])
    elif kind in ("xeye", "redeye"):
        d.ellipse((cx - r, cy - r * .55, cx + r, cy + r * .55), outline=col, width=wd)
        if kind == "xeye":
            ln([(cx - r * .3, cy - r * .3), (cx + r * .3, cy + r * .3)])
            ln([(cx - r * .3, cy + r * .3), (cx + r * .3, cy - r * .3)])
        else:
            d.ellipse((cx - r * .32, cy - r * .32, cx + r * .32, cy + r * .32), fill=col)
    elif kind == "thorn":
        d.ellipse((cx - r * .8, cy - r * .8, cx + r * .8, cy + r * .8), outline=col, width=wd)
        for k in range(8):
            a = k * math.tau / 8
            ln([(cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8), (cx + math.cos(a + .25) * r * 1.15, cy + math.sin(a + .25) * r * 1.15)])
    elif kind == "knife":
        d.polygon([(cx - r * .15, cy + r * .2), (cx + r * .15, cy + r * .2), (cx, cy - r)], outline=col, width=wd)
        ln([(cx - r * .45, cy + r * .25), (cx + r * .45, cy + r * .25)])
        ln([(cx, cy + r * .25), (cx, cy + r)])
    elif kind == "heart":
        d.polygon([(cx, cy + r * .9), (cx - r * .95, cy - r * .05), (cx - r * .5, cy - r * .75), (cx, cy - r * .3),
                   (cx + r * .5, cy - r * .75), (cx + r * .95, cy - r * .05)], outline=col, width=wd)
    elif kind == "antler":
        for s in (-1, 1):
            ln([(cx + s * r * .15, cy + r), (cx + s * r * .45, cy), (cx + s * r * .9, cy - r * .9)])
            ln([(cx + s * r * .45, cy), (cx + s * r * .1, cy - r * .7)])
            ln([(cx + s * r * .68, cy - r * .45), (cx + s * r * 1.0, cy - r * .3)])
    elif kind == "halo":
        d.arc((cx - r, cy - r * .5, cx + r, cy + r * .5), 20, 160, fill=col, width=wd)
        d.arc((cx - r, cy - r * .5, cx + r, cy + r * .5), 200, 330, fill=col, width=wd)
    elif kind == "cup":
        d.rectangle((cx - r * .6, cy - r * .3, cx + r * .4, cy + r * .6), outline=col, width=wd)
        d.arc((cx + r * .15, cy - r * .15, cx + r * .85, cy + r * .45), 270, 90, fill=col, width=wd)
        for k in (-1, 0, 1):
            ln([(cx + k * r * .3 - r * .1, cy - r * .5), (cx + k * r * .3 - r * .05, cy - r * .9)])
    elif kind == "fang":
        ln([(cx - r, cy - r * .3), (cx + r, cy - r * .3)])
        d.polygon([(cx - r * .55, cy - r * .3), (cx - r * .25, cy - r * .3), (cx - r * .4, cy + r * .7)], outline=col, width=wd)
        d.polygon([(cx + r * .25, cy - r * .3), (cx + r * .55, cy - r * .3), (cx + r * .4, cy + r * .7)], outline=col, width=wd)


def glyph_row(img, kinds, y, S, spot, highlight=3):
    w, h = img.size
    lay = Image.new("RGB", (w, h), 0)
    d = ImageDraw.Draw(lay)
    n = len(kinds)
    gap = 74 * S
    x0 = w / 2 - gap * (n - 1) / 2
    for i, k in enumerate(kinds):
        col = (228, 224, 236) if i != highlight else (255, 255, 255)
        r = (19 if i != highlight else 26) * S
        glyph(d, k, x0 + i * gap, y, r, col, max(1, int(2.2 * S)))
    g = blur_q(lay, 14 * S)
    img = screen(img, tint(g.convert("L"), spot))
    return screen(img, lay)


def grain(img, rng_seed, amt=10):
    w, h = img.size
    rs = np.random.default_rng(rng_seed)
    n = rs.integers(-amt, amt + 1, size=(h, w, 1), dtype=np.int16)
    a = np.asarray(img, dtype=np.int16) + n
    # faint scanlines
    a[::3] -= 4
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")


def cutout_for(img, path=None, cache=None):
    if path and os.path.exists(path):
        return Image.open(path).convert("RGBA").resize(img.size).split()[-1]
    if cache and os.path.exists(cache):
        return Image.open(cache).convert("L").resize(img.size)
    try:
        from rembg import remove, new_session
        global _SESS
        try:
            _SESS
        except NameError:
            _SESS = new_session("isnet-anime")
        m = remove(img, session=_SESS).split()[-1]
        if cache:
            os.makedirs(os.path.dirname(cache) or ".", exist_ok=True)
            m.save(cache)
        return m
    except Exception as e:
        print("  (no cutout:", e, ")")
        return None


def fit_font(path, txt, max_w, size, weight=600, spacing=0, min_size=20):
    d = ImageDraw.Draw(Image.new("L", (8, 8)))
    while size > min_size:
        f = var_font(path, int(size), weight)
        w = sum(d.textlength(ch, font=f) for ch in txt) + spacing * (len(txt) - 1) if spacing else d.textlength(txt, font=f)
        if w <= max_w:
            return f, size
        size *= 0.94
    return var_font(path, int(min_size), weight), min_size


def mono_bg(img, mask, spot, S, keep=0.12, mist=(118, 120, 132)):
    """background -> near-monochrome grey mist; character keeps its colour"""
    a = np.asarray(img, dtype=np.int16)
    gray = (a[..., 0] * 30 + a[..., 1] * 59 + a[..., 2] * 11) // 100
    g3 = np.stack([gray] * 3, -1)
    bg = a * keep + g3 * (1 - keep)
    # lift into cool mist, compress contrast a little
    bg = bg * 0.78 + np.array(mist) * 0.22 - 12
    bg = np.clip(bg, 0, 255)
    m = np.asarray(mask.filter(ImageFilter.GaussianBlur(3 * S)), dtype=np.float32)[..., None] / 255.0
    out = a * m + bg * (1 - m)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def scrim(img, y0, y1, strength=0.78, side=None):
    """dark gradient band from y0 (clear) to y1 (dark); side=l/r limits it to a corner"""
    w, h = img.size
    g = np.zeros((h, w), np.float32)
    ys = np.arange(h, dtype=np.float32)
    col = np.clip((ys - y0) / max(1, (y1 - y0)), 0, 1) ** 1.4 * strength
    g[:] = col[:, None]
    if side:
        xs = np.arange(w, dtype=np.float32) / w
        hor = np.clip((0.85 - xs) / 0.6, 0, 1) if side == "l" else np.clip((xs - 0.15) / 0.6, 0, 1)
        g *= hor[None, :] ** 0.8
    a = np.asarray(img, dtype=np.float32)
    dark = np.array([5, 4, 9], np.float32)
    out = a * (1 - g[..., None]) + dark * g[..., None]
    return Image.fromarray(out.astype(np.uint8), "RGB")


def coverage(mask, box):
    if mask is None:
        return 0.5
    return float(np.asarray(mask.crop(tuple(int(v) for v in box)), dtype=np.float32).mean() / 255.0)


def behind(img, layer_rgb_fn, mask):
    """draw something, then put the character back on top"""
    top = img.copy()
    img = layer_rgb_fn(img)
    if mask is not None:
        img = Image.composite(top, img, mask)
    return img


# ---------- layouts ----------
def build(card):
    ch = CHARS[card.get("char", "lumi")]
    ch = {**ch, **card.get("override", {})}
    size = card.get("size", 1024)
    S = size / 1024
    rng = random.Random(card.get("seed", 1))
    src = Image.open(card["src"]).convert("RGB")
    w, h = src.size
    s = min(w, h)
    cx = card.get("crop_x", 0.5)
    left = int((w - s) * cx)
    plate = src.crop((left, (h - s) // 2, left + s, (h - s) // 2 + s)).resize((size, size), Image.LANCZOS)
    lay = card.get("layout", "splash")
    spot, spot2 = ch["spot"], ch["spot2"]
    W = H = size
    mask = cutout_for(plate, card.get("cutout"), card.get("mask_cache"))
    img = mono_bg(plate, mask, spot, S, keep=card.get("bg_keep", 0.14)) if mask is not None else grade(plate, spot, S)
    # spot glow behind her + ripples, on the background only
    def bgfx(im):
        im = ripples(im, (W * .5, H * .42), S)
        im = light_leak(im, spot, (W * .5, H * .5), 300 * S, card.get("glow", .32))
        return im
    img = behind(img, bgfx, mask)
    img = light_leak(img, spot, (W * .95, H * .06), 230 * S, .38)
    img = light_leak(img, spot2, (W * .03, H * .97), 200 * S, .25)

    if lay == "wanted":
        def word(im):
            fw, sz = fit_font(F_TITLE, ch["back"], W * .95, 260 * S, 800, spacing=int(2 * S))
            back = text_layer((W, H), ch["back"], fw, (W / 2, H * .36), "ms", spacing=int(2 * S))
            stone = Image.new("RGB", (W, H), (210, 208, 218))
            return Image.composite(stone, im, back.point(lambda v: int(v * .9)))
        fmask = None
        if mask is not None:
            xs = np.abs(np.arange(W, dtype=np.float32) / W - .5)
            band = np.clip((0.34 - xs) / 0.14, 0, 1)
            fmask = Image.fromarray((np.asarray(mask, np.float32) * band[None, :]).astype(np.uint8), "L")
        img = behind(img, word, fmask)
        img = scrim(img, H * .55, H * .98, .85)
        img = particles(img, ch["particles"], ch["holo"], rng, S, avoid=True, count=40)
        img = glyph_row(img, ch["glyphs"], 58 * S, S, spot)
        fn, sz = fit_font(F_TITLE, ch["name"], W * .62, 170 * S, 600, spacing=int(-2 * S))
        ny = H * .72
        img = glitch_title(img, ch["name"], fn, (W / 2, ny), spot, rng, S, anchor="mm",
                           spacing=int(-2 * S), face=(252, 226, 234), glow_amt=1.5)
        img = flare(img, W * .53, ny - 4 * S, spot, S, length=430, angle=-24)
        fb = var_font(F_TITLE, int(40 * S), 600)
        img = glitch_title(img, "BOUNTY", fb, (W * .06, H - 146 * S), spot, rng, S, face=(200, 198, 208),
                           glow_amt=.15, slices=0)
        fnum, _ = fit_font(F_TITLE, ch["bounty"], W * .9, 120 * S, 700)
        img = glitch_title(img, ch["bounty"], fnum, (W / 2, H - 26 * S), spot, rng, S, anchor="ms",
                           face=(212, 210, 220), glow_amt=.2, slices=2)

    elif lay in ("splash", "duo"):
        # put the name in the bottom corner the character covers least
        cl = coverage(mask, (0, H * .7, W * .55, H))
        cr = coverage(mask, (W * .45, H * .7, W, H))
        side = card.get("title_side") or ("l" if cl <= cr else "r")
        img = scrim(img, H * .5, H * .99, .82, side=side)
        img = particles(img, ch["particles"], ch["holo"], rng, S, avoid=True, count=70)
        img = hud(img, ch["hud"], rng, S, spot, corner="tr" if side == "l" else "tl")
        x = 58 * S if side == "l" else W - 58 * S
        an = "ls" if side == "l" else "rs"
        img = dot_grid(img, S, (40 * S) if side == "l" else (W - 220 * S), H - 300 * S)
        fn, sz = fit_font(F_TITLE, ch["name"], W * .58, 150 * S, 600, spacing=int(2 * S))
        ny = H - 120 * S
        img = glitch_title(img, ch["name"], fn, (x, ny), spot, rng, S, anchor=an, spacing=int(2 * S),
                           face=(252, 238, 243), glow_amt=1.2)
        fs, _ = fit_font(F_SUB, ch["sub"], W * .55, 30 * S, 600, spacing=int(9 * S))
        img = glitch_title(img, ch["sub"], fs, (x + (6 * S if side == "l" else -6 * S), ny + 44 * S), spot, rng, S,
                           anchor=an, spacing=int(9 * S), face=(222, 216, 228), glow_amt=.5, slices=0)
        fx = x + (60 * S if side == "l" else -60 * S)
        img = flare(img, fx, ny - sz * .62, spot, S, length=200, angle=-12)

    elif lay == "banner":
        cl = coverage(mask, (0, 0, W * .3, H))
        cr = coverage(mask, (W * .7, 0, W, H))
        left_side = card.get("title_side", "l" if cl <= cr else "r") == "l"
        lay2 = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(lay2)
        d.polygon([(W * .55, 0), (W * .68, 0), (W * .25, H), (W * .12, H)], fill=60)
        img = behind(img, lambda im: screen(im, tint(blur_q(lay2, 30 * S), spot2)), mask)
        img = scrim(img, H * .62, H * .99, .8, side="r" if left_side else "l")
        img = particles(img, ch["particles"], ch["holo"], rng, S, avoid=True, count=55)
        fn, _ = fit_font(F_TITLE, ch["name"], H * .62, 132 * S, 600, spacing=int(10 * S))
        tmp = Image.new("RGB", (H, W), 0)
        tmp = glitch_title(tmp, ch["name"], fn, (H - 70 * S, 140 * S), spot, rng, S, anchor="ra",
                           spacing=int(10 * S), face=(252, 238, 243))
        rot = tmp.rotate(90, expand=True)
        bb = rot.getbbox() or (0, 0, W, H)
        piece = rot.crop((max(0, bb[0] - 40), 0, min(W, bb[2] + 40), H))
        place = Image.new("RGB", (W, H), 0)
        px = int(30 * S) if left_side else int(W - 30 * S - piece.size[0])
        place.paste(piece, (px, 0))
        img = screen(img, place)
        d = ImageDraw.Draw(img)
        bx = W - 300 * S if left_side else 60 * S
        for i in range(5):
            star4(d, bx + 20 * S + i * 52 * S, H - 120 * S, 18 * S, (255, 214, 120), thin=.3)
        fm = font(F_MONO, int(18 * S))
        d.rectangle((bx, H - 82 * S, bx + 140 * S, H - 52 * S), fill=spot)
        d.text((bx + 12 * S, H - 67 * S), "LIMITED", font=fm, fill=(255, 255, 255), anchor="lm")
        fs, _ = fit_font(F_SUB, ch["sub"], W * .5, 30 * S, 600, spacing=int(8 * S))
        sx, san = (W - 44 * S, "rs") if left_side else (60 * S, "ls")
        img = glitch_title(img, ch["sub"], fs, (sx, H - 160 * S), spot, rng, S, anchor=san,
                           spacing=int(8 * S), face=(232, 226, 236), glow_amt=.5, slices=0)
        img = hud(img, ch["hud"][:2], rng, S, spot, corner="tr" if left_side else "tl")

    img = grain(img, card.get("seed", 1))
    os.makedirs(os.path.dirname(card["out"]) or ".", exist_ok=True)
    if card["out"].lower().endswith(".jpg"):
        img.save(card["out"], quality=92)
    else:
        img.save(card["out"])
    print("ok", card["out"])
    return img


if __name__ == "__main__":
    cards = json.load(open(sys.argv[1]))
    for c in cards:
        build(c)
