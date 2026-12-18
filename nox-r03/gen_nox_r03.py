"""The Nox r03 (2026-12-18, Viki's notes on r02): varied camera angles + expressions, signature weapons, canon powers
(Nox parasite = tentacles, Nox bloodline = hemomancy for the canon members only), Elysia always bodysuit + scythe, Maria less muscular,
Ophelia twisted / sewn / split monster form, and a fleshy dungeon world set.
python gen_nox_r03.py count | test | run [maria,ivy,...,world|all] | picker [set,...|all]
Reuses ComfyUI helpers from gen_nox.py (waits for an empty queue before each set). Output out/r03_<set>/<key>.png + manifest_r03.jsonl."""
import sys, json
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import gen_nox as G
from nox_cast import CAST, ORDER, GUARD
from nox_r03 import R3, W3

G.PROP['athletic'] = 'stylised tall athletic adult proportions'
G.PROP['muscular'] = 'stylised strong muscular adult proportions'
THREAD = 'https://claude.ai/code/project/chan_0161yJvtsJHYbMh2YGN8hkcB?thread=cmsg_0161yJvtsJHYbMh2YGN8hkcBBdrdZ4JxPv4h75qrqAehSP'
SETS = ORDER + ['world']


def jobs(ck):
    if ck == 'world': return world_jobs()
    c = R3[ck]; J = []
    for i, (title, cam, expr, look, act, sz) in enumerate(c['shots'], 1):
        for st in (('light' if i % 2 else 'heavy'), 'kat'):
            slabel, loras, pre = G.STYLES[st]
            p = (f"{pre(c['body'])} {cam}. An illustration of {c['anchor']}, {expr}. {look[0].upper() + look[1:]}. {act} "
                 + (G.TAIL + ' ' if st == 'kat' else '') + GUARD[c['pron']])
            J.append(dict(key=f'{ck}_s{i:02d}_{st}', set=ck, prompt=' '.join(p.split()), loras=loras,
                          size=G.WIDE if sz == 'W' else G.PORT,
                          seed=18230000 + ORDER.index(ck) * 1000 + i * 10 + (st == 'kat'),
                          meta=dict(char=ck, shot=i, title=title, cam=cam.split(',')[0], style=st, style_name=slabel)))
    return J


def world_jobs():
    J = []
    for i, (k, title, text) in enumerate(W3, 1):
        for st in (('light' if i % 2 else 'heavy'), 'kat'):
            slabel, loras, pre, tail = G.WSTYLES[st]
            p = f"{pre} {text} Dark gothic body-horror fantasy, raw red flesh tones, bone white and black, wet glossy highlights.{tail}"
            J.append(dict(key=f'{k}_{st}', set='world', prompt=' '.join(p.split()), loras=loras, size=G.WIDE,
                          seed=18239000 + i * 10 + (st == 'kat'), meta=dict(char='world', shot=i, title=title, cam='scene', style=st, style_name=slabel)))
    return J


def batch(J):
    """gen_nox.batch appends to manifest.jsonl; redirect that to manifest_r03.jsonl."""
    import builtins
    real_open = builtins.open
    def o(f, *a, **k):
        if str(f).endswith('manifest.jsonl'): f = HERE / 'manifest_r03.jsonl'
        return real_open(f, *a, **k)
    builtins.open = o
    try: G.batch(J, HERE / 'out')
    finally: builtins.open = real_open


def lw(r): return ' + '.join(f"{a.split(chr(92))[-1].replace('.safetensors', '')} {b}" for a, b in r['loras'])


def picker(s):
    man = {}
    for line in open(HERE / 'manifest_r03.jsonl', encoding='utf-8'):
        r = json.loads(line); man[r['key']] = r
    rows = sorted([r for r in man.values() if r['set'] == f'r03_{s}'], key=lambda r: (r['shot'], r['style'] == 'kat'))
    items = [dict(section='shots', src=str(HERE / 'out' / f"r03_{s}" / f"{r['key']}.png"), id=r['key'],
                  label=f"S{r['shot']:02d} · {r['title']} · {r['style_name']}",
                  caption=f"LoRAs: {lw(r)} | Krea 2 turbo int8, euler/simple, 8 steps, cfg 1, low-res draft | seed {r['seed']} | {r['size'][0]}x{r['size'][1]}\nPrompt: {r['prompt']}",
                  tags=dict(shot=r['shot'], style=r['style']), w=r['size'][0], h=r['size'][1])
             for r in rows if (HERE / 'out' / f"r03_{s}" / f"{r['key']}.png").exists()]
    if s == 'world':
        title, sub = '🕳️ World · the flesh dungeons', 'Krea 2 low-res drafts (2026-12-18, r03): fleshy dungeons below the manor, chained mutated creatures. Each scene once in favourite mix (Light or Heavy) and once in Kat fire.'
    else:
        title = f"{CAST[s]['emoji']} {CAST[s]['name']} · new angles, expressions, weapons"
        sub = 'Krea 2 low-res drafts (2026-12-18, r03 from your r02 notes): every shot a different camera angle and expression, signature weapon and canon powers. Each shot once in favourite mix (Light or Heavy) and once in Kat fire.'
    M = dict(bot='the-nox', name='The Nox', emoji='🩸', round=f'r03-{s}', title=title, sub=sub, thread=THREAD,
             sections=[dict(key='shots', label='Shots (pairs: favourite mix, then Kat fire)', shape='portrait')], items=items)
    out = HERE / 'picker' / f'r03_{s}.json'; out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding='utf-8'); print(s, len(items), '->', out)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'count'
    sets = SETS if len(sys.argv) < 3 or sys.argv[2] == 'all' else sys.argv[2].split(',')
    if cmd == 'count':
        t = 0
        for s in SETS: n = len(jobs(s)); t += n; print(s, n)
        print('total', t)
    elif cmd == 'test':
        J = [j for j in jobs('maria') if j['key'].startswith('maria_s01_')] + [j for j in jobs('ophelia') if j['key'].startswith('ophelia_s01_')]
        for j in J: j['set'] = '_test_r03'
        G.wait_turn(); batch(J)
        for j in J: print(j['key'], j['prompt'][:300])
    elif cmd == 'run':
        for s in sets:
            J = jobs(s)
            for j in J: j['set'] = f'r03_{s}'
            G.wait_turn(); batch(J)
        print('done r03')
    elif cmd == 'picker':
        for s in sets: picker(s)
