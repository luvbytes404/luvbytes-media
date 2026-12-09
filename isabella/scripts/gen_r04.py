# Isabella revival r04 (2026-12-09, Opus): new options only where Viki asked on the review page.
#   portrait "new ones, beach ones" -> 6 beach portraits; cast-marina "new ones" -> 5; song "new ones" -> 5; thumb "a few new ones" -> 6
#   (she picked r03 t04a: pale blue off-shoulder, glossy eyes, cold blue rain light, so thumbs stay intimate + one strong light).
# Look = r02 block (plain tail, slim waist) + r03 skin-spot negatives; ears weight lowered to 1.0 in close-ups to calm spot bleed.
#   python gen_r04.py [count]   (run from the art folder, next to gen_r01.py / gen_r02.py / gen_r03_thumbs.py)
import sys, json, random
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); import gen_r01 as g; import gen_r02 as g2; import gen_r03_thumbs as g3
fs = g.fs
OUT = Path(r'D:\Stable Diffusion Forge Neo\webui\outputs\txt2img-images\2026-12-09\Isabella revival r04 picks')
V, Q, LV = g.V, g.Q, ', looking at viewer'
ISA = g2.ISA                                     # full-body look (tail in frame)
ISAC = g3.ISA.replace('(snow leopard ears:1.2)', 'snow leopard ears')   # close-ups
MARINA = g.MARINA
NEG = fs.NEG + g.XNEG + g.COVER + g2.FIX + g3.SPOTS
S = [
 # PORTRAIT (info card), beach, covered, portrait shape
 ('portrait', 1, 1.5, V, ISA + '(sapphire blue bikini, gold rings:1.2), sheer white beach wrap, gold anklet, ',
  'cowboy shot, standing at the shoreline, hand on hip, chin raised, smug smile, turquoise sea, white sand, bright midday sun, wind in hair'),
 ('portrait', 2, 1.5, V, ISA + '(white one-piece swimsuit, high-cut:1.2), wide-brimmed sun hat, ',
  'cowboy shot, from below, holding her sun hat against the wind, playful smirk, golden hour, private beach, palm shadows'),
 ('portrait', 3, 1.5, V, ISA + '(black bikini, gold chain belt:1.2), sunglasses on head, ',
  'cowboy shot, leaning on the railing of a white yacht, champagne flute, haughty look, deep blue sea, bright sun, sparkling water'),
 ('portrait', 4, 1.5, V, ISA + '(pale blue bikini, white sarong:1.2), ',
  'cowboy shot, sitting on a white daybed under a cabana, sipping a coconut drink, lazy smile, flowing white curtains, dappled sunlight'),
 ('portrait', 5, 1.5, V, ISA + '(sapphire blue swimsuit, cutout:1.2), gold sunglasses, ',
  'cowboy shot, walking out of the sea, wet hair, water droplets, confident smirk, sunset, orange and pink sky, sparkling waves'),
 ('portrait', 6, 1.5, V, ISA + '(white bikini, oversized white shirt open:1.2), ',
  'cowboy shot, sitting on a beach towel, knees up, tail curled beside her, small genuine smile, seashells, soft morning light, calm sea'),
 # MARINA (manager), new looks of the same woman
 ('cast-marina', 6, 1.5, V, MARINA, 'cowboy shot, holding a coffee cup and a phone, rolling her eyes, standing in a snowy street outside a boutique, morning light'),
 ('cast-marina', 7, 1.5, V, MARINA, 'upper body, pushing up her glasses, knowing smirk, cluttered office with mood boards and fabric swatches, desk lamp, evening'),
 ('cast-marina', 8, 1.5, V, MARINA, 'cowboy shot, from below, arms crossed, stern but proud look, backstage of a fashion show, rails of dresses, warm makeup lights'),
 ('cast-marina', 9, 1.5, V, MARINA, 'upper body, sitting in the back of a car, laptop on her knees, tired smile, city lights through the window, night'),
 ('cast-marina', 10, 1.5, V, MARINA, 'cowboy shot, holding an umbrella in the snow, waiting by a black car, checking her phone, dusk, street lamps'),
 # SONG COVER "Diamond Dreamgirl" (1:1, one character, catchy)
 ('song', 6, 2, Q, ISAC + 'sapphire blue sequin dress, thin straps, ', 'upper body, lying on her back on a pile of diamonds and pearls, from above, hair spread out, dreamy smile, sparkles, deep blue light'),
 ('song', 7, 2, Q, ISAC + 'white fur stole, bare shoulders, diamond tiara, ', 'upper body, holding a giant heart-shaped blue diamond to her chest, soft smile, falling glitter, dark background, single spotlight'),
 ('song', 8, 2, Q, ISAC + 'pale blue satin dress, ', 'upper body, inside a giant glass snow globe, hands pressed on the glass, wistful look, snow swirling, gold light, dark background'),
 ('song', 9, 2, Q, ISAC + 'black off-shoulder top, diamond earrings, ', 'close-up, reflected in a broken mirror, one tear, faint smile, cracked glass, cold blue and gold light'),
 ('song', 10, 2, Q, ISAC + 'sapphire blue sequin dress, ', 'upper body, singing on a stage, microphone stand, eyes on the viewer, giant diamond shaped stage lights behind her, glitter in the air'),
 # THUMB extras (appended after r03 on the page), intimate, one light colour
 ('thumb', 11, 2.5, Q, ISAC + 'pale blue off-shoulder top, ', 'close-up, glossy eyes, small sad smile, rain on the window, cold blue night light, dark room'),
 ('thumb', 12, 2.5, Q, ISAC + 'white silk slip dress, thin straps, ', 'close-up, head resting on a white pillow, soft gaze, cold moonlight from a window, dark bedroom'),
 ('thumb', 13, 2.5, Q, ISAC + 'black velvet off-shoulder top, ', 'close-up, chin on her hand, half-lidded eyes, lips parted, warm gold candlelight, black background'),
 ('thumb', 14, 2.2, Q, ISAC + 'cream fur coat, ', 'upper body, snowflakes in her hair, blushing, shy smile, warm street lamp glow, dark snowy night'),
 ('thumb', 15, 2.5, Q, ISAC + 'sapphire blue satin top, ', 'close-up, looking up at the viewer, pouty lips, blue diamond earrings glinting, deep sapphire light, dark background'),
 ('thumb', 16, 2.5, Q, ISAC + 'black choker, black satin top, ', 'close-up, lying on her side, hair over one eye, sultry gaze, single warm amber lamp, dark room'),
]


def run(limit=None):
    OUT.mkdir(parents=True, exist_ok=True)
    rnd = random.Random(2026120904); items = []
    for i, (slot, n, zoom, size, ident, body) in enumerate(S):
        seed = rnd.randrange(1, 2**31)
        if limit and i >= limit: break
        name = f'isabella-r04-{slot}-t{n:02d}'
        prompt = g.head(zoom) + ident + body + LV
        neg = NEG + (g.TNEG if slot == 'thumb' else '')
        out = OUT / f'{name}.png'
        if not out.exists():
            r = fs.call('txt2img', fs.draft_payload(prompt, neg, seed, size))
            assert 'novaFurryXL_ilV135' in json.loads(r['info'])['infotexts'][0], 'wrong model loaded'
            fs.save(r, out); print('ok', out.name, flush=True)
        items.append(dict(file=str(out), name=name, slot=slot, seed=seed, prompt=prompt, negative=neg, size=list(size)))
    (HERE / 'r04-meta').mkdir(exist_ok=True)
    json.dump(items, open(HERE / 'r04-meta' / 'shots-r04.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    small(items); print('DONE', len(items), flush=True)


def small(items):
    from PIL import Image, ImageDraw
    sd = HERE / 'r04-small'; sd.mkdir(exist_ok=True)
    T = 220; cols = 11; rows = (len(items) + cols - 1) // cols
    sh = Image.new('RGB', (cols * T, rows * (T + 16)), 'black'); d = ImageDraw.Draw(sh)
    for i, it in enumerate(items):
        im = Image.open(it['file']).convert('RGB')
        s = im.copy(); s.thumbnail((640, 640)); s.save(sd / (it['name'] + '.jpg'), quality=86)
        im.thumbnail((T, T)); x, y = (i % cols) * T, (i // cols) * (T + 16)
        sh.paste(im, (x + (T - im.size[0]) // 2, y)); d.text((x + 3, y + T + 1), it['name'].replace('isabella-r04-', ''), fill='yellow')
    sh.save(HERE / 'r04-contact.jpg', quality=80)


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else None); print('ALL DONE', flush=True)
