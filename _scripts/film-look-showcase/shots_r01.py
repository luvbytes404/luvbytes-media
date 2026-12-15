"""Lumi film look on other characters, style showcase r01 (2026-12-15, Opus thread "Put Lumi's film look on other characters").
Viki 2026-12-15 23:59 her time: "take the style art we did for Lumi and do it for a couple of different other characters and such".
Same look as the Lumi animatic / Wren r01: CINE + Splash bold (Krea2\\r15\\bluearch .8), 1024x576, cinematic recipe
(one camera idea per take, huge scale vs one small figure, texture as a physical place, film words, ONE colour contrast per character).
5 characters x 5 ideas x 2 seeds = 50 low-res takes. No names in prompts. No POV / over-shoulder / hand-only shots.
Prompt = CINE(palette) + framing + ': ' + scene + '. ' + FILM + SUFFIX
Looks: MILKY = hsr-cards r01 'milky' nl (fight DIRECTOR_v1 stage-1 block); LH/LL = Luvielle luv_k2_r02.py word for word.
HUE, LUPA, WOLF, MYLENE = filled on the PC word for word from their Krea canon blocks (see FILL notes below)."""
import re

CINE = ('Cinematic anime film still, a widescreen movie frame with deep perspective, dramatic lighting, volumetric light beams through dust, '
        'strong rim light, rich deep shadows, crisp coloured lineart and cel shading, a limited palette of {pal}, grainy film texture. ')
FILM = 'Anamorphic widescreen, volumetric haze, shallow depth of field, film grain.'
SUFFIX = ' Every person is a grown adult with an adult face and adult body proportions. All clothing is opaque and fully covering.'
LORAS = [('Krea2\\r15\\bluearch.safetensors', 0.8)]   # Splash bold, the Lumi film look

# ── canon looks ──
MILKY = ('a very tall curvy adult woman, long fluffy white-silver hair breaking into red pixels at the ends, black sclera, right eye crimson with a slit pupil, '
         'left eye luminous white, small fangs, a crimson glass-like fracture over the left side of her face, golden antlers, a broken flickering red halo above her head, '
         'starlight wings, black and white maid dress with red glitch tears at the hem, black alloy tendrils with white plating rising behind her')
FACE = 'a mature soft face, very long straight black hair worn loose, a large pink ribbon bow on her head, warm brown eyes with a thin glowing pink ring around each iris'
LH = 'an adult woman in her mid twenties with ' + FACE + ', pale skin, a curvy figure, wearing an oversized white lab coat with rolled sleeves over a pink top, a pink ribbon tied around one wrist'
LL = ('an adult woman in her late twenties with ' + FACE + ', pale skin on her face, wearing a glossy black bodysuit like a starry night sky with glowing pink cracks, '
      'a glowing pink core in the centre of her chest, gold bands on her wrists, torn white ribbons on her sleeves, a curvy figure, '
      'glowing pink holographic wings made of light floating behind her, not attached to her back')
# FILL on the PC, word for word, from the Krea 2 look text used in Workshop\tools\krea2-test\r3 (bold styles r01, Hue + Lupa; RESULTS_bold_r01.md)
# or the newest Krea canon block for that character. Keep these canon points: Hue = tall, white+pink hair, leather commander jacket, black/white/pink,
# thin crack-like lines under both eyes + tribal flame marks on shoulders in white+pink, eyes usually CLOSED, NO horns/animal ears/wings/feathers,
# NO floating eyes or maws. Lupa (human, 28) = near-blind grey left eye, pale yellow right eye, white wolf arm, collar with a silver bullet pendant,
# silver burn scars, wedding ring on her finger. WOLF = Lupa's werewolf form, 8'6", same eyes/collar/bullet.
# Mylene = white hair with DARK BROWN streaks (never black), two lip STUDS (never rings), ear piercings, NO nose ring, warm brown eyes.
# If the PC block breaks one of these points, fix only those words and say so in the report.
HUE = '<<FILL Hue Krea look block>>'
LUPA = '<<FILL Lupa human Krea look block>>'
WOLF = '<<FILL Lupa werewolf Krea look block>>'
MYLENE = '<<FILL Mylene Krea look block; if it names no clothes add: , wearing a fitted black turtleneck dress under a long dark wool coat>>'

PAL = {
 'M': 'bone white, ink black, antique gold and one blood red accent',
 'Y': 'warm amber lamplight, deep plum, smoky black and one cold cyan neon accent',
 'L': 'moonlit silver blue, ink black, cold white and one pale amber yellow accent',
 'H': 'white, black, slate grey and one hot pink accent',
 'P': 'soft pastel pink, cream, warm lantern gold and one cold static-blue accent',
}
WHO = {'M': 'Milky', 'Y': 'Mylene', 'L': 'Lupa', 'H': 'Hue', 'P': 'Luvielle (Pink)'}

# (id, name, framing, scene)
SHOTS = [
# ── Milky: the God Eater ──
('M1', 'the god eater', 'Extreme wide establishing shot, horizon very low, one tiny figure against enormous scale',
 'MILKY standing alone on the rim of a colossal shattered red halo half sunk into an endless desert of bone-white sand, the broken ring towering hundreds of metres above her, dust streaming off its edge, a black sky with one pale moon'),
('M2', 'tea in the ruins', 'Wide low angle shot, golden light beams falling through a missing roof',
 'MILKY sitting on a single ornate chair in the middle of a vast roofless marble cathedral, holding up a cracked white porcelain teacup spilling glowing red light instead of tea, drifting ash, broken statues in the haze'),
('M3', 'red eye', 'Extreme close up in profile, creepy and calm, background melting into darkness',
 'the face of MILKY, black sclera and the crimson slit-pupil eye catching a sliver of red halo light, the crimson glass-like fracture over her face, golden antlers soft out of focus, a tiny smile showing small fangs'),
('M4', 'lily field', "God's-eye view straight down from high above",
 'MILKY lying on her back on an endless field of white lilies, her white-silver hair fanned out wide with red pixel ends, the broken red halo hovering over her, petals drifting in the wind'),
('M5', 'mirror sea', 'Wide shot, camera low over black water, rain streaking the frame',
 'MILKY walking across a still black mirror sea in the rain, her reflection below glowing red, black alloy tendrils trailing behind her like a long train, lightning far away on the horizon'),
# ── Mylene: last call ──
('Y1', 'last call', 'Wide interior shot, deep perspective down a long bar',
 'MYLENE alone behind the long wooden bar of an empty late-night bar after closing, chairs stacked on the tables, polishing a glass under one warm pendant lamp, rain on the big front windows with cyan neon bleeding through'),
('Y2', 'through the glass', 'Close up from the street through a rain-streaked window',
 'MYLENE inside a warm amber-lit bar seen through the rainy glass, a soft knowing smile, cyan neon reflections running down the window over her face'),
('Y3', 'city roof', 'Extreme wide from behind and below, a small figure against a huge night city',
 'MYLENE sitting on the edge of a rooftop beside an old water tower above a sprawling rain-soaked neon city at night, wind lifting her hair and coat, plum clouds lit from below'),
('Y4', 'crosswalk', 'High overhead shot looking straight down',
 'MYLENE walking alone across an empty city crosswalk at night in the rain under a big black umbrella, the white stripes glowing, long amber and cyan reflections on the wet asphalt'),
('Y5', 'back door', 'Low angle medium shot, steam drifting through the light',
 'MYLENE leaning in the open back door of her bar in a narrow brick alley at dawn, holding two steaming mugs, steam rising from a street grate, warm light spilling out behind her'),
# ── Lupa: human and werewolf ──
('L1', 'the howl', 'Extreme wide shot, horizon low, a colossal full moon filling half the sky',
 'WOLF standing on a jagged cliff edge howling up at the moon, tiny against it, a sea of fog and black pine forest far below, silver light on the fur edges'),
('L2', 'two eyes', 'Extreme close up, moonlight and rain, creepy and still',
 'the face of LUPA, the near-blind grey left eye and the pale yellow right eye staring straight into the lens, silver burn scars on her skin, rain running down her cheek, the silver bullet pendant glinting at her throat'),
('L3', 'old town alley', 'Low angle wide shot, one streetlamp, rain',
 'WOLF towering in a narrow cobblestone alley of an old stone town at night, hunched under the eaves, steam breath in the cold air, the pale yellow eye glowing, rain bouncing off the cobbles'),
('L4', 'morning after', 'Wide shot down an endless empty road, long shadows',
 'LUPA walking alone down an empty country highway at dawn after the full moon, mist on the fields, the white wolf arm catching the first light, the moon still pale in the sky behind her'),
('L5', 'tracks in the snow', "God's-eye view straight down from very high",
 'WOLF as a tiny dark figure running across a vast moonlit snowfield, a long curving trail of paw prints behind it, a ring of black pine trees around the field'),
# ── Hue: HALLOW ──
('H1', 'the aisle', 'Extreme wide shot down the aisle, tiny figure, huge scale',
 'HUE walking down the aisle of a colossal ruined gothic cathedral, a folding scythe resting on her shoulder, white light beams through a shattered rose window, pink petals and ash drifting in the beams'),
('H2', 'eyes closed', 'Extreme close up, candle light, calm and creepy',
 'the face of HUE with her eyes closed, the thin crack-like marks under her eyes glowing faint pink, white and pink hair drifting, a calm unreadable expression, candle flames soft in the dark behind her'),
('H3', 'pink moon field', 'Extreme wide shot, horizon very low',
 'HUE standing in a vast field of dark grass at night under a huge pink moon, her leather commander jacket whipping in the wind, twin ivory-grip pistols at her hips, the grass glowing pink at the tips'),
('H4', 'gargoyle', 'Low angle wide shot from the street far below, rain',
 'HUE sitting on a stone gargoyle at the edge of a gothic rooftop above a rainy city at night, a folding scythe across her knees, distant searchlights cutting through the rain'),
('H5', 'the seal', "God's-eye view straight down",
 'HUE standing alone at the centre of a huge seal circle drawn in glowing pink lines on a black stone floor, a ring of candles around it, her long shadow stretching across the symbols'),
# ── Luvielle (Pink): the pink town ──
('P1', 'the pink town', 'Extreme wide establishing shot, horizon low',
 'a lone small pastel pink town on a hill, floating in an endless sea of grey static noise, warm windows glowing, LH standing tiny on the hilltop holding a lantern, the static rolling like slow waves'),
('P2', 'the workbench', 'Medium shot, warm lantern light, deep shadows',
 'LH at her cluttered workbench at night, sewing a small soft fabric heart, spools of pink ribbon and sketches everywhere, rows of unfinished soft dolls watching from the shelves behind her'),
('P3', 'lantern eye', 'Extreme close up of one eye, very shallow depth of field',
 'the eye of LH with the thin glowing pink ring around the iris, the lantern flame reflected in it, one tear on her lower lashes'),
('P4', 'ribbon street', 'Low angle wide shot down a narrow street at dawn',
 'LH standing in the doorway of her workshop, pink ribbons strung across the street like bunting fluttering in the wind, grey static creeping in at the far edge of the sky'),
('P5', 'above the town', 'Wide shot from below, night sky splitting',
 'LL floating high above the pastel pink town at night, the glowing pink holographic wings spread wide, lantern-lit windows far below, the sky cracking open into static behind her'),
]

BLOCKS = dict(MILKY=MILKY, LH=LH, LL=LL, HUE=HUE, LUPA=LUPA, WOLF=WOLF, MYLENE=MYLENE)


def prompt(s):
    scene = re.sub(r'\b(' + '|'.join(BLOCKS) + r')\b', lambda m: BLOCKS[m.group(1)], s[3])
    assert '<<FILL' not in scene, f'{s[0]}: canon block not filled'
    return CINE.format(pal=PAL[s[0][0]]) + s[2] + ': ' + scene + '. ' + FILM + SUFFIX


def build():
    """list of dicts: id, who, name, takes=[(take id, seed idx, prompt)] x 2"""
    return [dict(id=s[0], who=WHO[s[0][0]], name=s[1], takes=[(f'a{r + 1}', r, prompt(s)) for r in range(2)]) for s in SHOTS]


if __name__ == '__main__':
    b = build(); print(len(b), 'ideas', sum(len(x['takes']) for x in b), 'takes'); print(b[0]['takes'][0][2])
