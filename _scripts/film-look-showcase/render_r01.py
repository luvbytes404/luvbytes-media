"""Lumi film look on other characters, r01: render 25 ideas x 2 takes (Krea 2 + Splash bold, 1024x576), build the ♥ page, add the Desk Picker round.
Lives in Song Studio\\film-look-showcase next to shots_r01.py. usage: python render_r01.py count | render | page | picker
Queues politely: waits until COMFY_STATUS.txt says free AND the ComfyUI queue is empty, marks busy while running, frees it after."""
import sys, json, time, datetime, os, subprocess, urllib.request
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, r'D:\Claude Code\LuvBytes\LuvBytes Bot Workshop\tools\krea2-test\r2')
from shots_r01 import build, LORAS
STATUS = Path(r'D:\Claude Code\LuvBytes\LuvBytes Bot Workshop\bots\Milky vs Mimi\fight-anim\COMFY_STATUS.txt')
OUT = HERE / 'r01'; PAGE = HERE / 'page_r01'
THREAD = 'cmsg_0161yJvtsJHYbMh2YGN8hkcBNJfq1qkfmQ5YnaWouY2VPs'
now = lambda: datetime.datetime.now().strftime('%H:%M')


def comfy_idle():
    try:
        q = json.load(urllib.request.urlopen('http://127.0.0.1:8188/queue', timeout=10))
        return not q.get('queue_running') and not q.get('queue_pending')
    except Exception as e:
        print(now(), 'ComfyUI not reachable:', str(e)[:120], flush=True); return False


def count():
    b = build(); print(len(b), 'ideas', sum(len(s['takes']) for s in b), 'takes; done', len(list(OUT.glob('*.png'))) if OUT.exists() else 0)


def render(wait=True):
    import comfy
    while wait:
        st = STATUS.read_text(encoding='utf-8').strip()
        if st.lower().startswith('free') and comfy_idle(): break
        print(now(), 'GPU busy, waiting:', st[:120], flush=True); time.sleep(120)
    t0 = time.time(); OUT.mkdir(exist_ok=True); n = 0
    STATUS.write_text(f'busy (film-look showcase r01, 50 boards, ~4 min from {now()}; queue behind it)\n', encoding='utf-8')
    try:
        for r in (0, 1):
            for i, s in enumerate(build()):
                for tid, rr, text in s['takes']:
                    if rr != r: continue
                    f = OUT / f"f{s['id']}_{tid}.png"
                    if f.exists(): continue
                    g = comfy.graph(text, (1024, 576), 5300000 + i * 10 + rr, LORAS)
                    g['o']['inputs']['filename_prefix'] = 'film_look/tmp'
                    try: comfy.run(g, f); n += 1
                    except Exception as e: print('ERR', f.name, str(e)[:300], flush=True)
            print(f'pass {r + 1} done, {round(time.time() - t0)} s', flush=True)
    finally:
        STATUS.write_text(f'free (film-look showcase r01 stopped {now()})\n', encoding='utf-8')
    print('DONE', n, 'new pictures in', round(time.time() - t0), 's', flush=True)


def withheld():
    p = HERE / 'withheld_r01.json'   # {"fM1_a1": "reason", ...}: kept on disk, shown nowhere, listed in the report
    return json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}


def page():
    from PIL import Image
    img = PAGE / 'img'; img.mkdir(parents=True, exist_ok=True); S = []; W = withheld()
    for s in build():
        ims = []
        for tid, r, text in s['takes']:
            fid = f"f{s['id']}_{tid}"; src = OUT / f'{fid}.png'
            if not src.exists() or fid in W: continue
            dst = img / f'{fid}.jpg'
            if not dst.exists(): Image.open(src).convert('RGB').resize((1024, 576), Image.LANCZOS).save(dst, 'JPEG', quality=78)
            ims.append(dict(id=fid, take=tid))
        S.append(dict(n=s['id'], name=s['name'], line=f"{s['who']} · {s['name']}", imgs=ims))
    html = (HERE / 'page_template.html').read_text(encoding='utf-8').replace('/*DATA*/', json.dumps(S, ensure_ascii=False))
    (PAGE / 'index.html').write_text(html, encoding='utf-8')
    print('page', len(list(img.glob('*.jpg'))), 'pictures ->', PAGE, '| withheld', W)


def picker():
    secs, items, seen, W = [], [], [], withheld()
    for s in build():
        key = s['who'].split(' ')[0].lower()
        if key not in seen:
            seen.append(key); secs.append(dict(key=key, label=s['who'], shape='landscape', want=2, note='Heart the film looks you like', groups=[]))
        for tid, r, text in s['takes']:
            fid = f"f{s['id']}_{tid}"; src = OUT / f'{fid}.png'
            if not src.exists() or fid in W: continue
            items.append(dict(id=fid, section=key, src=str(src), label=f"{s['id']} {s['name']} · take {tid}", caption=f"{s['who']} · {s['name']}",
                              tags={'group': f"{s['id']} {s['name']}"}, nsfw=False, rating='sfw'))
    m = dict(bot='film-look', name='Lumi film look · other characters', emoji='🎞️', thread=THREAD, round='r01',
             title='Round 1: 5 characters x 5 ideas x 2 takes', sub='Lumi film look (Splash bold), low-res', sections=secs, items=items)
    p = HERE / 'picker_manifest_r01.json'; p.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding='utf-8')
    subprocess.run([sys.executable, r'D:\Claude Code\LuvBytes\LuvBytes Song Studio\desk_app\picker.py', 'add-round', str(p)], env=dict(os.environ, PYTHONUTF8='1'), check=True)
    print('picker', len(items))


if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'render': render('--now' not in sys.argv)
    else: {'count': count, 'page': page, 'picker': picker}[a]()
