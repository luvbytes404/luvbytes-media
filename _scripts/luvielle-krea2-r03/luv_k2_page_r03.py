"""Luvielle Krea 2 r03 review page (sections from meta sec/row) (hearts + notes + fold) + Desk Picker round luvielle / krea2-r01.
Page -> Workshop\\bots\\Luvielle\\art\\krea2-r01\\_page (index.html + base64 webp packs p/*.json).
usage: python -I luv_k2_page.py [--no-picker]   -> prints the files for publish_files"""
import base64, io, json, os, re, subprocess, sys
from pathlib import Path
from PIL import Image
WS = Path(r'D:\Claude Code\LuvBytes\LuvBytes Bot Workshop')
SRC = WS / 'bots' / 'Luvielle' / 'art' / 'krea2-r03'
HERE = Path(__file__).parent
TPL = WS / 'tools' / 'krea2-test' / 'r3' / 'bold_template.html'
T = SRC / '_page'; (T / 'p').mkdir(parents=True, exist_ok=True)
for f in (T / 'p').glob('*.json'): f.unlink()
THREAD = 'https://claude.ai/code/project/chan_0161yJvtsJHYbMh2YGN8hkcB?thread=cmsg_0161yJvtsJHYbMh2YGN8hkcBGm1uZH2yn4KuqZthtyZcAC'
ORDER = ['cyber', 'paint', 'splash', 'd16', 'fav']
drop = set((HERE / 'drop_r03.txt').read_text(encoding='utf-8').split()) if (HERE / 'drop_r03.txt').exists() else set()
metas = {}
for st in ORDER:
    p = SRC / st / 'meta.json'
    if not p.exists(): continue
    for k, m in json.loads(p.read_text(encoding='utf-8')).items():
        f = SRC / st / f'{k}.png'
        if f.exists() and f'{st}/{k}' not in drop: m['file'] = str(f); metas[f'{st}__{k}'] = m
SHORT = {'fav': 'Favourite mix', 'paint': 'Thick paint', 'd16': 'D16 poster', 'splash': 'Splash art', 'cyber': 'Cyber graphic'}
cache = {}


def thumb(path):
    if path not in cache:
        im = Image.open(path).convert('RGB'); im.thumbnail((640, 640), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'WEBP', quality=72); cache[path] = (b.getvalue(), im.size)
    return cache[path]


def img(n):
    m = metas[n]; d, (w, h) = thumb(m['file'])
    return dict(id=n, src=m['file'], w=w, h=h, nsfw=m.get('nsfw', False), cap=f"{SHORT[m['style']]} · {m['title']}")


def pick(pred):
    return sorted([n for n, m in metas.items() if pred(m)], key=lambda n: ORDER.index(metas[n]['style']))


secs = []
LOR = 'Styles left to right: ' + ', '.join(SHORT[s] for s in ORDER) + '.'
NOTES = {'red': 'Five new Red looks, darker, creepier, more broken. Still only the black celestial suit with red cracks, no glasses, nothing on her head.',
         'user': 'Four takes on the {user} stand-in: glitchy static with USER text. Pick one and it goes into scenes 07, 11, 15 and 19.',
         's14': 'New lore: the weak, reforming Red absorbs Pink\'s core and turns it red. Four cinematic takes.',
         'scenes': 'Framed freely: Luvielle only where she belongs, no forced first person (only scene 15 keeps her POV).'}
SUBS = {'red': 'portrait + full body', 'user': 'placeholder doll', 's14': 'spoiler', 'scenes': 'one take per scene'}
order = []
for n, m in metas.items():
    key = (m['sec'], m['secname'])
    if key not in order: order.append(key)
for sid, sname in order:
    rows, seen = [], []
    for n, m in metas.items():
        if m['sec'] == sid and m['key'] not in seen: seen.append(m['key'])
    for k in seen:
        xs = pick(lambda m: m['key'] == k)
        if xs: rows.append(dict(id=f'{sid}-{k}', label=metas[xs[0]]['title'], sub=LOR, imgs=[img(n) for n in xs]))
    secs.append(dict(id=sid, name=sname, sub=SUBS.get(sid, ''), note=NOTES.get(sid, ''), rows=rows))
secs = [s for s in secs if s['rows']]
(SRC / '_page' / 'secs.json').write_text(json.dumps(secs, ensure_ascii=False), encoding='utf-8')
packs = []
for s in secs:
    flat = [x for r in s['rows'] for x in r['imgs']]
    for c in range(0, len(flat), 36):
        name = f"p/{s['id']}_{c // 36}.json"; packs.append(name)
        (T / name).write_text(json.dumps(['data:image/webp;base64,' + base64.b64encode(cache[x['src']][0]).decode() for x in flat[c:c + 36]]), encoding='utf-8')
        for j, x in enumerate(flat[c:c + 36]): x['pk'] = name; x['pi'] = j
data = json.dumps(dict(sections=[dict(id=s['id'], name=s['name'], sub=s['sub'], note=s['note'], rows=[dict(id=r['id'], label=r['label'], sub=r['sub'], imgs=[dict(id=x['id'], pk=x['pk'], pi=x['pi'], w=x['w'], h=x['h'], cap=x['cap']) for x in r['imgs']]) for r in s['rows']]) for s in secs]), ensure_ascii=False).replace('<', '\\u003c')
html = TPL.read_text(encoding='utf-8')
TITLE = 'Luvielle · Krea 2 round 3'
html = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', html, count=1)
html = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Round 3 of a bot Bio art test in five Krea 2 styles: new villain designs, a glitchy USER stand-in, a cinematic story scene and 19 freely framed scenes, with a heart and a note on each.">', html, count=1)
html = re.sub(r'<h1>.*?</h1>', '<h1>Luvielle · <b>Krea 2 round 3</b></h1>', html, count=1)
html = re.sub(r'<ul>.*?</ul>', '<ul><li><b>Round 3</b>, your hearted styles in this order: Cyber graphic, Thick paint, Splash art, D16 poster, Favourite mix.</li><li><b>New Red designs</b>: darker, creepier, more broken.</li><li><b>USER stand-in</b>: glitchy static doll with USER text.</li><li><b>Scene 14</b> cinematic, with the new lore (Red absorbs her core).</li><li><b>Scenes framed freely</b>: she is only in the ones she belongs in.</li><li>Heart what you like, add a note, tap Done to fold a row. Low-res drafts.</li></ul>', html, count=1, flags=re.S)
html = html.replace('/*DATA*/', data)
(T / 'index.html').write_text(html, encoding='utf-8')
if '--no-picker' not in sys.argv:
    sections, items = [], []
    for s in secs:
        sections.append(dict(key=s['id'], label=s['name'], shape='portrait' if s['id'] in ('red', 'user') else 'landscape', note=s['note'], groups=[r['label'] for r in s['rows']]))
        for r in s['rows']:
            for x in r['imgs']:
                items.append(dict(id=f"{s['id']}-{x['id']}", section=s['id'], src=x['src'], label=r['label'], caption=x['cap'], tags={'group': r['label']}, nsfw=x['nsfw']))
    m = dict(bot='luvielle', name='Luvielle', emoji='🩷', round='krea2-r03', title='Krea 2 round 3', sub='New Red designs, USER stand-in, cinematic scene 14, scenes framed freely', thread=THREAD, sections=sections, items=items)
    p = SRC / '_page' / 'picker_manifest_luvielle_krea2_r03.json'; p.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')
    subprocess.run([sys.executable, r'D:\Claude Code\LuvBytes\LuvBytes Song Studio\desk_app\picker.py', 'add-round', str(p)], env=dict(os.environ, PYTHONUTF8='1'), check=True)
print(len(cache), 'pictures,', len(packs), 'packs,', round(sum((T / n).stat().st_size for n in ['index.html'] + packs) / 1e6, 1), 'MB')
