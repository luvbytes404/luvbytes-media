# Seren build r1 render notes

LOW-RES drafts only (V 832x1216, square 1024x1024), no hires/ADetailer/relight/mosh. House Nova Furry XL v13.5 pinned, golden head + quality tail, golden negative, house sampler/steps/CFG, gold action trio MID (as in gen_looks_r01.py). Look ids = Viki's picks: L05 heroine, L02 engineer, D2 pilot, M3 salvage boss. Look blocks: copy WORD FOR WORD from fast-lane\bots\light-years\PICKS_looks-r01.md (Seren L05, Juno L02, Dex D2, Mags M3); the blocks below are the SHEET tags, use the PICKS version where it differs. Negative add-ons on every take: eyes guard (closed eyes, eyes closed:1.2); age guard (child, loli, shota, kid, young, teen, teenage, aged down, younger:1.4); Bio-safe (nipples, pussy, nude, topless, bottomless:1.3); animal ears, cat ears, tail. Never names or ages in prompts. Dark hair (Juno, Dex): warm amber key light, no cool or neon light on it. Screen before Picker: drop takes that read young, closed eyes, wrong hair/skin colour, broken hands/faces, nipples, butt-to-camera cockpit shots.

## Look blocks (from SHEET; PICKS_looks-r01.md wins if different)
- L05: 1girl, solo, adult woman, mature female, messy honey blonde bob, blue eyes, light tan skin, mole under eye, curvy, large breasts, thick thighs
- L02: 1girl, solo, adult woman, mature female, (dark skin:1.2), dark-skinned female, short black curly hair, undercut, amber eyes, athletic, muscular female, medium breasts
- D2: 1boy, solo, adult man, mature male, (adult:1.2), defined jaw, broad shoulders, (dark skin:1.2), short dreadlocks, full beard, broad, green eyes
- M3: 1girl, solo, adult woman, mature female, long red hair, black eyepatch, fair skin, crow's feet, curvy, large breasts, (smile lines:1.1)
- L02_OLD: 1girl, solo, adult woman, mature female, (dark skin:1.2), dark-skinned female, short black curly hair, undercut, amber eyes, athletic, muscular female, medium breasts, scar across eyebrow
- D2_OLD: 1boy, solo, adult man, mature male, (adult:1.2), defined jaw, broad shoulders, (dark skin:1.2), short dreadlocks, full beard, broad, green eyes, grey streaks in beard
- M3_OLD: 1girl, solo, adult woman, mature female, long red hair, black eyepatch, fair skin, crow's feet, curvy, large breasts, (smile lines:1.1), grey streaks in hair

Prompts in prompts/build-r1.json are fully expanded (look block + scene + eye-contact tail). Add the golden head/quality tail and negatives from GOLDEN_PROMPT.md.
