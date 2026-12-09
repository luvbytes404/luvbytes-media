# Isabella revival r02 (2026-12-09, Opus): SAME 65 take lines as gen_r01.py with the r01 misses fixed, new seeds.
# r01 misses: her arms/shoulders turned into spotted fur, huge tail blobs crowding every frame, breasts drifting huge,
# Oksana too busty, one blue-eyed father with orange eyes. Fixes: plain "snow leopard tail" (no weight, no thick/fluffy),
# no curvy/wide hips tags, negatives for body fur + oversized/multiple tails + huge breasts; Oksana slim, covered.
#   python gen_r02.py [count]   (run from the art folder, next to gen_r01.py)
import sys, json, random
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); import gen_r01 as g
fs = g.fs
OUT = Path(r'D:\Stable Diffusion Forge Neo\webui\outputs\txt2img-images\2026-12-09\Isabella revival r02 picks')
OLD_ISA = g.ISA
ISA = OLD_ISA.replace('(thick fluffy snow leopard tail, spotted tail:1.2), ', 'snow leopard tail, ').replace('large breasts, narrow waist, wide hips, curvy, ', 'large breasts, slim waist, ')
OLD_OKS = g.OKSANA
OKS = OLD_OKS.replace('laugh lines, plump, ', 'laugh lines, slim, (small breasts:1.1), ').replace('cream blouse, ', 'cream high-collar blouse, ')
FIX = (' (fur on arms, furry arms, animal arms, body fur, leopard print skin, spots on skin:1.3), (multiple tails, oversized tail, giant tail:1.2),'
       ' (huge breasts, gigantic breasts:1.3),')
OKSNEG = ' (large breasts, cleavage:1.3),'
EYES = ' (orange eyes, red eyes, yellow eyes:1.2),'


def run(limit=None):
    OUT.mkdir(parents=True, exist_ok=True)
    rnd = random.Random(2026120902); items = []
    for i, (slot, n, zoom, size, ident, body) in enumerate(g.S):
        seed = rnd.randrange(1, 2**31)
        if limit and i >= limit: break
        ident = ident.replace(OLD_ISA, ISA).replace(OLD_OKS, OKS)
        name = f'isabella-r02-{slot}-t{n:02d}'
        prompt = g.head(zoom) + ident + body
        neg = fs.NEG + g.XNEG + g.COVER + FIX + (g.TNEG if slot == 'thumb' else '') + (OKSNEG if slot == 'cast-oksana' else '') + (EYES if slot == 'cast-father' else '')
        out = OUT / f'{name}.png'
        if not out.exists():
            r = fs.call('txt2img', fs.draft_payload(prompt, neg, seed, size))
            assert 'novaFurryXL_ilV135' in json.loads(r['info'])['infotexts'][0], 'wrong model loaded'
            fs.save(r, out); print('ok', out.name, flush=True)
        items.append(dict(file=str(out), name=name, slot=slot, seed=seed, prompt=prompt, negative=neg, size=list(size)))
    (HERE / 'r02-meta').mkdir(exist_ok=True)
    json.dump(items, open(HERE / 'r02-meta' / 'shots-r02.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    small(items); print('DONE', len(items), flush=True)


def small(items):
    from PIL import Image, ImageDraw
    sd = HERE / 'r02-small'; sd.mkdir(exist_ok=True)
    T = 220; cols = 10; rows = (len(items) + cols - 1) // cols
    sh = Image.new('RGB', (cols * T, rows * (T + 16)), 'black'); d = ImageDraw.Draw(sh)
    for i, it in enumerate(items):
        im = Image.open(it['file']).convert('RGB')
        s = im.copy(); s.thumbnail((640, 640)); s.save(sd / (it['name'] + '.jpg'), quality=86)
        im.thumbnail((T, T)); x, y = (i % cols) * T, (i // cols) * (T + 16)
        sh.paste(im, (x + (T - im.size[0]) // 2, y)); d.text((x + 3, y + T + 1), it['name'].replace('isabella-r02-', ''), fill='yellow')
    sh.save(HERE / 'r02-contact.jpg', quality=80)


if __name__ == '__main__':
    run(int(sys.argv[1]) if len(sys.argv) > 1 else None); print('ALL DONE', flush=True)
