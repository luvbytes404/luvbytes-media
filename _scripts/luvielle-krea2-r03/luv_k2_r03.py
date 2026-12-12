"""Luvielle Krea 2 r03 (Viki 2026-12-12 23:35): new lore (weak reforming Red ABSORBS Pink's core, turns it red), 5 darker/creepier/more
broken Red designs, cinematic s14 (Red's spikes through her), scenes framed freely (Luvielle only where she belongs, POV only s15),
glitchy static USER placeholder. Same 5 hearted styles as r02. Imports shared parts from luv_k2_r02.py (same folder).
usage: python -I luv_k2_r03.py [--count] [--styles cyber,paint]   Out: Workshop\\bots\\Luvielle\\art\\krea2-r03\\<style>\\<key>.png + meta.json"""
import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from luv_k2_r02 import WS, L, STY, CLOTHED, W16, SQ, LH, LL, RED, MI9, LIL, HUD, HISS, TOWN, POV, HL, BAN, wait_idle
OUT = WS / 'bots' / 'Luvielle' / 'art' / 'krea2-r03'
TALL = (832, 1216)
UF = ('a faceless featureless humanoid figure made entirely of flickering black and white TV static and glitching pixels, RGB colour-split edges, '
      'horizontal glitch lines slicing through it, a small swirling orange, red, white and pink light in its chest, glitchy pink text reading USER floating beside it')
REDB = ('an adult woman in her late twenties wearing only a skin-tight glossy black celestial bodysuit like a dark starry void covered in jagged glowing red cracks, '
        'no glasses, no coat, no wings, nothing on her head')
RD = {  # key: (title, look)
 'rA': ('Hollowed out', 'a gaunt skeletal ' + REDB + ', sunken cheeks, hollow black eyes with tiny red pinpoint pupils, cracked grey skin like dry porcelain, '
        'tangled shoulder-length brown hair drifting as if underwater, her suit torn open in places showing an empty starry void inside her body, red light bleeding from the cracks'),
 'rB': ('Shattered glass', REDB + ', her body like a shattered black glass statue held together by red light, chunks missing from her shoulder, cheek and side with only a red glowing void inside, '
        'sharp black shards floating around her, one red eye burning brighter than the other, messy brown hair, sharp fangs'),
 'rC': ('Still reforming', REDB + ', only half reformed: her chest and face solid, one arm and her legs still knitting together out of red static, smoke and glitching pixels, '
        'thin red wireframe lines tracing where her limbs should be, jagged red crystal spikes growing out of her shoulders and spine, sharp fangs, exhausted furious eyes, messy brown hair'),
 'rD': ('The wrong smile', REDB + ', her head tilted too far, a too-wide fanged smile, wide black eyes with pinpoint red pupils, tears of glowing red light running down, '
        'very long thin fingers ending in sharp red crystal claws, messy brown hair over half her face, perfectly still, deeply unsettling'),
 'rE': ('Stolen core', REDB + ', a stolen core in her chest glowing red with the last flecks of pink light inside being swallowed by red, pink cracks on her suit turning red as they spread, '
        'red energy rising off her like smoke, messy brown hair lifting, stronger but more broken, a triumphant snarl with tears running down'),
}
UD = {  # the {user} placeholder doll
 'u1': ('Static silhouette', UF + ', standing in a dark workshop under one warm lamp, slightly flickering out of existence at the edges'),
 'u2': ('Wireframe + snow', 'a humanoid figure drawn as a glowing white wireframe outline filled with grey TV static snow, parts of its body missing in square pixel blocks, '
        'a pink loading bar floating over its head and glitchy pink text reading USER, standing in a dark workshop'),
 'u3': ('Static doll', 'a blank faceless porcelain mannequin doll sitting on a workbench, its face a square of flickering black and white TV static, hairline cracks leaking pixel static, '
        'a pink paper name tag on its chest reading USER, a swirling orange, red, white and pink glow inside the cracks, warm desk lamp'),
 'u4': ('Placeholder nametag', 'a faceless grey silhouette shaped like a default profile picture placeholder come to life, its edges dissolving into glitch pixels and static, '
        'a pink game-style nametag reading USER over its head, a cursor blinking beside it, dark pink-lit void'),
}
S14 = {
 's14a': ('Spikes through her', 'Cinematic low-angle wide shot: ' + RED + ', face twisted with rage and grief, jagged glowing red crystal spikes bursting from her outstretched arm and piercing straight through the chest of '
          + LL + ', the spikes erupting out of her back in a spray of pink light and shattered pink glass, her body arched, tears flying, rose petals and pink sparks frozen in the air, rose garden at night, dramatic red and pink rim light, motion blur, depth of field'),
 's14b': ('Absorbing her light', 'Cinematic close side shot: ' + RED + ', her cracked black hand buried in the glowing chest of ' + LL + ', streams of pink light pulled out of her core and drawn up the red arm, '
          'the pink light turning red as it flows in, the red cracks blazing brighter, the pink woman going grey and limp, calm and crying, rose garden at night'),
 's14c': ('A fan of spikes', 'Extremely wide cinematic shot of a rose garden at night under a cracking sky: a dark figure with glowing red cracks in the centre, a huge fan of long jagged red crystal spikes '
          'growing out of her back and piercing through a pink glowing woman held above the ground, pink light exploding outward, petals swirling, tiny figures, epic scale'),
 's14d': ('She walks away', RED + ', walking away through a broken garden gate holding a glowing core that is now red with a few dying pink flickers, red light crawling up her arm, '
          'behind her ' + LL + ' lying grey among crushed roses, her wings faded to nothing, night, cold red light, cinematic'),
}
SC = {  # framed freely: Luvielle only where she belongs, POV only for s15 (Viki loved it)
 's01': ('Luvi', 'Over-the-shoulder shot from behind ' + LH + ', at her sunny cluttered workbench, a tiny brass mechanical bird taking flight from her hand toward a bright futuristic city in the window, joyful warm light'),
 's02': ('Gifts', 'A bright plaza seen from above, a cheering crowd of adults receiving glowing pink healing machines, pink drones lifting into a clear blue sky, confetti, no single person in focus'),
 's03': ('The wrong hands', 'No people: cute pink machines repainted black and red, huge walker robots marching in rows through a dark burning city, searchlights, a giant screen with a red warning symbol, rubble, ominous low angle'),
 's04': ('The day it broke', 'No people: a ruined city at dusk under a blank white sky, smoking broken towers, a torn pink ribbon caught on twisted metal fluttering in the foreground, ash falling'),
 's05': ('Static', 'A dark ruined workshop, a long table set with plates for many empty chairs, candle stubs, scrawled words on the walls: FAILURE, MONSTER, ALL YOUR FAULT, far away at the end of the table ' + LH + ', small, hunched and alone, crying'),
 's06': ('One good day', 'Seen from high above: one little repaired lamp glowing warm on the floor of a vast dark ruin, ' + LH + ', curled up asleep beside it, exhausted but peaceful'),
 's07': ('A little project', 'A workshop at night, ' + UF + ', lying on a table under a warm desk lamp, ' + LH + ' leaning over it with gentle hands and a soft loving teary smile'),
 's08': ('Two helpers', 'A cluttered workshop, ' + MI9 + ', sweeping with a tiny shy smile, and ' + LIL + ', waving a paint roller and laughing, a blurred woman in a white lab coat laughing in the background'),
 's09': ('The one who stayed', 'Sunrise over a half rebuilt city with cranes and pink lights, three small figures sitting on a rooftop edge seen from behind, two android women and a woman with a big pink bow, adults waving from the street below'),
 's10': ('The ripple', 'Seen from far below: ' + LL + ', tiny against an enormous night sky splitting open with lines of code and golden strings, rising above her glowing city, awe and fear'),
 's11': ('What the others do', 'Night by a window seat, ' + UF + ', curled up asleep on the cushions, ' + LL + ', sitting on the floor beside it in shadow, pressing a glowing pink cable to her own chest, wincing in pain with tears'),
 's12': ('Company', 'A dusk rose garden, wide shot, ' + LL + ', and ' + RED + ', sitting at opposite ends of a long bench, warm pink light on one side, cold red light on the other, a huge empty gap between them'),
 's13': ('Mirror', RED + ', alone in red darkness, pressed against a window, staring at the warm pink glow inside, her reflection in the glass smiling softly while she snarls with tears of envy'),
 's15': ('Torn away', POV + HL + ', one cracked hand stretched out desperately after ' + UF + ', falling away through a crack of light between worlds, golden strings pulling it away, tears flying, panic'),
 's16': ('Smaller every morning', 'Aerial view of ' + TOWN + ' on a floating island, its edges dissolving into ' + HISS + ', ' + LIL + ', tiny on a rooftop drawing a shrinking map'),
 's17': ('The stage', 'No main character: a cozy pastel street like a stage set, smiling adult townsfolk with faint seams and wires at their necks waving from doorways, everything too perfect, a thin grey static seam across the sky'),
 's18': ('Who they became', 'Seen from behind: ' + MI9 + ', and ' + LIL + ', stepping through a glowing crack into a neon world, the porcelain one holding up a cracked glowing ring, red chaos and loops in the sky'),
 's19': ('The trail home', 'Two exhausted android women, flickering and falling apart, leading ' + UF + ', by the hand along a red glowing trail through starry space toward a tiny pink garden gate'),
 's20': ('Go be loved', 'Seen from far away: one last little room floating in ' + HISS + ', a woman with glowing pink cracks silhouetted in its window, a tiny purified glowing ring floating out toward a distant warm light'),
}


def jobs():  # (section id, section name, row label, key, title, red, prompt, size)
    J = []
    for k, (t, look) in RD.items():
        J.append(('red', 'New Red designs', t, k + '_p', t + ' · portrait', 1, look + ', waist-up portrait in red-lit darkness, staring at the viewer', TALL))
        J.append(('red', 'New Red designs', t, k + '_f', t + ' · full body', 1, look + ', full body standing in a dead rose garden at night, staring at the viewer', TALL))
    for k, (t, p) in UD.items(): J.append(('user', 'USER placeholder', t, k, t, 0, p, TALL))
    for k, (t, p) in S14.items(): J.append(('s14', 'Scene 14 The core (cinematic, spoiler)', t, k, t, 1, p, W16))
    for k, (t, p) in SC.items(): J.append(('scenes', 'Scenes, framed freely', f'{k[1:]} {t}', k, f'{k[1:]} {t}', int(k in ('s12', 's13', 's18', 's19')), p, W16))
    return J


def main():
    a = sys.argv
    styles = a[a.index('--styles') + 1].split(',') if '--styles' in a else list(STY)
    J = jobs()
    for j in J:
        m = BAN.search(j[6])
        if m: raise SystemExit(f'banned word {m.group(0)!r} in {j[3]}')
    print(len(J), 'shots x', len(styles), 'styles =', len(J) * len(styles), 'renders', flush=True)
    if '--count' in a: return
    import comfy as C
    t = time.time(); n = 0
    for st in styles:
        label, loras, prefix = STY[st]
        out = OUT / st; out.mkdir(parents=True, exist_ok=True)
        mp = out / 'meta.json'; meta = json.loads(mp.read_text(encoding='utf-8')) if mp.exists() else {}
        for sid, sname, row, k, title, red, text, size in J:
            f = out / f'{k}.png'
            prompt = prefix.replace('{acc}', 'blood red' if red else 'hot pink') + ' ' + text + '.' + CLOTHED
            seed = 83000 + sum(map(ord, k))
            meta[k] = dict(sec=sid, secname=sname, row=row, key=k, title=title, style=st, label=label, seed=seed, size=size,
                           loras=[(L[x], w) for x, w in loras], prompt=prompt, nsfw=False)
            if f.exists(): continue
            if n % 25 == 0: wait_idle()
            try:
                C.run(C.graph(prompt, size, seed, [(L[x], w) for x, w in loras]), f); n += 1
            except Exception as e:
                print('ERR', st, k, str(e)[:300], flush=True)
            if n % 20 == 0:
                print(n, round(time.time() - t), 's', st, k, flush=True)
                mp.write_text(json.dumps(meta, ensure_ascii=False, indent=0), encoding='utf-8')
        mp.write_text(json.dumps(meta, ensure_ascii=False, indent=0), encoding='utf-8')
        print('style done', st, n, round(time.time() - t), 's', flush=True)
    print('DONE', n, 'new', round(time.time() - t), 's', flush=True)


if __name__ == '__main__':
    main()
