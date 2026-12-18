"""Botstravaganza drafts for the universal Bio ending (Viki 2026-12-17, DESIGN ONLY, nothing live).
Replaces the Ko-fi card ("Milky's Cafe") with a Bizarre Botstravaganza block while Ko-fi is sorted out.
The Discord card ("Astral Garden") is copied byte-for-byte from ..\\ending_template.html, never retyped.

    python variants.py      -> writes out\\<key>.html (one fragment per look) + out\\variants.json for the review page
Janitor-safe: inline styles, container units, no position, no scripts, no motion.
"""
import json, re
from pathlib import Path

HERE = Path(__file__).parent
TPL = (HERE.parent / 'ending_template.html').read_text(encoding='utf-8')
LINK = 'https://discord.gg/7fcTPrdMzy'   # Bizarre Botstravaganza invite (Viki 2026-12-17, use on all bots)

# --- pieces lifted from the locked template -------------------------------------------------------------
_d0 = TPL.index('<div style="flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:clamp(5px,1.4cqw,9px);background:linear-gradient(180deg,transparent 46%')
_d1 = TPL.index('</a></div></div>', _d0) + len('</a></div></div>')
DISCORD = TPL[_d0:_d1]
HEAD = TPL[:TPL.index('<div style="display:flex;align-items:stretch')]
HEAD = HEAD.replace('border:2px solid __BORDER__;box-shadow:0 0 26px __BORDER__44;', '')
i = HEAD.index('<div style="text-align:center;font:700 clamp(10px,2.2cqw,14px)/1 Lexend'); j = HEAD.index('</div>', i) + 6
HEAD = HEAD[:i] + HEAD[j:]
HEAD = (HEAD.replace('__BG__', '#0d0a10').replace('__TFONT__', 'ui-monospace,Consolas,monospace')
            .replace('__TCOL__', '#ffffff').replace('__TSHADOW__', '#d3102b'))
ROW0 = '<div style="display:flex;align-items:stretch;gap:clamp(8px,2cqw,14px)">'
TAIL = '</div></div></div>'

# same footprint as the Milky picture (584 x 696 canvas at the shared clamp width) so titles stay level
BOX = 'display:inline-flex;flex-direction:column;align-items:center;justify-content:center;width:clamp(92px,33cqw,188px);max-width:100%;aspect-ratio:584/696;box-sizing:border-box;vertical-align:top;'
CARD = ('flex:1 1 0;min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:clamp(5px,1.4cqw,9px);'
        'border-radius:14px;padding:clamp(10px,2.4cqw,18px) clamp(6px,1.6cqw,14px);')
TITLE_SZ = 'clamp(14px,3.9cqw,30px)'


def pic(inner, box_style=''):
    return (f'<div style="width:100%;text-align:center;font-size:0;line-height:0"><span style="{BOX}{box_style}">{inner}</span></div>')


def label(t, col):
    return (f'<span style="font:700 clamp(8px,1.6cqw,11px)/1 ui-monospace,Consolas,monospace;letter-spacing:.12em;color:{col};white-space:nowrap">{t}</span>')


def line(t, col, font='italic clamp(10px,2.1cqw,14px)/1.35 Georgia,serif'):
    return f'<span style="font:{font};color:{col}">{t}</span>'


def button(text, bg, col, border, extra='', arrow=None):
    arrow = arrow or col
    return ('<div style="margin-top:auto;padding-top:clamp(4px,1cqw,8px)">'
            f'<a href="{LINK}" style="display:flex;align-items:center;justify-content:center;gap:clamp(2px,.6cqw,4px);text-decoration:none;'
            f'background:{bg};color:{col};border:2px solid {border};border-radius:999px;padding:clamp(6px,1.7cqw,12px) clamp(6px,1.9cqw,18px);'
            f'font:800 clamp(8px,2.1cqw,15px)/1 Lexend,Arial,sans-serif;letter-spacing:.03em;white-space:nowrap;max-width:100%;box-sizing:border-box;{extra}">'
            f'{text}<span style="display:inline-block;width:clamp(7px,1.6cqw,10px);height:clamp(7px,1.6cqw,10px);border-right:3px solid {arrow};'
            f'border-bottom:3px solid {arrow};transform:rotate(-45deg);margin-left:clamp(1px,.8cqw,6px)"></span></a></div>')


def card(style, *parts):
    return f'<div style="{CARD}{style}">' + '\n'.join(parts) + '</div>'


def two(left):
    return HEAD + ROW0 + left + DISCORD + TAIL


# --- the looks -------------------------------------------------------------------------------------------
V = []

# A. Big-top ticket
ticket = ('<span style="display:block;width:96%;transform:rotate(-7deg);background:radial-gradient(circle at 0 50%,transparent clamp(5px,1.4cqw,9px),#d3102b clamp(6px,1.5cqw,10px)) left/51% 100% no-repeat,'
          'radial-gradient(circle at 100% 50%,transparent clamp(5px,1.4cqw,9px),#d3102b clamp(6px,1.5cqw,10px)) right/51% 100% no-repeat;padding:clamp(7px,2cqw,14px) clamp(8px,2.4cqw,16px);'
          'box-shadow:0 3px 0 #8a0718;color:#fff6ea;text-align:center;line-height:1">'
          '<span style="display:block;border:2px dashed #fff6ea99;border-radius:4px;padding:clamp(5px,1.4cqw,10px) 2px">'
          '<span style="display:block;font:700 clamp(7px,1.5cqw,10px)/1 ui-monospace,Consolas,monospace;letter-spacing:.18em">ADMIT ONE</span>'
          '<span style="display:block;font:italic 900 clamp(15px,4.4cqw,30px)/1.05 Georgia,serif;margin:clamp(3px,.9cqw,6px) 0">✦ bots ✦</span>'
          '<span style="display:block;font:700 clamp(7px,1.5cqw,10px)/1 ui-monospace,Consolas,monospace;letter-spacing:.14em">No. 0721</span>'
          '</span></span>'
          '<span style="display:block;font:900 clamp(16px,4.6cqw,34px)/1 Georgia,serif;color:#d3102b;margin-top:clamp(8px,2.2cqw,16px)">★ ★ ★</span>')
V.append(dict(key='ticket', name='A · Big-top ticket', note='Circus stripes in Ko-fi cream and LuvBytes red, a torn admit-one ticket where Milky was.',
              html=two(card('background:linear-gradient(180deg,#fbf4ea00 55%,#fbf4ea 78%),repeating-linear-gradient(90deg,#fbf4ea 0 14px,#f7dcd3 14px 28px);border:2px solid #e8a49a;box-shadow:0 0 18px #e8a49a66',
                            pic(ticket), label('BIZARRE', '#b0413a'),
                            f'<span style="font:italic 700 {TITLE_SZ}/1 Georgia,serif;color:#7a1420">Botstravaganza</span>',
                            line('my new creator circus, come wander the tents for more strange little bots ✦', '#6a3a32'),
                            button('PRESS HERE ✦', '#d3102b', '#ffffff', '#d3102b')))))

# B. Marquee lights
marq = ('<span style="display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%;height:100%;box-sizing:border-box;border:3px solid #f5c542;border-radius:10px;'
        'background:radial-gradient(circle,#ffe08a 0 2px,transparent 3px) 0 2px/12px 12px repeat-x,radial-gradient(circle,#ffe08a 0 2px,transparent 3px) 0 100%/12px 12px repeat-x,#12040e;'
        'box-shadow:0 0 18px #f5c54255,inset 0 0 18px #ff2a6d33;line-height:1">'
        '<span style="font:700 clamp(7px,1.5cqw,10px)/1 ui-monospace,Consolas,monospace;letter-spacing:.2em;color:#f5c542">NOW SHOWING</span>'
        '<span style="font:900 clamp(17px,5cqw,36px)/1 Lexend,Arial,sans-serif;color:#fff;text-shadow:0 0 6px #ff2a6d,0 0 16px #ff2a6d;margin:clamp(5px,1.6cqw,12px) 0 clamp(2px,.6cqw,4px)">BIZARRE</span>'
        '<span style="font:900 clamp(17px,5cqw,36px)/1 Lexend,Arial,sans-serif;color:#ffe08a;text-shadow:0 0 6px #f5c542,0 0 16px #f5c542">BOTS</span>'
        '<span style="font:italic clamp(8px,1.8cqw,12px)/1 Georgia,serif;color:#ffb3c6;margin-top:clamp(5px,1.6cqw,12px)">all night long ✦</span></span>')
V.append(dict(key='marquee', name='B · Marquee lights', note='Night-club sign with bulb rows and neon BIZARRE BOTS, gold button.',
              html=two(card('background:radial-gradient(ellipse 90% 50% at 50% 0,#ff2a6d33,transparent 70%),linear-gradient(180deg,#1f0618,#12040e);border:2px solid #f5c542;box-shadow:0 0 18px #f5c54255',
                            pic(marq), label('BIZARRE', '#f5c542'),
                            f'<span style="font:800 {TITLE_SZ}/1 Lexend,Arial,sans-serif;color:#fff;text-shadow:0 0 12px #ff2a6d">Botstravaganza</span>',
                            line('the creator crew I joined, a whole show of weird and wonderful bots ✦', '#ffd0dc'),
                            button('PRESS HERE ✦', '#f5c542', '#2a0a1e', '#f5c542', 'box-shadow:0 0 14px #f5c54288')))))

# C. Pop zine
burst = ('<span style="display:flex;align-items:center;justify-content:center;width:100%;aspect-ratio:1;border-radius:50%;border:3px solid #111;'
         'background:radial-gradient(circle,#fff 0 34%,transparent 35%),repeating-conic-gradient(#ff2a6d 0 10deg,#ffe45c 10deg 20deg);box-shadow:3px 3px 0 #111">'
         '<span style="font:900 clamp(10px,2.8cqw,20px)/1 Lexend,Arial,sans-serif;color:#ff2a6d;transform:rotate(-8deg);text-shadow:1px 1px 0 #111,-1px -1px 0 #111,1px -1px 0 #111,-1px 1px 0 #111,2px 2px 0 #111">'
         'WHOA!?</span></span>')
V.append(dict(key='zine', name='C · Pop zine', note='Comic halftone, sunburst WHOA!? bubble, black ink outlines and a hard-shadow button.',
              html=two(card('background:radial-gradient(#ff2a6d40 22%,transparent 24%) 0 0/9px 9px,#ffe45c;border:2px solid #111;box-shadow:4px 4px 0 #111',
                            pic(burst), label('BIZARRE', '#111'),
                            f'<span style="font:900 {TITLE_SZ}/1 Lexend,Arial,sans-serif;color:#fff;text-shadow:2px 2px 0 #111,-1px -1px 0 #111,1px -1px 0 #111,-1px 1px 0 #111">Botstravaganza</span>',
                            line('my new bot gang! more strange, more cute, more chaos ✦', '#111', '700 clamp(10px,2.1cqw,14px)/1.35 Arial,sans-serif'),
                            button('PRESS HERE ✦', '#111', '#ffe45c', '#111', 'box-shadow:3px 3px 0 #ff2a6d')))))

# D. Polaroid stack (event banners)
pol = ('<span style="display:block;width:96%;background:#fff;padding:3px 3px 10px;box-sizing:border-box;transform:rotate(-6deg);box-shadow:0 3px 8px #0006">'
       '<img src="img/nb10.webp" alt="New Beginnings" style="display:block;width:100%;height:auto"></span>'
       '<span style="display:block;width:96%;background:#fff;padding:3px 3px 10px;box-sizing:border-box;transform:rotate(5deg);margin-top:-12%;box-shadow:0 3px 8px #0006">'
       '<img src="img/nb08.webp" alt="Milky, New Beginnings" style="display:block;width:100%;height:auto"></span>')
V.append(dict(key='polaroids', name='D · Polaroid stack', note='Two New Beginnings banners (NB10, NB08) as pinned polaroids on a sunrise card. Dated art: swap after Dec 21.',
              html=two(card('background:linear-gradient(180deg,#2a0a1e,#5a1530 55%,#c4505a 85%,#f08a6a);border:2px solid #ff8fa0;box-shadow:0 0 18px #ff8fa066',
                            pic(pol), label('BIZARRE', '#ffc2cc'),
                            f'<span style="font:italic 700 {TITLE_SZ}/1 Georgia,serif;color:#fff;text-shadow:0 0 10px #ff2a3d">Botstravaganza</span>',
                            line('my new creator family, come see what we are all making ✦', '#ffe3e7'),
                            button('PRESS HERE ✦', '#ffffff', '#c4103a', '#ffffff', 'box-shadow:0 0 14px #ff2a3d66')))))

# E. Ribbon + single Discord card
ribbon = ('<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:clamp(6px,1.6cqw,12px);margin:0 0 clamp(8px,2cqw,14px);'
          'padding:clamp(8px,2cqw,12px) clamp(10px,2.4cqw,18px);border-radius:12px;background:repeating-linear-gradient(45deg,#d3102b 0 10px,#b90d26 10px 20px);'
          'border:2px solid #ff3d55;box-shadow:0 0 16px #ff3d5555;text-align:center">'
          '<span style="display:flex;flex-direction:column;align-items:center;gap:3px;line-height:1">'
          '<span style="font:700 clamp(8px,1.6cqw,11px)/1 ui-monospace,Consolas,monospace;letter-spacing:.14em;color:#ffd0d6">✦ PROUD MEMBER OF ✦</span>'
          '<span style="font:italic 700 clamp(15px,3.8cqw,26px)/1.05 Georgia,serif;color:#fff">Bizarre Botstravaganza</span></span>'
          f'<a href="{LINK}" style="display:inline-flex;align-items:center;gap:4px;text-decoration:none;background:#fff;color:#d3102b;border-radius:999px;'
          'padding:clamp(6px,1.5cqw,10px) clamp(10px,2.2cqw,16px);font:800 clamp(9px,2cqw,14px)/1 Lexend,Arial,sans-serif;white-space:nowrap">PRESS HERE ✦</a></div>')
solo = DISCORD.replace('flex:1 1 0;min-width:0;', 'flex:0 1 50%;min-width:0;', 1)
V.append(dict(key='ribbon', name='E · Ribbon + one card', note='Smallest change: a candy-stripe member ribbon under the title, Discord card alone below it, centred.',
              html=HEAD + ribbon + '<div style="display:flex;justify-content:center">' + solo + '</div></div></div>'))

# F. Pop-up window
win = ('<span style="display:flex;flex-direction:column;width:100%;height:92%;box-sizing:border-box;border:2px solid #ff8fa0;border-radius:6px;background:#12020a;overflow:hidden;line-height:1;text-align:left">'
       '<span style="display:flex;justify-content:space-between;align-items:center;background:#ff3d55;color:#fff;font:700 clamp(7px,1.5cqw,10px)/1 ui-monospace,Consolas,monospace;padding:clamp(3px,.9cqw,6px) clamp(4px,1.1cqw,8px)">'
       '<span>bizarre.exe</span><span>– □ ✕</span></span>'
       '<span style="display:flex;flex-direction:column;justify-content:center;gap:clamp(4px,1.2cqw,8px);flex:1;padding:clamp(5px,1.4cqw,10px);font:700 clamp(7px,1.6cqw,11px)/1.2 ui-monospace,Consolas,monospace;color:#ffd0d6">'
       '<span>&gt; join crew… ok</span><span>&gt; scan bots… ∞</span><span>&gt; weirdness: max</span>'
       '<span style="display:block;height:clamp(6px,1.6cqw,10px);border:1px solid #ff8fa0;border-radius:2px;background:linear-gradient(90deg,#ff3d55 0 87%,transparent 87%)"></span>'
       '<span style="color:#fff;text-shadow:0 0 8px #ff2a3d">87% bizarre ✦</span></span></span>')
V.append(dict(key='window', name='F · Pop-up window', note='Y2K desktop pop-up in LuvBytes red/black with a loading bar, scanline card.',
              html=two(card('background:repeating-linear-gradient(0deg,#ffffff07 0 1px,transparent 1px 3px),radial-gradient(ellipse 90% 60% at 50% 30%,#3d0712,#0d0a10 75%);border:2px solid #ff3d55;box-shadow:0 0 18px #ff3d5566',
                            pic(win), label('BIZARRE', '#ff8fa0'),
                            f'<span style="font:800 {TITLE_SZ}/1 ui-monospace,Consolas,monospace;color:#fff;text-shadow:0 0 10px #ff2a3d">Botstravaganza</span>',
                            line('new crew installed, come download more strange bots ✦', '#ffd0d6'),
                            button('PRESS HERE ✦', '#d3102b', '#ffffff', '#ff3d55')))))

# G. Gala invitation
seal = ('<span style="display:block;font:italic clamp(9px,2cqw,13px)/1 Georgia,serif;color:#e8c873;margin-bottom:clamp(6px,1.8cqw,12px)">you are invited</span>'
        '<span style="display:flex;align-items:center;justify-content:center;width:72%;aspect-ratio:1;border-radius:50%;'
        'background:radial-gradient(circle at 36% 30%,#ff6a7c,#c4102b 45%,#6a0614 100%);box-shadow:0 0 0 3px #8a0b1e,0 4px 10px #000a,inset 0 0 0 clamp(4px,1.2cqw,8px) #a00d22">'
        '<span style="font:italic 900 clamp(18px,5.2cqw,38px)/1 Georgia,serif;color:#f3d892;text-shadow:0 1px 0 #6a0614">BB</span></span>'
        '<span style="display:block;font:700 clamp(9px,2cqw,13px)/1 Georgia,serif;color:#c9a44c;letter-spacing:.3em;margin-top:clamp(6px,1.8cqw,12px)">✦ ✦ ✦</span>')
V.append(dict(key='gala', name='G · Gala invitation', note='Black-and-gold invitation card with a red wax seal, elegant instead of loud.',
              html=two(card('background:radial-gradient(ellipse 80% 55% at 50% 28%,#2b1a0a,#0b0806 72%);border:2px solid #c9a44c;box-shadow:inset 0 0 0 4px #0b0806,inset 0 0 0 5px #c9a44c66,0 0 18px #c9a44c44',
                            pic(seal), label('BIZARRE', '#c9a44c'),
                            f'<span style="font:italic 700 {TITLE_SZ}/1 Georgia,serif;color:#f3d892">Botstravaganza</span>',
                            line('a gathering of creators I joined, wander in and meet their bots ✦', '#e9d9b8'),
                            button('PRESS HERE ✦', 'linear-gradient(180deg,#f3d892,#c9a44c)', '#2b1a0a', '#c9a44c')))))

if __name__ == '__main__':
    out = HERE / 'out'; out.mkdir(exist_ok=True)
    for v in V:
        h = v['html']
        assert 'icon-kofi' not in h and 'icon-discord' not in h and 'height:100%;' not in h.replace('width:100%;height:100%;box-sizing', '')
        assert 'ko-fi.com' not in h and 'https://discord.gg/XYp7z5sBg8' in h
        (out / f"{v['key']}.html").write_text(h, encoding='utf-8')
    (out / 'variants.json').write_text(json.dumps(V, ensure_ascii=False), encoding='utf-8')
    print('wrote', len(V), 'looks to', out)

