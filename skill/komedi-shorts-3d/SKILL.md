---
name: komedi-shorts-3d
description: Make a light 35-45 second vertical comedy short with Roblox-style 3D characters in Blender - spoken dialogue (casual Indonesian by default), coloured word-by-word subtitles, original music - from idea and storyboard to finished MP4. Use when the user asks for a funny 3D short, "bikin episode baru", "video komedi gaya Roblox", a series with a recurring character, or changes to one of these videos.
---

# Komedi Shorts 3D

A workflow and a visual style for short 3D comedy: blocky characters with faces that act, quick cuts, short spoken lines, bright textured sets.

**The user's own idea comes first.** Ucup, the Indonesian ghosts and the nine stories in this package are examples of the style, not a cast or a
plot to repeat. Cast, setting, language, humour and ending are the user's to choose: animals, office workers, aliens, a story without ghosts, a
single video instead of a series. Take the craft from the examples (timing, camera, texture, sound), not their characters, jokes or story order.
Use an example character only when the user asks for it.

The project folder holds `town-engine/` (engine plus this package) and `stories/`. Run every command from `town-engine` with the Python that
has the packages (`P` below; `python`, or `../.venv/bin/python` if there is a venv).

## First time in a project
Ask the user, in one message: what the video or series is about, who is in it, language and way of speaking, which voice tool they use, and what
may never appear. Skip what they already said. Write the answers in `../stories/seri.md`: characters, voices, subtitle colours, their own rules, and a table of finished
episodes. Read that file at the start of every later episode. It wins over the defaults below.

Example scenes, to learn technique from, in `bounce/scenes/`:
| scene | good example of |
|---|---|
| `ngesot.py` | **start here**: fast cuts, textured colourful set, a chase, a loop ending |
| `jin.py` | size changes, a talking phone, three places in one set |
| `kuyang.py` | split screen, one creature in two halves |
| `funrun.py` | running, crowds, daytime |
| `ngepet.py` | repeated place, full-screen cards, one creature turning into another |
| `butoijo.py` | a giant next to normal people, a flashback |
| `tuyul.py`, `macet.py`, `pocong.py` | simple two-person scenes |

## Style defaults
Starting values that worked. Change any of them when the user wants something else.
- **Characters**: original designs with faces that can act, each with its own voice and subtitle colour. In a series the recurring ones keep the same
  avatar, clothes, voice and colour. People come from the engine's avatars: `S.actor("<name>", avatar="<file name in avatars/, without .json>")`; `worn` adds a costume
  from `render/armor.py` and is optional. (Example: Ucup is avatar `kai`, worn `ucup`, `#ffd93b`.)
- **Lines**: short and spoken, 9 to 12 of them, most under 6 words. No insults about real groups, no brands, no copyrighted characters or music.
- **Pace**: 35 to 40 s, shots of about 1.2 s, first word before 0.5 s, the trouble already happening in the first picture.
  In `lines.json`: `"mix": 2, "bpm": 132, "max_pause": 0.2`. Speed comes from short lines and cuts, not from stretched voices.
- **Colour and texture**: every large surface gets a surface from `bounce/render/tekstur.py`, three depth layers, warm lamps in front of a
  cool background, one strong colour per area. `$P bounce/tools/ukur_detail.py <story>`: empty area ("polos") at most 45%.
- **Music**: the band in `komedi_band.py`: `tiptoe`, `chase`, `sad`, `party`, `button`.
- **Format**: 1080x1920, 24 fps.

## Approval first
Before the user approves the proposal, make nothing: no voices (they cost credits), no characters, no scene code, no render. The proposal holds
the premise in one sentence, setup and punchline, the full dialogue with a delivery note per line, a storyboard table (time, picture and camera,
line, sound), the trend with its source, what is new to build, and the estimated length and credits. Only the user's own clear yes counts.
If the story has to change during production, ask again.

## Steps
1. **Story.** Trend: `references/tren-dan-audio.md`. Story: `references/cerita.md`. Write the proposal, stop, wait for the yes.
2. **Voices.** `references/suara.md`. Then `$P bounce/tools/komedi.py voice <story>`.
3. **New character, set or props.** Reuse what exists. For new ones `references/bikin-baru.md`, and look at stills before animating.
4. **Scene.** Copy `scripts/scene_template.py` to `bounce/scenes/<story>.py`. Read `references/adegan.md` first: the mistakes that already happened.
5. **Preview.** `$P bounce/tools/komedi.py preview <story>`. Open **every** overview page in `../stories/<story>/preview/` and go through the
   checklist in `references/adegan.md`. After a fix render only that part: `komedi.py part <story> 600-700`.
6. **Final.** `$P bounce/tools/komedi.py final <story>`, in the background. A small fault afterwards: `komedi.py patch <story> 101-136`.
   It writes `<story>.mp4`, `<story>_ringan.mp4` (under 20 MB), `<story>_tanpa_subtitle.mp4`, and `<story>_tanpa_audio_viral.mp4` when a clip was borrowed.
7. **Hand over.** Say where the files are, the length and the credits used. You cannot hear: say so, and ask the user to listen before uploading.

Afterwards add the episode to `../stories/seri.md`, and every new lesson to `references/adegan.md`.
