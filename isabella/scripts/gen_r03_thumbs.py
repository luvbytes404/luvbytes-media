# Isabella revival r03 THUMBNAILS ONLY (2026-12-09, Opus): 10 new 1:1 lines x 2 seeds = 20 low-res takes.
# Why: r01/r02 thumbs not at Zadie's level (zadie-thumb-t09_3-mosh.png) and r02 takes had spots on her skin.
# Zadie standard: tight close bust (zoom 2-2.5), ONE strong light colour, dark moody background, intimate expression,
# plain tops, no hands over mouth, no hoodies, eye contact. Each line its own colour + mood so all 10 differ.
# Skin-spot fix: no "snow leopard girl"/"spotted tail" words in thumbs (ears say it), tail only where it is in frame,
# "smooth skin" positive, stronger spot/freckle/mole negatives. Look block otherwise = r02 (white hair over one eye, blue eyes).
#   python gen_r03_thumbs.py [count]   (run from the art folder, next to gen_r01.py)
import sys, json, random
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); import gen_r01 as g
fs = g.fs
OUT = Path(r'D:\Stable Diffusion Forge Neo\webui\outputs\txt2img-images\2026-12-09\Isabella revival r03 thumbs')
ISA = ('1girl, solo, adult, mature female, (snow leopard ears:1.2), animal ears, (white hair:1.2), long hair, '
       '(hair over one eye:1.2), side bangs, (blue eyes:1.25), (light tan skin:1.1), smooth skin, large breasts, gold necklace, ')
TAIL = 'white snow leopard tail, '
SPOTS = (' (spots on skin, spotted skin, leopard print skin, freckles, moles, skin blemishes, dots on face:1.35),'
         ' (fur on arms, body fur, animal arms:1.3), (huge breasts, gigantic breasts:1.3),')
LV = ', looking at viewer'
Q = (1024, 1024)
# (n, zoom, outfit, scene)  one strong light colour each
T = [
 (1, 2.5, 'black velvet off-shoulder top, bare shoulders, diamond earrings, ',
  'close-up, head tilted, half-lidded eyes, slow smug smile, warm gold rim light from one side, deep black background, faint diamond sparkle bokeh'),
 (2, 2.5, 'white silk slip dress, thin straps, ',
  'close-up, lying on her back, hair spread over black satin sheets, upside-down view from above, soft teasing smile, cold sapphire blue moonlight, dark bedroom'),
 (3, 2.2, 'black turtleneck, ',
  'close-up, leaning toward the viewer, chin on folded arms on a dark marble bar, bored pout turning into a smirk, single amber pendant lamp above, dark lounge'),
 (4, 2.5, 'pale blue satin off-shoulder dress, ',
  'close-up, glossy eyes about to cry, trembling small smile, rain-streaked window, cold blue night light, dark room'),
 (5, 2.5, 'black lace camisole, ',
  'close-up, biting her lower lip, flushed cheeks, shy upward glance, warm rose pink lamp light, dark velvet background'),
 (6, 2.2, 'cream fur stole over bare shoulders, ',
  'close-up, from below, haughty stare down at the viewer, one eyebrow raised, red velvet curtain glow, dark theatre box'),
 (7, 2.5, 'white cashmere off-shoulder sweater, ' + TAIL,
  'close-up, cheek resting on her own fluffy tail, sleepy soft smile, warm orange fireplace glow on one side of her face, dark cozy room'),
 (8, 2.2, 'black high-neck crop top, ',
  'upper body, looking back over her shoulder, sharp smirk, magenta neon rim light, falling snow, dark city night'),
 (9, 2.5, 'sapphire blue sequin dress, thin straps, ',
  'close-up, lips near a champagne coupe, wink, cool silver spotlight, black background, floating glitter'),
 (10, 2.5, 'black choker, black satin top, ',
  'close-up, slightly dutch angle, intense lidded stare, lips parted, deep crimson light from below, black background'),
]


def run(limit=None):
    OUT.mkdir(parents=True, exist_ok=True)
    rnd = random.Random(2026120903); items = []
    for n, zoom, outfit, scene in T:
        for take in (1, 2):
            seed = rnd.randrange(1, 2**31)
            if limit and len(items) >= limit: break
            name = f'isabella-r03-thumb-t{n:02d}{"ab"[take - 1]}'
            prompt = g.head(zoom) + ISA + outfit + scene + LV
            neg = fs.NEG + g.XNEG + g.COVER + g.TNEG + SPOTS
            out = OUT / f'{name}.png'
            if not out.exists():
                r = fs.call('txt2img', fs.draft_payload(prompt, neg, seed, Q))
                assert 'novaFurryXL_ilV135' in json.loads(r['info'])['infotexts'][0], 'wrong model loaded'
                fs.save(r, out); print('ok', out.name, flush=True)
            items.append(dict(file=str(out), name=name, slot='thumb', seed=seed, prompt=prompt, negative=neg, size=list(Q)))
    (HERE / 'r03-meta').mkdir(exist_ok=True)
    json.dump(items, open(HERE / 'r03-meta' / 'shots-r03.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    small(items); print('DONE', len(items), flush=True)


def small(items):
    from PIL import Image, ImageDraw
    sd = HERE / 'r03-small'; sd.mkdir(exist_ok=True)
    S = 220; cols = 10; rows = (len(items) + cols - 1) // cols
    sh = Image.new('RGB', (cols * S, rows * (S + 16)), 'black'); d = ImageDraw.Draw(sh)
    for i, it in enumerate(items):
        im = Image.open(it['file']).convert('RGB')
        s = im.copy(); s.thumbnail((640, 640)); s.save(sd / (it['name'] + '.jpg'), quality=86)
        im.thumbnail((S, S)); x, y = (i % cols) * S, (i // cols) * (S + 16)
        sh.paste(im, (x, y)); d.text((x + 3, y + S + 1), it['name'].replace('isabella-r03-', ''), fill='yellow')
    sh.save(HERE / 'r03-contact.jpg', quality=80)


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else None); print('ALL DONE', flush=True)
