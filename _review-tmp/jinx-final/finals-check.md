# Jinx revival finals: hires + gallery check (2026-12-18)

17/17 hires (`final_hires.py`, log `art\final_hires.log`): forge_stages.hires_fix, same prompt/negative/seed/size as the drafts,
2x R-ESRGAN 4x+ Anime6B, 30 hires steps, denoise .25, hr_cfg 5, 'Use same checkpoint', 'Use same choices'. PNG Info checked
on all 17: Model novaFurryXL_ilV135, seeds match r01/r01b meta. Portrait-format 1664x2432; song + thumb 2048x2048.
Gallery 9/9 finished: hires -> 2x upscale -> back to hires width -> PhotoMosh Glow (Light) -> `done\gallery\` (1664x2432).
No watermark (same as Cassandra's gallery finals; RULES.md lists watermark B for galleries, so ask before posting).

Hires keep each draft's composition; no new defects. Checked from a contact sheet plus close crops of the hands.

## Hands / anatomy
- No extra or fused fingers seen on thumb-t02, gallery-t07, gallery-t09, ivo-t09, about-t02 or gallery-t02 (close crops).
- song-t03 and card-t01 hands: checked only on the contact sheet. They look fine at that size.

## Text / pseudo-text
- card-t01: neon sign reads like "TOXBOT" (clear letters). CHATGPT_PLAN asks for wordless glyphs.
- portrait-t02 and gallery-t09: ID badge has fake text lines (small).
- gallery-t13: vertical neon sign with pseudo-letters ("NOKE..OLE"), plus a sign at the top right of gallery-t16.
- gallery-t17: red LED train display with digits.

## Sheen (latex look despite the negative)
- Strong: card-t01, gallery-t13, gallery-t16 (pants), gallery-t17. Medium: gallery-t06 swimsuit, gallery-t14, gallery-t20.
- sera-t01: glossy apron + gloves.
- Gallery has no ChatGPT step, so the sheen on gallery shots stays as rendered.

## Canon / colour (as picked, recorded for the ChatGPT step)
- portrait-t02: eyes ice blue/cyan, not violet (known from r01 check). Plan twist asks for violet/magenta.
- sera-t01: brown hair, round glasses, white shirt, all-teal cast (kept as picked per Viki).
- ren-t06: coat reads brown, whole frame orange.
- ivo-t09: deep eye shadows read a little sinister.
- gallery-t07: towel barely covering (SFW edge, known). gallery-t16: umbrella closed, no cat (known).

## ChatGPT upgrade (2026-12-18, phase 2)
Verbatim prompt, one chat per picture on chatgpt.com/images; raw takes in `gpt\_raw\`, kept take in `gpt\`, then 2x Anime6B + Glow (Light) -> `done\main\`.
- card-t01: take 2 (follow-up: matte suit, sign -> wordless glyphs). Face/hair/eyes kept.
- portrait-t02: take 2 (follow-up: badge blank). Ice-blue eyes as drawn.
- about-t02: take 1 (cans have a glyph, no text).
- sera-t01: take 2 (follow-up: apron + gloves matte, teal cast softened). Brown hair, glasses kept; apron tag blank.
- ivo-t09: take 2 (follow-up: warmer, kinder eyes).
- ren-t06: take 2 (follow-up: grey coat, orange cast toned down to cool night).
- song-t03: take 2 (follow-up: hair back to silver-white, matte dress, blank polaroids).
- thumb-t02: take 2 (follow-up: hair silver-white, hotter magenta, thin violet circuit border). thumb-frame-gate: FRAMED (0.88).
No nipples/genitals on any (song + thumb chest crops checked). Sheet: `gpt-sheet.jpg`.
