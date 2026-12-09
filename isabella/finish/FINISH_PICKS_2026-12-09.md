# Isabella revival: finishing chain for Viki's final picks (2026-12-09)
Viki (typed in thread 2026-12-09 17:55 her time): "all images selected, finish up the bio, do the hires, gpt upgrades, photomosh and once its all fully ready push it to janitor".
This step = FINISHING ONLY (no Janitor push yet). Art folder: D:\Claude Code\LuvBytes\LuvBytes Bot Workshop\bots\Isabella (revival)\art\
Forge picks: D:\Stable Diffusion Forge Neo\webui\outputs\txt2img-images\2026-12-09\  (r01 = "Isabella revival r01 picks\isabella-<slot>-tNN.png", r02 = "...r02 picks\isabella-r02-<slot>-tNN.png", r03 = "...r03 thumbs\isabella-r03-thumb-t04a.png", r04 = "...r04 picks\isabella-r04-<slot>-tNN.png")

| out name | pick | chain |
|---|---|---|
| card | r01 card t03 | hires -> ChatGPT improver -> upscale -> mosh |
| portrait | r04 portrait t05 | hires -> ChatGPT improver (also: clean smooth skin, remove the leopard spots on her arms/thighs) -> upscale -> mosh |
| about | r02 about t01 | hires -> ChatGPT -> upscale -> mosh |
| cast-marina | r04 cast-marina t08 | hires -> ChatGPT -> upscale -> mosh |
| cast-oksana | r02 cast-oksana t03, MIRRORED (flip left-right at the end) | hires -> ChatGPT -> upscale -> mosh |
| cast-father | r02 cast-father t02 (eyes must be blue) | hires -> ChatGPT -> upscale -> mosh |
| song-cover | r01 song t01 | hires -> ChatGPT -> upscale -> mosh |
| thumb | r03 thumb t04a (Janitor thumbnail 1:1; clean any skin spots) | hires -> ChatGPT -> upscale -> mosh |
| g1..g9 gallery | r01 gallery t07, t08, t10; r02 gallery t06; r01 gallery t13, t14, t15, t16; r02 gallery t18 | gallery = NO ChatGPT: hires -> upscale -> mosh |

Rules: ChatGPT improver input = the same-seed hires fix (forge_stages.py finalize default), never a plain upscale. Studio's standard improver prompt (Workshop RULES.md/PIPELINE.md), short, keep the drawing/pose/face/outfit; Isabella = white hair over one eye, BLUE eyes, snow leopard ears + tail, light tan skin, gold necklace. Normal ChatGPT chat in Viki's Chrome (not temporary); downloads land in D:\Downloads, copy them into art\final\chatgpt\. If ChatGPT refuses a picture 5 times: skip ChatGPT for it (hires -> upscale -> mosh) and say so. No relight. Bio pictures stay covered (no nipples/genitals). PhotoMosh Glow (Light) as usual.
Compare every final with its pick (face, eyes, hands, outfit); redo if the face changed or hair/eye colour drifted.

Deliver: art\final\<out>_3-mosh.png on the PC, plus webp copies (long side 1600, quality 88; thumb 1024x1024) pushed to luvbytes404/luvbytes-media branch claude/project-thread-m1b0mj in isabella/final/<out>.webp, plus isabella/final/before-after.jpg (pick vs final, small). Then report.
Also read the LIVE Isabella Bio (Janitor 836d2f06-ade0-48a4-a82b-c1323988f067) read-only with the Studio reader and report the exact SoundCloud link of the theme song "Diamond Dreamgirl" (track 2097504453) and any gallery/album link in it.
