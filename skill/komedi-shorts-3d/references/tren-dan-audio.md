# Trends and borrowed sounds

## Trend
1. Search for today's date plus "viral", "tren TikTok", and what the country is busy with (holiday, weather, food, prices). Read dates:
   many "trending" pages are old. Never from memory.
2. Take one thing **everybody lives through** as the situation (the holiday jam) and at most one meme as a small extra.
   The joke must still work for somebody who doesn't know the meme.
3. Leave out politicians and other real people, accidents, disasters, religion as the target, anything cruel. Don't copy a viral song or
   somebody's choreography: do an own version in the same spirit.
4. Tell the user which trend it was, with the source.

## Borrowed sounds
Sound-board sites let anyone upload and usually give no licence. So:
- The default is our own sounds: the engine's library and `band:` effects in `komedi_band.py`.
- If the user wants a viral clip, they supply it as `stories/<story>/viral/<name>.mp3`; use `cue(t, "viral:<name>", 1.2)`.
  No recognizable person, film, cartoon or song. At most three times in an episode, never under a spoken line.
- Always name a stand-in in `lines.json`: `"viral_ganti": {"<name>": "band:<sound>"}`. `final` then also writes `<story>_tanpa_audio_viral.mp4`.
  Without the clip in the folder the stand-in is used everywhere.
- Say in the hand-over that the clip's licence is unknown. Adding the sound inside TikTok or Reels is the safest way.
