# Voices and subtitles

Names, voices and colours below are examples.

`stories/<story>/lines.json`:
```json
{
 "mix": 2, "bpm": 132, "max_pause": 0.2, "room": 0.16,
 "gain": {"s1": 1.25},
 "viral_ganti": {"slip": "band:peleset"},
 "voices": {
  "u": {"who": "Ucup", "eleven": "Tom", "color": "#ffd93b"},
  "s": {"who": "Suster Ngesot", "eleven": "Frou", "color": "#5ff0dc"}
 },
 "take": {"s1": "a"},
 "lines": {"s1": "Bang! | Gue kejepit!", "u1": "Sama, Sus! | Hari kejepit!"},
 "words": {"s1": [[0.08, 0.56], [0.72, 0.80], [0.88, 1.84]]}
}
```
- The first letter of a line's name picks the voice. `|` splits the subtitle into phrases of at most 4 words, where a person would breathe.
- `pitch` in a voice: below 1 is deeper, above 1 is younger. `speed`, `gain` and `times` (phrase times per line) are optional corrections.
- One recording per line in `eleven/<line>.mp3`, or several takes in `eleven/takes/<line>_a.mp3`, `_b.mp3`, chosen with `take`.

**Recording.** Any voice tool that gives one file per line works. With ElevenLabs: give every line a delivery note in brackets (whispering,
deadpan, startled scream) that is not spoken. One take per line, and redo a single line rather than all of them. Ten episodes used about
230 to 610 credits each. Say the estimate before recording. The user needs the right to use each voice commercially if the video earns money.

**Without a recording** a line gets a placeholder voice (macOS `say`, elsewhere Microsoft's online voice), so staging can start. Never deliver one.

**Subtitle times**, best first:
1. `words`: the voice tool's own time per word, one pair per word, in seconds in the raw file.
2. whisper-cli with a model in `town-engine/models/ggml-medium.bin` (or the `WHISPER_MODEL` variable). Runs on this computer.
3. Neither: the times are guessed from the pauses. Read the printed phrase times and correct wrong ones in `times`.

`voice` prints what it heard. A recording that says a word twice must be cut or redone. `sound` marks a voice under 12 dB above the rest as TOO CLOSE.
With `"mix": 2` the mix is -13 LUFS, true peak at most -1 dB, with a small room on the voices.
