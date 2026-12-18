"""The Nox r03 (2026-12-18), from Viki's notes on r02:
- every shot a DIFFERENT camera angle (r02 all looked like the same side three-quarter shot) and a different expression;
- signature weapons: Maria greatblade, Calista twin swords, Eva guns, Elysia scythe (+ black bodysuit, every shot);
- Maria less muscular than r02 (tall, strong, athletic, not bulky);
- Ophelia twisted and creepy: sewn-on parts, monstrous form splitting face and body with tentacles inside;
- powers: the Nox parasite = tentacles (hosts: Ivy, Lila, Ophelia, Calypso, Calista as the zealot); hemomancy / blood magic only for some
  (canon: Ophelia, "master hemomancer"; draft choice: Lucien, Calista). Refusers Maria and Eva: no powers, scars, no red.
Canon sources read 2026-12-18: The Nox\\Overview\\NOX_ALBUM_CAST_AND_LORE_2026-12-01.md, Maria + Ophelia personality sheets, Ivy/Lila bots.
Shot = (title, camera, expression, look, action + scene + light, 'P' portrait | 'W' wide)."""

CAM = {
 'low':    "Extreme low worm's-eye angle from the floor looking steeply up at {o}, towering over the camera",
 'high':   "High bird's-eye angle looking steeply down on {o} from above",
 'ots':    "Over-the-shoulder shot from directly behind {o}, {p} turns {h} head to look back at the viewer",
 'ecu':    "Extreme close-up of {h} face filling the whole frame, eyes locked on the viewer",
 'dutch':  "Dutch angle, the camera tilted hard, a tense medium shot",
 'front':  "Perfectly symmetrical straight-on front shot, centred, facing the camera head-on",
 'fore':   "Extreme foreshortened shot, {h} weapon thrust straight at the camera, huge in the foreground, {h} face sharp behind it",
 'wide':   "Wide cinematic establishing shot, {p} is small in a huge space",
 'rush':   "Dynamic action shot, {p} charges straight toward the camera, motion blur, debris flying past the lens",
 'pov':    "First-person point-of-view shot from the viewer lying on the floor, {p} stands over the camera looking down",
 'hands':  "Close-up of {h} hands gripping {h} weapon in the foreground, {h} face behind it",
 'frame':  "Shot framed through a dark foreground of rusted chains and iron bars, {p} is seen through the gap",
 'mirror': "{P} is seen as a reflection in a cracked antique mirror, the cracks splitting {h} face",
 'top':    "Top-down overhead shot from directly above",
 'up':     "Medium close-up from a slightly high angle, {p} tilts {h} chin up and stares up into the camera",
 'moon':   "Wide low-angle silhouette shot, a huge light source behind {o}, {h} outline edge-lit",
}
PRON = {'she': dict(p='she', P='She', h='her', o='her'), 'he': dict(p='he', P='He', h='his', o='him'), 'they': dict(p='they', P='They', h='their', o='them')}


def cam(k, pron):
    return CAM[k].format(**PRON[pron])


def S(pron, rows):
    return [(t, cam(c, pron), e, l, a, 'W' if c in ('wide', 'moon') else 'P') for (t, c, e, l, a) in rows]


R3 = {}

# ---------------- MARIA: refuser, no powers. Greatblade + guns + hidden skirt blades. Cold, never smiling.
MAID = 'A long-sleeved black maid dress reinforced with ballistic padding, a white apron, two bullet belts at her waist, holsters under the apron and combat boots'
GB = 'a massive black two-handed greatblade almost as tall as she is, its edge notched and scarred'
R3['maria'] = dict(pron='she', body='athletic',
 anchor='a very tall strong athletic adult woman in her forties with broad shoulders, toned lean arms (fit and strong, not bulky), a strong jaw and deep warm brown skin with many old pale scars across her face, neck, arms and knuckles, a black leather eyepatch strapped over her left eye with a thick scar running through it and one pale grey right eye, her black hair in a very short pixie cut that never covers the eyepatch',
 shots=S('she', [
 ('Greatblade from below', 'low', 'a cold unblinking stare down at the viewer', f'{MAID}, holding {GB} planted point-down before her', 'She stands at the top of a stone stair in a candlelit manor hall, violet moonlight behind her, dust in the air.'),
 ('Aftermath, seen from above', 'high', 'a weary, emotionless face, a cigarette between her lips', f'{MAID}, the apron spattered with dark blood, {GB} resting across her knees', 'She sits on the bottom step of a grand staircase among shattered glass and broken furniture, one candle still burning, cold blue night light.'),
 ('Guarding the door', 'ots', 'one pale grey eye narrowed in a warning glare', f'A sharply tailored black head-maid tailcoat with a bone-white collar and a long oxblood lining, {GB} slung across her back', 'She stands before the closed doors of the twins\' bedroom in a dark corridor, a single candle in a sconce.'),
 ('Scar portrait', 'ecu', 'a hard, flat, unreadable expression, her jaw clenched', 'A high white maid collar, a few drops of blood on her scarred cheek, smoke from a cigarette drifting across the frame', 'Warm candle light from one side, deep shadow on the eyepatch side.'),
 ('War maid, tilted', 'dutch', 'teeth bared in a silent battle snarl', f'Black plate armour worn over a maid dress with a white apron tied over the armour, {GB} raised in both hands', 'She braces in a burning manor hallway, fire and smoke, sparks swirling.'),
 ('Knight of the Nox', 'front', 'a calm, grim, utterly still face', f'Ornate black and oxblood knight armour with a tabard bearing a crescent moon crest, {GB} planted before her with both gloved hands on the pommel', 'She stands in the centre aisle of a gothic chapel, candles in rows either side, a round rose window behind her.'),
 ('Blade at your throat', 'fore', 'one pale grey eye cold and steady above the blade', f'{MAID}, aiming the point of {GB} straight at the viewer', 'Behind her a candlelit manor kitchen, a kettle steaming on the stove.'),
 ('Alone in the hall', 'wide', 'a distant cold stare', f'{MAID}, {GB} resting on her shoulder', 'A vast black marble entrance hall of a gothic manor at night, a huge candle chandelier, a sweeping staircase, violet moonlight through tall windows, she stands at the foot of the stairs, tiny in the frame.'),
 ('Charge', 'rush', 'a fierce roar, her eye blazing', f'A long black oilskin duster coat over the maid dress, {GB} swinging upward in a huge arc', 'She charges through a rainy graveyard at night, lightning, mud and rain flying.'),
 ('Standing over you', 'pov', 'contempt and a faint, dangerous calm', f'{MAID}, a revolver in one hand pointed down at the viewer, {GB} on her back', 'Behind her a dark manor ceiling and a candle chandelier, smoke curling from the gun barrel.'),
 ('Grip', 'hands', 'focused and unblinking', f'Scarred bare knuckles and black leather gloves wrapped around the long hilt of {GB}, maid cuffs at the wrists', 'Blood drips down the blade, warm forge light and drifting sparks.'),
 ('Behind the bars', 'frame', 'a cold, patient stare through the bars', f'{MAID}, {GB} held low in one hand, a ring of iron keys on her belt', 'She stands in a torchlit dungeon below the manor, red light seeping from the walls.'),
 ('Cracked mirror', 'mirror', 'a flat, tired look at her own reflection', 'An unbuttoned black maid dress collar, adjusting the strap of her eyepatch with one hand', 'A dim manor bathroom, one candle, steam on the glass.'),
 ('Cleaning the guns', 'top', 'quiet focus, a cigarette in her mouth', f'Her sleeves rolled up over scarred forearms, two pistols taken apart on a table in front of her, {GB} lying across the table', 'A dark wooden armoury table with brass bullets in rows and a cleaning kit, one lamp.'),
 ('Hidden blades', 'up', 'a rare thin smirk, cold eye on the viewer', 'A short black maid dress with a torn apron, hidden blades sliding out from under the skirt hem, a bullet belt worn like a rosary', 'A dusty manor parlour, warm lamp light and drifting dust.'),
 ('Against the moon', 'moon', 'face hidden in shadow except the glint of one pale grey eye', f'A long black coat flaring in the wind, {GB} on her shoulder', 'She stands on the manor roof between gargoyles, a huge full moon behind her, fog rolling below.'),
]))

# ---------------- IVY: host of Vesper (calm half). Shadow magic, rituals, shapeshifting, parasite tentacles. Theatrical, teasing.
TENT = 'glossy crimson-and-black parasite tentacles'
IVY = 'A tight black leather mini dress with long sleeves and a chest cutout, a spiked choker, thigh-high black lace stockings'
R3['ivy'] = dict(pron='she', body='curvy',
 anchor='a curvy adult woman in her twenties with pale skin and black lipstick, a sleek bob split cleanly in two colours, the left half jet black and the right half snow white, heterochromia with one pale grey eye and one glowing crimson eye with a slit pupil',
 shots=S('she', [
 ('Queen on the stairs', 'low', 'a theatrical, delighted smirk, chin raised', f'{IVY}, {TENT} curling out from behind her like a living cape', 'She descends a grand staircase at a gothic Halloween party, carved pumpkins and black candles on every step, warm orange glow.'),
 ('Ritual circle', 'high', 'arms flung wide, laughing up at the camera', f'A long hooded black ritual robe open over a black bodysuit, {TENT} spreading across the floor in a spiral', 'She stands in the centre of a glowing crimson ritual circle on black stone, candles around the edge.'),
 ('Come closer', 'ots', 'a teasing sideways look and a crooked smile', f'A strapless black velvet gown, {TENT} slipping out of the low back of the dress', 'A candlelit masquerade ballroom behind her, guests in masks blurred in gold light.'),
 ('Red core', 'ecu', 'a hungry, half-lidded stare, the crimson eye pulsing brighter', 'Black lipstick, a spiked choker, crimson veins spreading from the red eye across her cheek like lace', 'Cold violet light, red glow from the eye.'),
 ('Losing control', 'dutch', 'wide-eyed panic breaking through her smile', f'{IVY}, {TENT} bursting from her back and thrashing out of control', 'A party room wrecked around her, broken glasses and toppled candles, red emergency light.'),
 ('Hostess', 'front', 'a perfect, poised hostess smile', 'A black and crimson corset gown and an ornate feathered half mask held on a stick', 'She stands at the head of a long banquet table, candelabras either side, red wine in crystal goblets.'),
 ('Tentacle strike', 'fore', 'a sharp, gleeful grin', f'{IVY}, a single {TENT[:-1]} lunging straight at the camera, huge in the foreground', 'A foggy manor rooftop at night, red glow.'),
 ('Shadow house', 'wide', 'a calm, regal look', 'A long black gown that melts into living shadow at the hem', 'A vast dark gothic library where every shadow leans toward her, three storeys of shelves, one red lamp, she stands tiny in the middle.'),
 ('Shapeshift', 'rush', 'a wild, laughing snarl', f'{IVY}, her shadow behind her shaped like a huge clawed beast, {TENT} whipping forward', 'She leaps through a rain-soaked cobbled street at night, neon reflections in puddles.'),
 ('Looming', 'pov', 'a sweet, poisonous smile', f'{IVY}, {TENT} reaching down past the camera on both sides', 'A dark ceiling of black candles and cobwebs above her.'),
 ('Tarot hand', 'hands', 'a sly, knowing smirk', 'Black-painted nails and many silver rings holding a fanned tarot hand, one card showing a crimson eye', 'A round occult table with a glowing crystal ball, smoky purple light.'),
 ('Bound guest', 'frame', 'amused, tongue touching a fang', f'{IVY}, {TENT} wrapped around the bars between her and the viewer', 'A dungeon cell below the manor, torchlight and red mist.'),
 ('Two of her', 'mirror', 'a smug smile while her reflection snarls', 'A sheer-sleeved black dress, a wide pointed witch hat', 'A hall of antique mirrors, silver moonlight.'),
 ('Lounging', 'top', 'a lazy, bored pout', f'{IVY}, {TENT} coiled around her on the bed like pets', 'She lies on a black velvet bed scattered with black roses and tarot cards, candlelight.'),
 ('Dare', 'up', 'a dare in her eyes and a crooked grin', 'A black leather jacket over a band shirt, ripped fishnets, a crimson sigil drawn on her cheek', 'A smoky goth club, purple and red lasers.'),
 ('Crimson moon', 'moon', 'a cold, triumphant smile', f'A long black gown and a crown of red tendrils, {TENT} rising behind her like wings', 'She stands on a cliff above the manor, a giant crimson moon behind her.'),
]))

# ---------------- LILA: host of Riot (wild half). Shy, timid; Riot transformation = tentacles, red eye. Quiet bravery.
LIB = 'A soft oversized grey cardigan over a fitted dress, a long split ponytail, round reading glasses'
R3['lila'] = dict(pron='she', body='curvy',
 anchor='a tall soft curvy adult woman in her twenties with a mature adult face and fair skin, her long hair split cleanly in two colours, the left half jet black and the right half snow white, heterochromia with one soft grey eye and one glowing red eye with a slit pupil',
 shots=S('she', [
 ('Riot wakes', 'low', 'her red eye blazing, a wild grin that is not hers', f'{LIB}, the cardigan torn, {TENT} erupting from her back and arms', 'A ruined library aisle, books flying from the shelves, red light.'),
 ('Hiding in the stacks', 'high', 'shy and startled, looking up with a blush', f'{LIB}, hugging a pile of old books to her chest', 'She sits on the floor between tall library shelves, warm reading-lamp light and dust motes.'),
 ('Don\'t look', 'ots', 'nervous, pressing her fingers near the red eye', f'{LIB}, a single {TENT[:-1]} peeking out from under the cardigan hem', 'A quiet manor corridor at dusk, warm window light.'),
 ('Two eyes', 'ecu', 'tearful but determined', 'A few strands of black and white hair across her face, faint red veins creeping from the red eye', 'Soft grey rain light from a window on one side, red glow on the other.'),
 ('Holding Riot back', 'dutch', 'gritting her teeth, straining', f'Knight armour in pale grey with thick red yarn bound around the arms like restraints, {TENT} pulling against the yarn', 'A storm-lit stone hall, lightning through tall windows.'),
 ('Battle mage', 'front', 'quiet bravery, chin up', 'A long dark-blue battle-mage coat with silver buttons, a glowing open spellbook floating in front of her', 'She stands in the centre of a candlelit study, papers swirling around her.'),
 ('Riot reaches for you', 'fore', 'a feral, hungry grin, the red eye wide', f'{LIB}, a {TENT[:-1]} lunging straight at the camera', 'A dark library behind her, red mist.'),
 ('Small in the archive', 'wide', 'lost and alone', f'{LIB}, carrying a lantern', 'A vast underground archive of endless shelves below the manor, one lantern glowing, she stands tiny in the middle.'),
 ('Running', 'rush', 'frightened, breathless', f'{LIB}, {TENT} lashing out behind her', 'She runs toward the camera down a stone corridor, red light chasing her, papers flying.'),
 ('Over you', 'pov', 'a shy, worried, apologetic look', f'{LIB}, reaching a hand down to help the viewer up', 'A cosy reading nook ceiling with fairy lights above her.'),
 ('Ink mage hands', 'hands', 'focused, biting her lip', 'Ink-stained fingers holding a quill that drips glowing red ink, a cardigan cuff', 'An old desk with open books and a candle.'),
 ('Locked in', 'frame', 'pleading, frightened eyes', f'{LIB}, a mummy-wrap bandage costume over it, {TENT} pressing against the bars', 'A cage room below the manor, cold torchlight.'),
 ('Riot in the mirror', 'mirror', 'scared, while her reflection grins with the red eye blazing', LIB, 'A dark bedroom mirror, one candle.'),
 ('Asleep on books', 'top', 'peacefully asleep, mouth slightly open', f'{LIB}, {TENT} curled protectively around her like a blanket', 'She lies on a library floor among open books and a toppled teacup, warm lamp light.'),
 ('Brave face', 'up', 'shy, blushing, a small hopeful smile', 'A Halloween mummy-wrap costume over a black top, holding a bowl of candy', 'A gothic townhouse porch at night, carved pumpkins, orange glow.'),
 ('Full Riot', 'moon', 'head thrown back in a wild roar', f'{LIB} in tatters, {TENT} spreading huge behind her', 'On a hill graveyard, a giant red moon behind her.'),
]))

# ---------------- OPHELIA: master hemomancer, fleshcrafter, parasite-touched undying, sealed below. Sewn parts; split monster form.
SEWN = 'crude black stitches holding mismatched patches of skin together across her face, neck and arms, one arm sewn on at the shoulder with thick thread'
SPLIT = 'her face split open down the middle into two peeled halves, rows of teeth and writhing crimson tentacles pouring out from inside'
BODYSPLIT = 'her torso split open along a stitched seam with a nest of glistening crimson tentacles writhing inside'
ROBE = 'Decayed ceremonial crimson robes held together with flesh-thread, bone jewellery and broken iron chains hanging from her wrists'
R3['ophelia'] = dict(pron='she', body='curvy',
 anchor=f'a tall curvy ageless adult woman who looks in her late twenties with pale cracked skin pulsing with faint crimson light, extremely long tangled white hair streaked with dried blood, pale grey eyes with swirling red pupils, glowing red runes scrawled across her skin, long black claws and {SEWN}',
 shots=S('she', [
 ('Rising from the seal', 'low', 'a silent, wide-mouthed giggle', f'{ROBE}, {BODYSPLIT}', 'She rises out of a cracked iron seal in a crypt floor, red light blasting up through the cracks.'),
 ('Puppet on the floor', 'high', 'a blank, doll-like stare, head tilted too far', f'{ROBE}, her limbs bent at wrong angles like a broken puppet', 'She lies in a red rune circle on black stone, chains everywhere, faint red mist.'),
 ('Lullaby', 'ots', 'a soft, tender, motherly smile that is deeply wrong', f'{ROBE}, cradling a stitched doll', 'She hums at the end of a dark crypt corridor scratched with hundreds of hearts, candlelight.'),
 ('The split face', 'ecu', 'shrieking madness', SPLIT, 'Red glow from inside her face, black background, flecks of blood.'),
 ('Fleshcrafter', 'dutch', 'giggling, delighted, head cocked', f'{ROBE}, a blood-soaked apron over the robes, needle and black thread in her claws', 'She leans over an operating slab in a fleshcrafting workshop under the manor, jars of organs, sewn creatures on hooks, red lamp light.'),
 ('Blood throne', 'front', 'serene, regal, unblinking', f'{ROBE}, a crown of hardened blood crystals, liquid blood floating around her in slow arcs', 'She sits on a throne of fused bone and flesh in a cavern, red roots over the pillars.'),
 ('Hemomancy', 'fore', 'a manic wide grin', f'{ROBE}, her clawed hand thrust at the camera as streams of blood harden into crimson crystal spears flying toward the viewer', 'A collapsed underground cathedral behind her.'),
 ('Sealed below', 'wide', 'a tiny smile in the dark', f'{ROBE}, rune chains running from her wrists to the walls', 'A vast sealed crypt far below the manor, huge iron seal doors covered in red runes, she sits tiny in the centre.'),
 ('Unfolding', 'rush', 'a shrieking laugh', f'{SPLIT}, {BODYSPLIT}, extra stitched limbs unfolding from her back', 'She lunges at the camera through a fleshy dungeon tunnel, blood spraying.'),
 ('Standing over you', 'pov', 'a whispering, crooning smile, one finger to her lips', f'{ROBE}, tentacles hanging down from a split in her stitched neck', 'A ceiling of chains and dripping red flesh above her.'),
 ('Needle and thread', 'hands', 'humming, eyes half closed', 'Long black claws pulling black thread through a stitched patch of skin on her own forearm, bone rings', 'Candle glow on a stone table.'),
 ('Through the chains', 'frame', 'peeking with one swirling red eye, grinning', f'{ROBE}, {SEWN}', 'She waits behind a wall of hanging chains in a red-lit dungeon.'),
 ('Reflection', 'mirror', 'a sweet smile, while the reflection shows her face split open with tentacles inside', ROBE, 'A dusty mirror in a sealed crypt, candlelight.'),
 ('Bride of the parasite', 'top', 'eyes closed, peaceful, smiling', f'A rotted crimson wedding gown and veil, {BODYSPLIT}, tentacles spreading out across the floor around her like a train', 'She lies on a black stone altar in a ruined chapel overgrown with pulsing red roots.'),
 ('Hearts on the wall', 'up', 'a childish, sing-song pout', f'{ROBE}, blood on her claws', 'A crypt wall behind her scratched with hearts in blood, candlelight.'),
 ('True form', 'moon', 'a silent scream', f'A towering monstrous form: {SPLIT}, {BODYSPLIT}, long stitched limbs and tentacles spreading huge', 'She rises above the burning manor, a blood-red moon behind her.'),
]))

# ---------------- LUCIEN: patriarch, Ophelia's younger brother, "architect of the bloodline's rot", always posturing. Hemomancy (draft).
SUIT = 'A tailored black three-piece suit, a crimson cravat, a black cane with a silver crescent-moon head'
R3['lucien'] = dict(pron='he', body='male',
 anchor='a tall broad-shouldered adult man in his fifties with dark brown skin, a neatly trimmed black beard streaked with grey and thin gold-rimmed glasses over pale grey eyes, glowing red runes on his chest under the shirt collar',
 shots=S('he', [
 ('Patriarch', 'low', 'a smug, superior look down his nose', f'{SUIT}', 'He stands at the top of the grand staircase, crimson banners with a black moon crest behind him.'),
 ('At the head of the table', 'high', 'a fake, warm host smile', f'{SUIT}', 'He sits at the head of a long banquet table set for forty, candelabras, red wine.'),
 ('Watching the twins', 'ots', 'cold, calculating', 'A long black coat over the suit, gloved hands folded on the cane', 'He looks down from a balcony at a party below, warm gold light.'),
 ('Glasses glint', 'ecu', 'a thin, cruel smile, candle glint on the glasses', 'Gold-rimmed glasses, grey-streaked beard, crimson cravat', 'Warm candle light, deep shadow.'),
 ('Blood ledger', 'dutch', 'irritated, scowling', f'{SUIT}, blood rising from a crystal goblet in a thin floating ribbon at his command', 'A dark study with a map of the bloodline, books and a fireplace.'),
 ('Iron crown', 'front', 'stern, posturing, chin raised', 'A decaying black and gold royal robe, a crown of black iron and thorns', 'He sits on a black throne at the top of many steps, red runes glowing on the pillars.'),
 ('Cane sword', 'fore', 'a contemptuous sneer', 'A tailored black suit, a thin blade drawn from his cane and aimed at the camera', 'A candlelit hall behind him.'),
 ('Architect', 'wide', 'proud and satisfied', f'{SUIT}', 'A huge underground chamber where crimson parasite roots grow over pillars, he stands tiny on a stone bridge looking at his work.'),
 ('Blood whip', 'rush', 'furious, shouting', f'{SUIT}, the jacket flaring, a whip of liquid blood lashing from his hand', 'He strides toward the camera through a burning corridor.'),
 ('Judgement', 'pov', 'cold disappointment', f'{SUIT}, the cane tip pressed down toward the viewer', 'A chandelier and dark ceiling above him.'),
 ('Signet ring', 'hands', 'calm and pleased', 'Dark hands in black gloves, a black and gold ring with a crimson slit-eye stone, a drop of blood floating above it', 'A dark wooden desk, candlelight.'),
 ('Through the cell bars', 'frame', 'a smug smile', f'{SUIT}', 'He stands outside a dungeon cell, holding a lantern, red light.'),
 ('Pretender', 'mirror', 'admiring himself, while the reflection looks afraid', f'{SUIT}, straightening his cravat', 'A gilded manor mirror, candlelight.'),
 ('Chess', 'top', 'thoughtful, calculating', f'{SUIT}', 'He sits at a chess board of black and blood-red pieces on a map table, one lamp.'),
 ('Afraid of his sister', 'up', 'a flicker of real fear behind the glasses', f'{SUIT}, sweat on his brow', 'A crypt stair behind him, red light leaking from below.'),
 ('High priest', 'moon', 'arms raised in triumph', 'Long black and crimson priest robes', 'He stands on a cliff altar, a blood moon behind him, a red blood storm swirling overhead.'),
]))

# ---------------- CALISTA: parasite zealot, charming, ambitious, hates Ophelia. Twin swords (Viki). Hemomancy + tentacles (draft).
TWIN = 'a pair of long slender twin swords'
BLOODTWIN = 'a pair of twin swords forged from hardened crimson blood'
R3['calista'] = dict(pron='she', body='curvy',
 anchor='a curvy adult woman in her late twenties with pale skin and long straight black hair that always covers one of her eyes, one visible pale grey eye and full red lips',
 shots=S('she', [
 ('Crusader', 'low', 'a zealous, radiant smile', f'Ornate crimson plate armour with gold filigree, a white tabard with a black moon crest, a red halo behind her head, {TWIN} crossed before her', 'She stands on a cathedral altar step, crimson banners, gold candlelight.'),
 ('Kneeling in prayer', 'high', 'eyes closed in ecstatic prayer', f'Flowing crimson ritual robes, {TWIN} laid on the floor in an X before her', 'A red rune circle in a dark cathedral, candles in a ring.'),
 ('Charming glance', 'ots', 'a charming, flirtatious smile over her shoulder', f'A backless crimson gown, {TWIN} sheathed crossed on her back', 'A glittering ballroom behind her, gold chandeliers.'),
 ('One eye', 'ecu', 'cold hatred in the one visible eye', 'Black hair across half her face, red lips, a single drop of blood on her lip', 'Hard red light, black background.'),
 ('Whirlwind', 'dutch', 'a fierce, joyful grin', f'A black and crimson assassin bodysuit with a short cape, spinning {TWIN} in a blur', 'A rain-soaked manor courtyard at night, rain flying off the blades.'),
 ('Saint of the parasite', 'front', 'serene, smiling, perfectly still', f'White and crimson priestess robes, glossy crimson parasite tentacles rising behind her like a halo, {BLOODTWIN} held point-down', 'A cathedral nave lined with candles.'),
 ('Blades at you', 'fore', 'a hungry smile', f'Crimson inquisitor coat, both of {TWIN} thrust toward the camera', 'A torchlit dungeon behind her.'),
 ('Lone zealot', 'wide', 'proud, defiant', f'Crimson robes, {TWIN}', 'A vast ruined cathedral open to a stormy sky, she stands tiny on the altar.'),
 ('Blood dance', 'rush', 'a wild ecstatic laugh', f'A crimson fencing jacket and black trousers, {BLOODTWIN} trailing arcs of blood', 'She charges through a burning hall, embers and blood droplets in the air.'),
 ('Over you', 'pov', 'a sweet, pitying smile', f'Crimson ritual robes, both of {TWIN} crossed at the viewer\'s throat', 'A cathedral ceiling and red stained glass above her.'),
 ('Forging the blades', 'hands', 'intense focus', 'Pale hands with red nails, blood running from a cut palm and hardening into a crimson sword blade', 'Candlelit altar, red runes.'),
 ('Behind the grille', 'frame', 'a whispering, scheming smile', 'Black nun-like veil and crimson robes', 'Seen through the iron grille of a confessional, candlelight.'),
 ('Hatred in the glass', 'mirror', 'a smile, while the reflection shows pure hatred', f'A crimson gown, {TWIN} at her hips', 'A candlelit dressing room mirror.'),
 ('Fallen enemies', 'top', 'calm, satisfied', f'Crimson armour, {TWIN} planted in the stone either side of her', 'She stands in the centre of a ring of broken rune stones and scattered black feathers.'),
 ('Ambition', 'up', 'a coy, ambitious smirk', 'A crimson high-collared dress, a crown of thorns in her hand', 'A throne room behind her, empty throne.'),
 ('Red halo', 'moon', 'arms spread, ecstatic', f'Crimson robes flaring, {TWIN} raised overhead, a glowing red halo', 'She stands on a hill graveyard, a giant blood moon behind her.'),
]))

# ---------------- CALYPSO: they, distant relative, "noise", whispers to Ophelia. Parasite mark on back -> tentacles. Scalpels, syringes.
COAT = 'A bloody white lab coat over a black shirt, many leather straps and buckles, scalpels in the pockets'
R3['calypso'] = dict(pron='they', body='androgynous',
 anchor='a slender androgynous adult in their late twenties with pale skin, short messy black hair with one bright white streak, pale grey eyes ringed with red and a sharp manic grin, a glowing red parasite mark on their back',
 shots=S('they', [
 ('Mad scientist', 'low', 'a wide manic grin', f'{COAT}, a huge syringe of glowing red fluid in one hand', 'A basement laboratory with bubbling glass tubes and jars of red specimens, a flickering lamp.'),
 ('Specimens', 'high', 'curious, head tilted', f'{COAT}, glossy crimson tentacles from their back reaching into specimen jars', 'A morgue with steel tables and white tiles, cold green light.'),
 ('The mark', 'ots', 'grinning back at the viewer', 'A backless black top, the glowing red parasite mark between their shoulder blades erupting into huge crimson tentacles like wings', 'A dark lab, red glow.'),
 ('Whisper', 'ecu', 'whispering a secret, one finger on their lips', 'Red-ringed grey eyes very close, a smear of blood on the cheek', 'Red light from below.'),
 ('Experiment', 'dutch', 'giggling uncontrollably', f'{COAT}, sparks from a jar of glowing red tissue', 'A cluttered lab, chalkboard of scribbled formulas, a flickering lamp.'),
 ('Straitjacket', 'front', 'a blank, unsettling smile', 'An open white straitjacket with sleeves past their fingers, a leather collar and big headphones, a crimson tentacle tail curling behind', 'A padded white cell, harsh overhead light.'),
 ('Scalpel', 'fore', 'delighted', f'{COAT}, a scalpel held out at the camera', 'Behind them an operating table under a single lamp.'),
 ('In the stacks of jars', 'wide', 'a tiny gleeful wave', COAT, 'A vast underground hall of shelves full of glowing red specimen jars, they stand tiny in the middle.'),
 ('Escape', 'rush', 'cackling', f'{COAT} flapping, crimson tentacles pulling them along the walls', 'They race toward the camera down a flesh-grown dungeon corridor.'),
 ('Check-up', 'pov', 'an eager, intrusive stare', f'{COAT}, a penlight shining into the camera, a stethoscope', 'A surgical lamp behind their head.'),
 ('Gloves', 'hands', 'giddy', 'Bloody rubber-gloved hands holding a vial of a glowing red parasite larva', 'A steel tray of tools, cold light.'),
 ('Talking to grandma', 'frame', 'whispering, excited', COAT, 'They crouch by a crack in a rune-covered seal door, chains in the foreground, red light leaking through.'),
 ('Two Calypsos', 'mirror', 'grinning, while the reflection has tentacles for a face', COAT, 'A grimy lab washroom mirror.'),
 ('Chalk diagram', 'top', 'concentrating, tongue out', COAT, 'They lie on a stone floor covered in chalk diagrams of the parasite, candles around them.'),
 ('Contained', 'up', 'sulky, pouting', 'A grey containment jumpsuit, headphones, a leather collar with a chain', 'A glass containment cell, a warning light.'),
 ('Unleashed', 'moon', 'arms wide, cackling', 'A backless top, huge crimson tentacles fanning from their back', 'On a manor roof, a red moon behind them.'),
]))

# ---------------- EVA: refuser (no red, scars), feral, reckless, "technology clings to her like a shield". Guns (Viki).
EVAL = 'A black tank top, cargo trousers, welding goggles pushed up on her head, burn scars on her forearms, a mechanical iron gauntlet on her right arm'
GUNS = 'a pair of chunky home-built pistols'
R3['eva'] = dict(pron='she', body='muscular',
 anchor='a muscular adult woman in her late thirties with light olive skin, pale grey eyes, a scar across her nose and a toothy grin, her black hair shaved short on one side with red-dyed tips on the long side',
 shots=S('she', [
 ('Big gun', 'low', 'a toothy, reckless grin', f'{EVAL}, a huge home-built rotary cannon on her shoulder', 'An old stone stable turned machine workshop, engines and chains, a glowing forge.'),
 ('Under the bike', 'high', 'focused squint, a screwdriver in her teeth', f'{EVAL}, {GUNS} holstered on her thighs', 'She lies on a creeper under a half-built motorcycle, tools all around, warm work lamp.'),
 ('Back-to-back', 'ots', 'a wink over her shoulder', f'{EVAL}, {GUNS} drawn', 'A smoky manor corridor, sparks from a broken lamp.'),
 ('Goggles', 'ecu', 'a wild laugh', 'Welding goggles pulled down over her eyes reflecting sparks, soot on her cheeks', 'Orange forge light.'),
 ('Gunfight', 'dutch', 'a battle roar', f'{EVAL}, firing {GUNS} with both hands', 'A burning manor hall, brass casings flying.'),
 ('Armed and ready', 'front', 'cocky grin, chin up', f'A black leather jacket over the tank top, bandoliers crossed on her chest, {GUNS} in a cross before her', 'An armoury wall of rifles and pistols behind her.'),
 ('Barrel', 'fore', 'smirking behind the gun', f'{EVAL}, a chunky revolver aimed straight at the camera, the muzzle huge', 'A dim workshop behind her.'),
 ('Junkyard', 'wide', 'proud, hands on hips', f'{EVAL}', 'A huge junkyard workshop behind the manor full of scrap machines and a half-built war tank, she stands tiny on top of a scrap pile.'),
 ('Jump', 'rush', 'whooping', f'{EVAL}, a shotgun in one hand', 'She leaps a motorcycle toward the camera off a ramp in the manor grounds, dust and sparks.'),
 ('Got you', 'pov', 'a big teasing grin', f'{EVAL}, a wrench in one hand, a pistol in the other', 'A workshop ceiling of hanging chains and lamps above her.'),
 ('Loading', 'hands', 'concentration', 'Scarred hands and the iron gauntlet loading shells into a home-built shotgun', 'A workbench with bullets and tools, warm lamp.'),
 ('Cage fighter', 'frame', 'a fierce grin, fists up', 'Hand wraps, a sports bra and loose trousers, burn scars', 'A cage fight pit seen through chain-link fence, one harsh lamp.'),
 ('Fresh scar', 'mirror', 'tough and amused', 'A tank top, a fresh bandage on her nose scar', 'A grimy workshop mirror with notes taped on it.'),
 ('Blueprint', 'top', 'thinking, pencil behind her ear', f'{EVAL}', 'She sits cross-legged on blueprints spread on the floor, gun parts all around.'),
 ('Arm wrestle', 'up', 'a cocky challenge', f'{EVAL}, elbow on the table ready to arm wrestle the viewer', 'A crowded tavern behind her, warm light.'),
 ('Demolition', 'moon', 'a silhouette grin', f'{EVAL}, a rocket launcher on her shoulder', 'A huge explosion lighting the night behind her at the edge of the manor grounds.'),
]))

# ---------------- ELYSIA: Maria's younger sister, the twins' mother, "the gentler twin... now distant and defiant". ALWAYS bodysuit + scythe.
ELY = 'A sleek black bodysuit, a long white fur coat, and a huge curved silver scythe'
R3['elysia'] = dict(pron='she', body='curvy',
 anchor='a tall slender adult woman in her late thirties with a smooth youthful face and pale skin, long pure white hair, pale grey eyes and a calm, sad face',
 shots=S('she', [
 ('Reaper from below', 'low', 'a calm, sorrowful gaze down', f'{ELY} held across her body', 'She stands on a snowy graveyard hill, falling snow, moonlight.'),
 ('In the snow', 'high', 'looking up with quiet grief', f'{ELY} lying in the snow beside her', 'She kneels in deep snow between gravestones, her coat spread around her, cold blue light.'),
 ('Leaving', 'ots', 'a sad, defiant last look back', f'{ELY} over her shoulder', 'She walks away from the dark manor down a snowy cliff road at dawn.'),
 ('Tear', 'ecu', 'a single frozen tear on her cheek, eyes steady', 'White fur collar framing her face, white hair blowing', 'Cold moonlight.'),
 ('Storm', 'dutch', 'fierce resolve', f'{ELY} mid-swing', 'A blizzard on a mountain ridge, snow whipping.'),
 ('Mother', 'front', 'calm, steady, protective', f'{ELY} planted upright beside her', 'She stands before the iron manor gates at night, frozen lanterns.'),
 ('Blade edge', 'fore', 'a cold, quiet warning', f'{ELY}, the scythe blade sweeping toward the camera in the foreground', 'Snowy pine forest at night behind her.'),
 ('Moon field', 'wide', 'serene', ELY, 'A vast frozen lake under a giant full moon, she stands tiny in the centre.'),
 ('Reaping', 'rush', 'focused, silent', f'{ELY} swinging in a huge arc, the fur coat flying', 'She charges through a snowy graveyard, a spray of snow.'),
 ('Over you', 'pov', 'a gentle, sad smile, reaching down', f'{ELY} resting on her shoulder', 'A night sky of falling snow above her.'),
 ('Scythe grip', 'hands', 'sad resolve', 'Pale hands in black bodysuit gloves gripping the silver scythe shaft, frost forming on the metal, white fur cuff', 'Moonlight on snow.'),
 ('Through the gate', 'frame', 'distant, defiant', ELY, 'Seen through the bars of the manor gate, snow falling.'),
 ('Ice reflection', 'mirror', 'quiet grief, her reflection in the ice', ELY, 'She is reflected in a cracked frozen pond, moonlight.'),
 ('Lying in the snow', 'top', 'eyes closed, peaceful', f'{ELY} beside her, her white hair fanned out in the snow', 'Snow falling, moonlit.'),
 ('Rare smile', 'up', 'a rare, gentle, warm smile', f'{ELY} on her shoulder', 'A quiet snowy chapel doorway, warm candle glow behind.'),
 ('Moon reaper', 'moon', 'calm and fearless', f'{ELY} raised high', 'She stands on a cliff, a giant full moon behind her, snow drifting.'),
]))

# ---------------- WORLD: the flesh dungeons below the manor, chained mutated creatures.
W3 = [
 ('w01', 'Flesh corridor', 'A dungeon corridor below a gothic manor whose walls are made of living raw red flesh and ribs, pulsing veins, rusted iron chains sunk into the meat, dim red torchlight.'),
 ('w02', 'Chained beast', 'A huge mutated beast with many eyes and stitched-together limbs, held down by dozens of heavy iron chains and hooks stretched taut across a cavern of flesh.'),
 ('w03', 'Cages', 'Rows of iron cages in a torchlit stone dungeon, each holding a twisted mutated creature with too many limbs, the floor slick with red growths.'),
 ('w04', 'Cocoon ceiling', 'A fleshy cavern ceiling dripping with crimson tendrils and red cocoons, bones fused into the walls, faint red mist.'),
 ('w05', 'Hanging horror', 'A giant tentacled creature hanging from huge iron hooks and chains above a pool of blood in a stone pit.'),
 ('w06', 'The wall has eyes', 'A dungeon cell where raw flesh has grown over the iron bars and the walls, a huge eye opening in the wall, chains hanging.'),
 ('w07', 'Stitched hound', 'A monstrous stitched-together hound with exposed ribs on a heavy iron chain guarding a stone stair down into darkness.'),
 ('w08', 'Beating heart', 'A ritual chamber with a giant beating heart-like organ in the centre, veins and chains running from it into the walls, red rune light.'),
 ('w09', 'Fleshcrafting workshop', 'An underground fleshcrafting workshop: a stone operating slab, jars of organs, needles and black thread, sewn mutated creatures hanging on chains, a red lamp.'),
 ('w10', 'Tentacle pit', 'A narrow stone bridge over a vast pit of writhing glossy crimson tentacles, chains hanging into the pit, red glow from below.'),
 ('w11', 'Living vault door', 'A huge sealed vault door grown over with muscle, teeth and veins, wrapped in rune-covered chains, red light leaking from the seams.'),
 ('w12', 'Fused knight', 'A mutated knight fused with its armour and with flesh, chained on its knees in a dungeon, tendrils growing through the visor.'),
 ('w13', 'Rib cathedral', 'A cathedral-sized flesh hive with arches made of giant ribs, pulsing red membrane walls, chained mutated creatures sleeping along the pillars.'),
 ('w14', 'Ceiling crawler', 'A long-limbed mutated creature crawling upside down along a dungeon ceiling of flesh and stone, chains swinging below it, torchlight.'),
 ('w15', 'Blood river', 'A river of blood flowing through a tunnel of bone and flesh, chained husks of mutated creatures along the banks, red mist.'),
 ('w16', 'Cutaway', 'A cutaway view of the black gothic manor on its cliff at night, and far below it the vast red flesh dungeons, caverns of chained monsters and pulsing tentacles.'),
]
