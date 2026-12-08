# Seren (10,000 Light Years) look round r01, 2026-12-08: brief for the PC render session

Goal: a big, varied LOW-RES round so Viki can pick the heroine's look (locks canon) and the crew's looks. Space love story, scrappy space-western (old freighters, junk moons, pirate stations). Never a name or age in a prompt.

## Read first (on the PC)
Workshop\CREATIVE_PLAYBOOK.md, Workshop\GOLDEN_PROMPT.md, RULES.md Art. Build on tools\catgirl_r01_engine.py (one cfg dict per character, like tools\viki-catgirl\gen_viki_r01.py). Script: tools\light-years\gen_looks_r01.py.

## Recipe
House Nova Furry XL v13.5 pinned, golden head/quality tail, golden negative, house sampler/steps/CFG, gold action trio MID. Draft only: V = 832x1216, W = 1216x832, no hires, no ADetailer, no relight, no mosh. Eyes guard `(looking at viewer:1.2), (open eyes:1.2)` + `(closed eyes, eyes closed:1.2)` in negative. Age guard negative `(child, loli, shota, kid, young, teen, teenage, aged down, younger:1.4)`. NOT a catgirl round: no cat ears/tail tags; add `animal ears, cat ears, tail` to the negative. Bio-safe: negative `(nipples, pussy, nude, topless, bottomless:1.3)` on every take (this is a look round).
Light: no strong neon or cool light on dark hair (core card); dark-haired looks get warm amber key light in the cold scenes.

## Heroine common tags
solo, 1girl, adult woman, mature female, kind eyes, (looking at viewer:1.2), (open eyes:1.2), eye contact

## Heroine looks (12), block word for word
L01: long silver-white hair, low side braid, violet eyes, fair skin, small scar across eyebrow, athletic, toned, medium breasts
L02: (dark skin:1.2), dark-skinned female, short black curly hair, undercut, amber eyes, athletic, muscular female, medium breasts
L03: wavy auburn hair, shoulder-length hair, freckles, green eyes, fair skin, curvy, medium breasts
L04: long dark navy blue hair, high ponytail, golden eyes, pale skin, tall, slender, long legs, medium breasts
L05: messy honey blonde bob, blue eyes, light tan skin, mole under eye, curvy, large breasts, thick thighs
L06: long black hair, white streak in hair, grey eyes, light brown skin, warm skin tone, athletic, medium breasts
L07: lavender pixie cut, pink eyes, pale skin, (mechanical arm:1.2), single mechanical arm, slender, athletic, small breasts
L08: copper wolf cut, hazel eyes, light tan skin, freckles, bandaid on nose, athletic, toned, medium breasts
L09: long wavy dark brown hair, brown eyes, brown skin, beauty mark, curvy, large breasts, wide hips
L10: platinum blonde hair, double bun, teal eyes, fair skin, ear piercings, medium breasts
L11: (light blue skin:1.2), blue-skinned female, alien, pointy ears, glowing freckles, long white hair, golden eyes, slender, medium breasts  (drift neg: human skin tone)
L12: short silver hair, side-swept bangs, purple eyes, (dark skin:1.2), dark-skinned female, ear piercings, tall, athletic, medium breasts

## Heroine scenes (12) = outfit | micro-action | camera | place + light | size
S01 grey flight suit, sleeves tied at waist, black tank top | twisting in pilot seat, one hand on throttle, looking back over shoulder | bk | dark starship cockpit, glowing control panels, colorful nebula through canopy, warm amber dashboard glow, soft rim light | W
S02 torn flight suit, utility belt, holster | holding pistol lowered, other hand on bulkhead, determined gentle smile | lo | starship corridor, red emergency lights, sparks, smoke, alarm lights, dramatic lighting | V
S03 flight suit, headset around neck | hand on escape pod hatch, sad brave smile, teary eyes | cs | escape pod hatch, red alarm light, swirling blue wormhole glow through porthole | V
S04 oversized grey hoodie, sleep shorts | holding two steaming mugs, offering one to viewer, sleepy soft smile | ub | small starship galley, viewport with stars, warm lamp light, plants, cozy clutter | V
S05 black tank top, cargo pants, tool belt | wiping grease off cheek with wrist, wrench in other hand, playful grin | du | starship engine room, pipes, cables, orange reactor glow, steam | V
S06 leather bomber jacket, crop top, jeans | leaning on bar counter, glass of glowing drink, smug smirk | sd | space station dive bar, holographic signs, bottles, magenta and amber lights, bokeh | W
S07 white and orange spacesuit, helmet under arm | standing in airlock, hand on window, curious head tilt | fbl | airlock window with huge planet below, sunrise over planet rim, strong rim light | V
S08 rolled-up mechanic overalls, white t-shirt | holding a ripe red tomato, hydroponic plant shelves, happy laughing | hi | hydroponics bay, green leaves, warm pink grow lights, water droplets | V
S09 thin white cryo bodysuit, frost on skin | waking up inside cryopod, palm on frosted glass, eyes open, faint smile | cu | cryopod interior, frosted glass, cold blue light with warm amber warning light | V
S10 oversized white button shirt | sitting on bunk hugging knees, lazy smile | cs | small starship cabin, round viewport, sunrise over a planet, warm light, paper star chart pinned on wall | W
S11 cropped jacket, cargo shorts, boots | sitting on wing of crashed spaceship, scarf blowing in wind | fb | junkyard moon, piles of ship wrecks, two suns setting, orange sky, dust | W
S12 loose sleep tank top, shorts | floating in zero gravity, hair floating, catching a floating apple | du | starship observation deck, big window, earthlike planet glow, floating objects, soft blue and warm light | W

Expressions rotate where the line does not set one: soft kind smile · determined smile · shy blush · playful grin · teasing smile head tilt · sad smile with tears on cheeks · sleepy droopy eyes (eyes open) · smug smirk. All with eye contact.
Total: 12 looks x 12 scenes = 144, 1 seed each (record it). Names L01_S01.png.

## Crew (36) = 3 characters x 4 looks x 3 scenes
Common men: solo, 1boy, adult man, mature male, (adult:1.2), defined jaw, broad shoulders, (looking at viewer:1.2), (open eyes:1.2). Women: solo, 1girl, adult woman, mature female, (looking at viewer:1.2), (open eyes:1.2).
**Pilot, big guy (D):** D1 tan skin, black buzz cut, stubble, brown eyes, muscular, bomber jacket · D2 (dark skin:1.2), short dreadlocks, full beard, broad, green eyes, flight vest · D3 pale skin, messy blond hair, five o'clock shadow, tall lanky, blue eyes, worn pilot jacket · D4 light brown skin, slicked back dark hair, scar on chin, mustache, hazel eyes, denim jacket
Scenes: DA feet up on cockpit dashboard, hands behind head, cocky grin (cockpit, nebula, amber glow, W) · DB sitting at galley table, bruise on cheek, bandaid, holding out a glass of whiskey to viewer, guilty half smile (galley, warm lamp, V) · DC carrying a big metal crate on shoulder, laughing (cargo bay, hangar lights, V)
**Engineer girl (J), clearly adult, never petite:** J1 short pink hair, goggles on head, freckles, light skin, brown eyes · J2 black bob with blue tips, round glasses, pale skin, grey eyes · J3 (dark skin:1.2), dark-skinned female, curly hair in two puffs, amber eyes · J4 ginger hair, two braids, freckles, tan skin, green eyes. Body: athletic, medium breasts.
Scenes: JA under a ship engine on a creeper, wrench, smudged face, smug grin (engine room, orange glow, W) · JB typing on holographic screens, chewing a pen, focused smirk (dark console room, warm amber screen light, V) · JC hugging a rusty engine part, overjoyed (junkyard moon, two suns, W)
**Salvage boss, 40s (M):** M1 grey undercut, arm tattoos, tank top, muscular female, tan skin · M2 (dark skin:1.2), curly black hair with grey streaks, long coat, gold earrings · M3 long red hair, black eyepatch, leather jacket, fair skin, crow's feet · M4 silver bob, light brown skin, warm skin tone, gold tooth, work overalls. Add `mature female, (smile lines:1.1)` to all four. Body: curvy or muscular, large breasts.
Scenes: MA leaning in office doorway of a junkyard shack, holding a datapad contract out to viewer, sly grin (junk moon, dusk, W) · MB haggling at a station counter, finger raised, smug (space station market, warm stall lights, V) · MC smoking a cigar in co-pilot seat, boots on console (cockpit, amber glow, V)
Names: D1_DA.png etc.

## Output
Folder: D:\Stable Diffusion Forge Neo\webui\outputs\txt2img-images\2026-12-08\light-years-looks-r01\ (heroine\ and crew\). No .txt sidecars. _small\ jpgs (416 wide, q82), meta.json (file, look, scene, seed, prompt, negative, size).
Screen a contact sheet: drop/re-roll (max 1 each) takes that read young, have closed eyes, wrong hair/skin colour, extra limbs, broken faces, garbled big lettering, nipples showing. Write NOTES.md (counts, drops + why, weak spots, ★ picks per look).

## Picker
Desk Picker (desk_app\picker.py add-round), bot `light-years`, round `looks-r01`, sections: one per heroine look (L01..L12, label with the short look line), then `crew-pilot`, `crew-engineer`, `crew-salvage`. Then export-mirror and republish the phone mirror (slug 02af76ec-32cc-4520-a1fd-3cd474ee9a22). Also a Desk Fast Lane board: `fastlane.py new-bot` slug `not-dead-just-far-seren`, add-looks with the 12 heroine looks (one cover pic each).
