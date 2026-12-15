"""Lumi film look, round r02 (2026-12-16, Viki 00:09 her time): "even more characters, make their designs cool, remember the rules to make
shots more cinematic, and colour-wise fit one colour, a dominant colour that shows most, like red on Lumi".
12 characters, each OWNS one dominant colour that floods light, sky and haze; everything else near-monochrome black/grey/white (Lumi = red).
4 ideas x 2 seeds = 96 low-res takes. Cinematic recipe: one camera idea each, huge scale vs small figure, texture as a physical place, film words.
Cool designs = striking outfits per scene where the canon block has no fixed outfit (outfit variety rule); canon faces/features word for word.
No names in prompts. No POV / over-shoulder / hand-only shots. Prompt = CINE(colour) + framing + ': ' + scene + '. ' + FILM + SUFFIX"""
import re
from shots_r01 import MILKY, LH, LL, FILM, SUFFIX, LORAS

CINE = ('Cinematic anime film still, a widescreen movie frame with deep perspective, dramatic lighting, volumetric light beams through haze, '
        'strong rim light, rich deep shadows, crisp coloured lineart and cel shading. Colour script: ONE dominant colour, {c}, floods the light, '
        'the sky and the haze and owns the whole frame; everything else is near-monochrome black, grey and white; skin tones stay natural. Grainy film texture. ')

# Looks = face/hair/eyes/skin/body/species features ONLY (outfits come from each scene). From memory/canon notes; the PC may swap in the exact
# Krea or PNG-Info wording (same features, plain words, every tag kept, no names, no clothes).
MIYUKI = ('an adult woman with long white hair in a high ponytail, red eyes behind red-framed glasses, pale skin, round white ferret ears '
          'and a long fluffy white ferret tail, a slender figure')
EVSIN = ('a tall adult woman with short tousled black hair, glowing amber eyes, light skin, large curved black horns and a black demon tail')
EVSIN_OUTFIT = 'wearing a cropped black leather jacket, black leather pants with belts and buckles and black gloves'
HUJING = ('an adult woman with very long golden blonde hair, glowing gold eyes, golden fox ears with black tips, nine glowing golden fox tails, tan skin')
NYX = 'an adult woman with long straight black hair and blunt bangs, glowing violet eyes, pale skin, small black tattoos'
# FILL on the PC (look only, no clothes, no names): r01 blocks minus clothing; Evelyn Cruel Love from her live/revival art PNG Info
# (bots\Evelyn (revival)\art\gen_r0*.py); Seren = locked look L05 (fast-lane\bots\light-years\SHEET.md / PICKS_looks-r01.md);
# Inku = her locked look block (bots\Inku art scripts, Draw Your Catgirlfriend).
MYLENE = '<<FILL Mylene look only (white hair with dark brown streaks, two lip studs, ear piercings, no nose ring)>>'
LUPA = '<<FILL Lupa human look only>>'
WOLF = '<<FILL Lupa werewolf look only>>'
HUE = '<<FILL Hue look only (no horns/ears/wings, crack marks under eyes, flame marks on shoulders)>>'
EVGREEN = '<<FILL Evelyn Cruel Love look only>>'
SEREN = '<<FILL Seren look only (L05 honey blonde bob)>>'
INKU = '<<FILL Inku look only (catgirl)>>'

COL = {
 'M': 'milk white with a pale gold glow',   'Y': 'deep wine red',        'L': 'cold moonlight blue',     'H': 'hot magenta',
 'P': 'soft pastel pink',                   'R': 'cherry red',           'E': 'ember orange',            'G': 'radiant gold',
 'V': 'emerald green',                      'S': 'electric cyan',        'N': 'deep violet',             'K': 'ink black on paper white',
}
WHO = {'M': 'Milky', 'Y': 'Mylene', 'L': 'Lupa', 'H': 'Hue', 'P': 'Luvielle', 'R': 'Miyuki', 'E': 'Evelyn (Sin Collector)', 'G': 'Hujing',
       'V': 'Evelyn (Cruel Love)', 'S': 'Seren', 'N': 'Nyx', 'K': 'Inku'}

SHOTS = [
# Milky · milk white
('M1', 'porcelain throne', 'Extreme wide shot, horizon very low, one small figure against enormous scale',
 'MILKY seated on a towering throne built from stacked white porcelain teacups and saucers rising like a cathedral spire, an endless void of drifting milk-white mist, pale gold light falling from above'),
('M2', 'milk rain', 'Low angle wide shot, rain streaking the frame',
 'MILKY standing in a flooded white marble cafe hall whose ceiling has cracked open, pale milky rain falling in sheets, gold chandeliers swinging, her black alloy tendrils spread behind her like a fan'),
('M3', 'snow-blind', 'Extreme close up, white snow drifting across the lens',
 'the face of MILKY in a blizzard where everything is white, her crimson eye and the crimson fracture the only other colour, golden antlers dusted with snow'),
('M4', 'the long table', "God's-eye view straight down from high above",
 'MILKY sitting alone at the head of an impossibly long white banquet table set for a hundred empty chairs, white cloth, pale gold candle flames in a long line'),
# Mylene · wine red
('Y1', 'velvet bar', 'Wide shot, deep one-point perspective down a long room',
 'MYLENE wearing a long black satin slip dress with a wine-red velvet coat draped over her shoulders, walking down the middle of an empty velvet-walled speakeasy after closing, wine-red lamps glowing, rows of glasses glittering'),
('Y2', 'neon window', 'Extreme close up through a rain-beaded window',
 'MYLENE in a black turtleneck behind the glass, wine-red neon from a bar sign washing the raindrops, a slow knowing half smile, eyes on the camera'),
('Y3', 'rose house', "God's-eye view straight down",
 'MYLENE in a long black leather coat standing in the middle of a night greenhouse packed with thousands of dark wine-red roses, a narrow stone path, glass roof frames casting a grid of shadows'),
('Y4', 'one spotlight', 'Wide shot from the back of a smoky club',
 'MYLENE in a floor-length black sequin gown singing at a vintage microphone on a small stage, one wine-red spotlight cone through the smoke, silhouettes of people at little candlelit tables in the foreground'),
# Lupa · moonlight blue
('L1', 'frozen lake', 'Extreme wide shot, horizon very low, a huge moon',
 'WOLF standing alone in the middle of a vast frozen lake at night, glowing blue cracks running under the ice, black mountains around, the moon enormous behind it'),
('L2', 'blue hour roof', 'Low angle medium shot, wind',
 'LUPA in a long dark field coat over a black turtleneck standing on a city rooftop at blue hour, the silver bullet pendant swinging at her collar, the city lights below'),
('L3', 'night train', 'Dutch angle low shot, motion blur, sparks',
 'WOLF crouched on the roof of a speeding night train in a long blue-lit tunnel, fur whipping back in the wind, the pale yellow eye glowing, sparks flying off the rails'),
('L4', 'salt flat', "God's-eye view straight down from very high",
 'LUPA in a worn denim jacket and jeans lying on the hood of an old pickup truck parked alone in an endless salt flat at blue dusk, one headlight on, long shadow across the white ground'),
# Hue · hot magenta
('H1', 'magenta glass', 'Extreme wide shot down a colossal nave, tiny figure',
 'HUE standing on the altar steps of a vast dark cathedral whose towering stained glass windows glow hot magenta, wearing a long black leather commander coat, a folding scythe planted beside her'),
('H2', 'alley rain', 'Low angle wide shot, coat flaring, rain',
 'HUE walking out of a narrow alley in heavy rain with twin ivory-grip pistols drawn, black leather commander coat flaring, magenta neon crosses on the walls, steam rising from the street'),
('H3', 'she opens her eyes', 'Extreme close up, pitch black background',
 'the face of HUE as she opens her eyes for the first time, mesmerizing white and pink eyes, the crack-like marks under them glowing, magenta light flaring off her lashes'),
('H4', 'vault zero', "God's-eye view straight down a deep round shaft",
 'HUE standing tiny at the bottom of a cylindrical vault on a huge sealed round door covered in glowing magenta seal runes, heavy chains hanging down the walls'),
# Luvielle · pastel pink
('P1', 'pink snow', 'Low wide shot down an empty street at night',
 'LH walking down the empty main street of a small pastel pink town under falling pink snow, paper lanterns strung overhead, warm windows, her footprints behind her'),
('P2', 'the doll ceiling', 'Wide shot, slow and eerie, lantern light',
 'LH standing in the middle of her workshop holding up a lantern, dozens of unfinished soft dolls hanging from the ceiling on pink ribbons all around her, gently turning'),
('P3', 'crystal cliff', 'Extreme wide shot, horizon low',
 'LL standing on a cliff of pink crystal above an endless sea of grey static, the glowing pink holographic wings spread wide, pink light pouring off the crystal'),
('P4', 'ribbon storm', 'Extreme close up, petals and ribbons crossing the lens',
 'the face of LH with the large pink ribbon bow, a small soft smile, pink petals and loose ribbons swirling around her in a pink backlight'),
# Miyuki · cherry red
('R1', 'server corridor', 'Wide shot, deep one-point perspective',
 'MIYUKI in an oversized black hoodie and shorts walking down an endless server room corridor bathed in cherry red status lights, a laptop under her arm, cables hanging overhead'),
('R2', 'code in the lens', 'Extreme close up, very shallow depth of field',
 'the face of MIYUKI, red code scrolling reflected in the lenses of her red-framed glasses, her red eyes sharp and focused behind them'),
('R3', 'red umbrella', "God's-eye view straight down on a crowded crossing in the rain",
 'MIYUKI under a single cherry red umbrella crossing a huge city scramble crossing in the rain, hundreds of people with black umbrellas around her, the white stripes wet and shining'),
('R4', 'red dock', 'Wide low shot across still water',
 'MIYUKI in a white summer dress sitting at the end of a long wooden dock over a still lake at a cherry red sunset, knees pulled up, her fluffy tail curled beside her'),
# Evelyn (Sin Collector) · ember orange
('E1', 'collection night', 'Low angle wide shot, wind and sparks',
 'EVSIN, ' + EVSIN_OUTFIT + ', standing on a rooftop ledge above a city glowing ember orange at night, a heavy chain wrapped around one gloved fist, sparks drifting up'),
('E2', 'the ledger', 'Close up, light from below',
 'EVSIN, ' + EVSIN_OUTFIT + ', reading from an open black ledger whose pages glow ember orange, the glow lighting her face from below, horns in silhouette'),
('E3', '3 a.m. diner', 'Wide shot from outside the window',
 'EVSIN in a black leather jacket sitting alone in a booth of an empty roadside diner at 3 a.m., an ember orange neon sign buzzing in the window, steam rising from a coffee cup, a waitress far behind the counter'),
('E4', 'the gates', 'Extreme wide shot, horizon very low',
 'EVSIN in a long black coat walking alone toward colossal iron gates glowing ember orange from within, across a field of grey ash under an orange sky, ash falling like snow'),
# Hujing · radiant gold
('G1', 'thousand gates', 'Wide shot, deep one-point perspective down a tunnel',
 'HUJING in a white robe with gold embroidery walking through an endless tunnel of golden torii gates at sunrise, gold light beams between the posts, her nine glowing tails trailing behind her'),
('G2', 'lantern lake', "God's-eye view straight down",
 'HUJING standing on a small arched bridge over a dark lake as hundreds of golden sky lanterns rise around her, crowds of people on the shore holding more lanterns'),
('G3', 'fox eyes', 'Extreme close up, dark background',
 'the face of HUJING, glowing gold eyes looking straight into the lens, golden fox ears with black tips, gold petals drifting past'),
('G4', 'above the clouds', 'Extreme wide shot, horizon low, sunrise',
 'HUJING in a white shrine robe standing at a cliffside shrine above an endless golden sea of clouds at dawn, her nine tails fanned out glowing behind her'),
# Evelyn (Cruel Love) · emerald green
('V1', 'glass tower', 'Low angle wide shot',
 'EVGREEN in a sharp black tailored suit standing at a floor-to-ceiling window of a dark penthouse at night, the whole city below glowing emerald green'),
('V2', 'cold smile', 'Extreme close up, emerald rim light',
 'the face of EVGREEN with a cold, small, beautiful smile, emerald light catching the edge of her face, everything else in shadow'),
('V3', 'sea glass storm', 'Wide shot, low over wet sand',
 'EVGREEN in a long black trench coat walking along a stormy beach at dusk, emerald green waves breaking, wet sea glass glittering in the sand'),
('V4', 'the board', "God's-eye view straight down",
 'EVGREEN in a black suit standing on a giant marble chessboard floor in a dark emerald-lit hall, black chess pieces taller than her all around'),
# Seren · electric cyan
('S1', 'the anomaly', 'Extreme wide shot, one tiny figure in space',
 'SEREN in a white flight suit floating on a tether outside a small old starship at the edge of a colossal electric cyan wormhole swirling in black space'),
('S2', 'cryopod', 'Close up through frosted glass',
 'SEREN asleep inside a cryopod seen through its frosted glass window, cyan light inside the pod, frost patterns on the glass, eyes closed, calm'),
('S3', 'the bridge', 'Low angle wide shot',
 'SEREN in a grey crew jumpsuit standing at a huge curved window on a starship bridge facing an electric cyan nebula, crew members silhouetted at glowing stations'),
('S4', 'cargo bay', "God's-eye view straight down",
 'SEREN in a grey crew jumpsuit lying on her back on the floor of an empty cargo bay marked with cyan guide lights, arms spread, the bay door open to the stars'),
# Nyx · deep violet
('N1', 'violet rain', 'Wide shot, rain, giant screens',
 'NYX in a long black coat standing on an empty rooftop in violet rain at night, huge holographic billboards flickering on the towers around her'),
('N2', 'screen nest', 'Medium wide shot, the room lit only by screens',
 'NYX in an oversized black hoodie sitting cross-legged on the floor of a dark room surrounded by dozens of floating violet monitors showing the city'),
('N3', 'ghost eyes', 'Extreme close up, very shallow depth of field',
 'the face of NYX, blunt bangs over glowing violet eyes, tiny lines of violet text reflected across her irises'),
('N4', 'last train', 'Wide shot down the length of a subway car',
 'NYX in a black bodysuit under an open black jacket standing alone in the last subway car at night holding a strap, violet light strips, city lights streaking past the windows'),
# Inku · ink black
('K1', 'the inkwell', 'Extreme wide shot, one tiny figure, enormous scale',
 'INKU in a cat-ear hoodie sitting on the rim of a colossal glass inkwell, a black ink sea far below, a giant pen nib leaning against the glass'),
('K2', 'paper storm', 'Low angle wide shot, pages flying past the lens',
 'INKU in an oversized shirt standing in a whirlwind of torn sketchbook pages, black ink splatters frozen in the air around her'),
('K3', 'half drawn', 'Extreme close up',
 'the face of INKU, one half fully inked and coloured, the other half still loose pencil sketch lines, looking straight into the lens'),
('K4', 'the desk', "God's-eye view straight down",
 'INKU curled up asleep on a giant drawing desk among huge pens, erasers and an open sketchbook, a desk lamp throwing a hard white circle of light'),
]

BLOCKS = dict(MILKY=MILKY, LH=LH, LL=LL, MYLENE=MYLENE, LUPA=LUPA, WOLF=WOLF, HUE=HUE, MIYUKI=MIYUKI, EVSIN=EVSIN, HUJING=HUJING,
              EVGREEN=EVGREEN, SEREN=SEREN, NYX=NYX, INKU=INKU)


def prompt(s):
    scene = re.sub(r'\b(' + '|'.join(BLOCKS) + r')\b', lambda m: BLOCKS[m.group(1)], s[3])
    assert '<<FILL' not in scene, f'{s[0]}: canon block not filled'
    return CINE.format(c=COL[s[0][0]]) + s[2] + ': ' + scene + '. ' + FILM + SUFFIX


def build():
    return [dict(id=s[0], who=WHO[s[0][0]], colour=COL[s[0][0]], name=s[1], takes=[(f'a{r + 1}', r, prompt(s)) for r in range(2)]) for s in SHOTS]


if __name__ == '__main__':
    b = build(); print(len(b), 'ideas', sum(len(x['takes']) for x in b), 'takes'); print(b[20]['takes'][0][2])
