# Jinx revival: ChatGPT upgrade plan (prepared 2026-12-18, NOT RUN)

Same method as Cassandra (`..\..\Cassandra (revival)\art\final\CHATGPT_PLAN.md`): Viki's own prompt, verbatim, in the ChatGPT image
generator (chatgpt.com/images in Viki's logged-in Chrome, Claude in Chrome). One new chat per picture: upload the hires file,
paste the prompt, wait, download. If a human check appears, stop and let Viki click it. Check with the coordinator that no other
thread is using her Chrome first.

## Prompts (verbatim, from skill chatgpt-image-upgrade; never reword)

No border (card, portrait, about, sera, ivo, ren, song):
> I want you to improve this image shadows and lighting. While retaining its art style and blur the background a bit.

With border (thumb only, thin themed frame):
> I want you to improve this image shadows and lighting. While retaining its art style and blur the background a bit. Add a fitting thin border around the image (make it fit the theme of the character not just some line).

## Jinx rules for every picture (follow-up message in the same chat only if the first result breaks one; never edit the prompt above)
- Keep each face and look exactly as drawn. No re-styling, no new outfit, no new hair.
- Jinx: silver-white hair, eyes violet/magenta (never ice blue, red or gold).
- Matte bodysuit/fabric, no latex or wet-vinyl shine.
- No text anywhere in the image (signs, cans, badges, labels): blank or abstract glyphs only.

## The 8 inputs (art\final\hires\): one vibe sentence + one twist each

| slug | file | prompt | vibe | twist (follow-up if needed) |
|---|---|---|---|---|
| card-t01 (top picture) | jinx-card-t01_hires.png | no border, full bleed | Grinning undercity menace in the neon rain, looking down on you. | Turn the glossy latex bodysuit matte and make the neon sign wordless glyphs. |
| portrait-t02 | jinx-portrait-t02_hires.png | no border | The polite lab-coat mask she wears in daylight. | Eyes must read violet/magenta, not ice blue; badge stays blank. |
| about-t02 | jinx-about-t02_hires.png | no border | Off-duty Jinx, hoodie and soda on the fire escape at pink sunrise. | Soda cans plain, no brand text. |
| sera-t01 | jinx-sera-t01_hires.png | no border | The tired back-room clinic doctor who has patched Jinx up too often. | Keep her as picked (brown hair, glasses); soften the teal cast and the apron sheen to matte. |
| ivo-t09 (r01b) | jinx-ivo-t09_hires.png | no border | The building's grandpa super, mid-wink, screwdriver in hand. | Warmer, kinder eyes (less deep shadow), same face. |
| ren-t06 (r01b) | jinx-ren-t06_hires.png | no border | The detective in a grey trench who never quite stops watching her. | Coat must read grey, not brown; tone the orange cast down. |
| song-t03 | jinx-song-t03_hires.png | no border | Sweet and dangerous, lying among her polaroids in magenta glow. | Matte slip dress; polaroids stay blank (no writing). |
| thumb-t02 | jinx-thumb-t02_hires.png | WITH border | Close, flushed, eyes up at you. | Push the hot magenta light harder; border = thin violet circuit lines, no text. |

## Where files go
- Raw ChatGPT downloads: art\final\gpt\_raw\
- Chosen result per picture: art\final\gpt\jinx-<slug>.png (e.g. jinx-card-t01.png)
- Then `python final_finish.py <slug>` (in art\): plain 2x R-ESRGAN 4x+ Anime6B, back to hires width, PhotoMosh Glow (Light)
  -> art\final\done\main\jinx-<slug>.png
- Check after: face, eyes (violet/magenta), hair (silver-white) vs the hires; matte suit; no new text; no nipples/genitals.
- Refused up to 5 tries: plain hires + upscale + Glow Light instead (skill rule 5).

Gallery (9, no ChatGPT): gallery-t02, t06, t07, t09, t13, t14, t16, t17, t20 -> final_finish.py straight from the hires
-> art\final\done\gallery\. (RULES.md also lists watermark B for galleries; not applied here, Cassandra's gallery finals had none.)
