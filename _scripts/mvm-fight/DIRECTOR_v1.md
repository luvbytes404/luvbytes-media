# MILKY vs MIMI & MILLIE — cinematic fight, director sheet v1 (Opus, 2026-12-13)
Viki 03:56: "do your magic, don't ask me anything, experiment a lot". Song: B-B-BREAK THE LIMIT! / 限界を壊せ (meow404, Suno id f5eb0b10-006f-4340-a5a9-b0213ad8d8ee, 180.8 s). It is a Milky song with Form II / Form III in the lyrics, so Milky's SECOND STAGE lands exactly on "Break... BREAK!" before Chorus 2.

## Pipeline (all ComfyUI, no Forge)
1. Stills: Krea 2 Turbo, style "Splash bold" (Splash LoRA as in Luvielle r03 "The wrong smile, full body": flat colour blocks, limited hot pink / black / white / red palette, bold graphic shapes, big flat cloud or smoke shapes, minimal shading). 1216x832 (16:9). 3 takes per shot, Claude picks the best (Viki said don't ask). Never "anime", no names, no lbhouse trigger, everyone adult.
2. Unload Krea (/free), restart Comfy if needed, then MiniMax H3 i2v with the NEW 4-step turbo LoRA (minimax_h3_fl2v_turbo_4step_v1.0_768p) for every shot; re-render only weak hero shots with 8-step. Use first+last frame (fl2va) where two stills should join (marked FL). Use H3's native audio for SFX/voice where it helps; test whether it lip-syncs a quoted line (shots marked LIP). Optional: ControlNet union v1 vs 2.0 on one shot.
3. Edit: Remotion (GPU render) or ffmpeg. Song section = Verse 2 start -> end of Chorus 2 (find exact times with whisper word timestamps on the PC; key markers: "Pink rings chasing", "Halo burning", "Break...", "BREAK!", first "B-B-BREAK THE LIMIT!" of Chorus 2, "OVERLOAD!", "OVERDRIVE!", "MAX POWER!", "Hundred and ten and it feels so right"). Cold open before it uses ambience + H3 audio only. Cut on beats, flash frames on hits, small camera shake on impacts, speed ramps OK. 16:9 1280x720 (+ optional 9:16 Short crop later).
4. Text: dialogue as styled chat bubbles + subtitles (pink for Mimi, red/white for Milky, pink-on-black pixel font for Millie). Title cards: "PHASE II" at the transformation, end card "MILKY vs MIMI & MILLIE". English only, short lines.

## Looks (word for word in prompts)
- TALL WOMAN (Milky, stage 1): very tall curvy adult woman, long fluffy white-silver hair breaking into red pixels at the ends, black sclera, right eye crimson with a slit pupil, left eye luminous white, small fangs, a crimson glass-like fracture over the left side of her face, golden antlers, a broken flickering red halo above her head, starlight wings, black and white maid dress half torn by red glitches, black alloy tendrils with white plating rising behind her.
- STAGE 2 (Milky, new design ⚑): same woman transformed: hair turned crimson with white roots and streaming upward into red pixels, both eyes glowing with X-shaped pupils on black sclera, the crimson glass fracture spread down her neck and arm, golden antlers grown huge and branching with red fire at the tips, the broken halo reformed into a jagged double ring of red light like a crown, enormous crimson starlight wings with black glitching feathers, maid dress burned away into sleek black alloy armor with white plating and a torn white apron sash, a fan of many black-and-white tendrils behind her like a crown, fanged grin.
- ANTIVIRUS GIRL (Mimi): petite adult woman, very dark black-brown long messy hair floating upward and glitching hot pink at the tips, heavy bangs, glowing pink eyes with thin ring pupils, oversized black hoodie, black arm warmers, fishnet tights, black choker, bare feet, thin glowing pink rings orbiting her, holographic pink interface fragments.
- KATANA GIRL (Millie): a 19-year-old young woman with adult proportions and a mature face, long messy fluffy black hair with pink streaks and pink ends, warm brown eyes behind oversized round glasses (one lens cracked), freckles, one silver lip stud, oversized hoodie with sleeves past her wrists, pleated skirt, striped thigh-highs, platform sneakers, headphones around her neck, jagged glowing red glitch cracks across her skin and clothes, holding a katana with a hot-pink glowing blade and a black hilt. No halo on her.

## Shot list (~85-95 s). Dur = target seconds. Camera in brackets.
### COLD OPEN (no song; ambience, clock tick, rain, H3 audio)
1. [wide, slow push] Empty cozy café at night after closing, rain on windows, warm lamps, teacups trembling on saucers. 3 s.
2. [close] A hairline pink crack splits the air over a table; pink pixels leak out. 2 s.
3. [low wide] The wall tears open into a pink glitch rift; ANTIVIRUS GIRL floats through, rings spinning, chairs lifting. 3.5 s.
4. [medium, LIP] TALL WOMAN behind the counter calmly pouring tea, not looking up, small fanged smile. Bubble Milky: "We're closed, little antivirus." 3 s.
5. [close, LIP] ANTIVIRUS GIRL glaring, eyes flaring pink. Bubble Mimi: "Give back the ring. It was never yours." 3 s.
6. [close, LIP] TALL WOMAN looks up, crimson eye glints. Bubble Milky: "Everything in my café is mine." Teacup cracks. 2.5 s -> hard cut to song.
### VERSE 2 — Mimi struggling
7. ("Pink rings chasing") [dutch, fast] ANTIVIRUS GIRL hurls a storm of pink rings across the café. 3 s.
8. [medium] TALL WOMAN bats the rings away with one tendril, bored, still holding the teacup. 2.5 s.
9. ("Every lock I learned to pick") [tracking] ANTIVIRUS GIRL dashes, tendrils snap at her, she flips over a table. 3 s.
10. ("Halo burning, wings of light") [low hero] TALL WOMAN's halo flares and starlight wings unfold, filling the room with red light. 3 s.
11. [wide impact] A wing swat smashes ANTIVIRUS GIRL through the counter; cups explode. 2.5 s.
### PRE-CHORUS — the low point
12. [high angle] ANTIVIRUS GIRL on her knees in debris, hoodie torn at the hem, rings cracked and flickering. 3 s.
13. [low, from behind Mimi] TALL WOMAN looming, a tendril rising like a spear above Mimi. 2.5 s.
14. (snare roll) [extreme close] the tendril tip falls toward camera. 1.5 s.
15. [FL from 14] A hot-pink katana blade slices the tendril in half in a burst of pink sparks; KATANA GIRL lands in front of Mimi in a crouch, glasses glinting. Bubble Millie: "Sorry I'm late. Loading screen." 3 s.
16. [two-shot] KATANA GIRL offers a hand, ANTIVIRUS GIRL takes it and stands; rings relight. 2.5 s.
### TRANSFORMATION ("Break... BREAK!")
17. ("Break...") [close] TALL WOMAN laughing, the crimson fracture spreading across her face, halo snapping. 2 s.
18. ("BREAK!") [wide, FL 17->STAGE 2] explosion of red light and black feathers; title card "PHASE II". 3 s.
19. [low hero] STAGE 2 reveal: crown-halo, huge wings, tendril fan, X eyes. 3 s.
### CHORUS 2 — the real fight
20. ("B-B-BREAK THE LIMIT!") [tracking] KATANA GIRL and ANTIVIRUS GIRL charge side by side. 2 s.
21. [whip pan] tendrils rain down; KATANA GIRL slices through three in one arc. 2 s.
22. [medium] ANTIVIRUS GIRL binds a wing with pink rings, straining. 2 s.
23. [close impact] STAGE 2 backhands KATANA GIRL into a wall; she skids, wipes her lip, grins. 2.5 s.
24. ("Nobody's holding me down tonight") [low] KATANA GIRL rises, red cracks blazing, pink blade glowing brighter. 2.5 s.
25. ("限界を壊せ 飛び越えろ") [aerial] KATANA GIRL leaps off ANTIVIRUS GIRL's rings like stepping stones up toward STAGE 2. 3 s.
26. ("OVERLOAD!") hit 1: katana clashes on crossed tendrils, shockwave. 1.2 s.
27. ("OVERDRIVE!") hit 2: pink rings slam into STAGE 2's chest. 1.2 s.
28. ("MAX POWER!") hit 3: combined cross-slash, pink and red light splitting the frame; halo crown cracks. 1.8 s.
29. ("B-B-BREAK THE LIMIT!") [slow motion wide] STAGE 2 crashes through the café floor in a crater of red pixels. 3 s.
30. ("Hundred and ten...") [medium] STAGE 2 rising from the crater, half her face pixelating, still grinning; she steps back into a red rift and dissolves. 3 s.
31. [two-shot] KATANA GIRL and ANTIVIRUS GIRL exchange a look, nod, dive into the closing rift after her. 2.5 s.
32. End card on the last hit: "MILKY vs MIMI & MILLIE" + small "to be continued". 3 s.

## Rules
Art review standing rule: keep safe alternates; log kept/rerolled/withheld + reason in NOTES; don't judge age from slim/soft/stylized alone; reroll anything truly reading young, nude or off-canon (Millie fully pink hair, Millie with halo, Milky without antlers). Lore (LUMIVERSE.md 5/5b): they beat Milky, she escapes toward Lumielle, they chase. No Pink / Red on screen. Katana for Millie = Viki's 2026-12-13 call.
