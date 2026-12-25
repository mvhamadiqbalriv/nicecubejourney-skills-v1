# Staging

Examples name characters from the example episodes (Ucup is a normal person, 5 to 6 studs tall). The rules hold for any cast.

Directions: yaw 0 faces the camera side (+y), yaw 90 faces -x, yaw -90 faces +x. **+x is on the LEFT of the screen.**
Positive camera `az` stands on the -x side. At fov 45 the picture is only about 0.47 x the distance wide.

| shot | dist | tz |
|---|---|---|
| Person close | 8-10 | 4.2 |
| small creature close | 8-9 | 3.0 |
| giant close | 15-18 | 9.6 |
| Person and a small creature, 7 studs apart | 22-29 | 4.5 |
| Person and a giant | 32-40 | 7 |

Two people talking: Person on the left at yaw about 60, the other on the right at yaw about -60. Film Person from az +35 and
the other from az -35. Cut every 1 to 2 seconds, close and wide in turn, `crash=` for a shock.

## Mistakes that already happened
- **Lambdas in layers remember the variable, not the value.** `lambda q: (q - t)` breaks as soon as `t` changes later in
  the scene. Write `lambda q, t=t: ...`. The sign of it: a head bent backwards or a move that never happens.
- **Moving props glide between keys.** To keep a prop still until time t, add a key at `t - 2/FPS` as well.
- **Place changes behind a cut** need `t = frame(t)` for the cut, then `show.put(...)`, or one wrong frame shows.
- `J.hop` pulls the arms down: pose the arms again about 0.4 s later if he is holding something up.
- Things held in front of the body hide the face: keep them below the chin.
- Set `face` names in `say(..., shut=, wide=)`: they win over `U.face` during the line. Use "worried", not "sad"
  (looks angry from the side).
- Lying down: film from el 44, otherwise the face can't be seen.
- Turn somebody with `show.put` on the cut, not with `W.turn` on the first frames of the new shot.
- `root.z` is sprung: someone placed on a roof or bed at a cut rises through it for two frames. Add the height with a layer instead.
- "worried" also looks angry from the front. For embarrassed or stunned use "blank".
- A pointing or waving hand easily covers the mouth: put it out to the side (`oR` 60, `aR` 70).
- Things high in the sky: hide the ground with `lautan_awan`, and look along the queue (az about 55), not across it.
- Trees, plants, houses behind the camera and the other character can end up between camera and face.

- Puppets: `P.snap(t, ...)` puts them in a pose at once on a cut; `P.to` lets the springs swing into it, which shows for about 0.2 s.
  Optional channels `size` and `pitch` scale and tip the whole creature.
- A raised arm tips the other way: above 90 degrees forward, a negative `oL`/`oR` moves it away from the face.
- A prop used in one shot (the big phone) stays in the next shots until it is moved away. Park it at the cut.
- When actors block the thing a shot is about, park them out of the picture for that shot.
- The subtitle sits at about 0.73 of the height: keep mouths, also a phone's, above 0.65.
- Flat things on the floor (a shadow, a rug) must be thinner than what lies on them, or shoelaces disappear.
- `say(..., late=(i, shut, wide))` changes the face from phrase i on.

## Checklist, every overview page
- [ ] Something big moves in the first second, and frame 1 is not empty.
- [ ] The speaker's face is visible, whole, and not covered by hand, prop or subtitle.
- [ ] The subtitle belongs to the person on screen and is gone at the cut.
- [ ] Nobody important is cut off at the edges in the wide shots.
- [ ] Held things are in the hand, appear and disappear at the right moment.
- [ ] Nobody stands inside furniture or another character.
- [ ] The story is clear with the sound off.
- [ ] `komedi.py sound` shows no TOO CLOSE, OVERLAP, NEVER SPOKEN or missing sounds.

## From episode 7 (ngepet)
- An actor who is lying down: put the standing pose only 0.05 s before the cut, or he stands up inside the old shot.
- Pose for a later shot placed 0.4 s early also changes the face early and spoils a reaction beat at the end of the shot.
- A torch held at `rarm.swing` 88 covers his mouth; 72 is chest height.
- Two dancers walking past: keep the travel under about 4 studs per shot at distance 20 to 24, or one is out of frame.
- `U.worn = "ucup_ronda"` gives bare feet and one flip-flop; `U.held.append(["@sendal", t0, t1])` puts the other one on.

## From episodes 8 and 9 (butoijo, kuyang)
- A new creature style must be added to `STYLES` in `bounce/render/creatures.py`, or it is drawn as a turkey.
- Signs and other text (`K.text`) look dull unless `emit` is about 0.9 to 1.4.
- A white counter or table under a lamp blows out: use a wood colour.
- Two places at once: build the rooms as two floors of one set and film both (see `gym`). A call: put the prop `bingkai_hp` in front of the camera.
- Kuyang scarf: `ekor` positive trails backward, negative falls over her face.
- Pointing at a sign behind the speaker: use the arm nearest the sign, raised out to the side (`oL` about 138), and turn the body a bit to the
  camera. An arm swung forward covers the mouth.
- A very short street shot (about 1 s): keep the camera still, with the runner and the onlooker both in frame from the start.
- A display above a head needs the head low enough: a ponytail also covers it.
- A single long thin finger in front of the body reads as a middle finger. Thumbs up needs a short fat thumb plus four visible curled fingers
  (see `ng_sendal` in `render/kuyang.py`). Zoom in on every hand gesture in the final at full size; the overview is too small to see it.

## Lessons from episode 10
- A moving prop needs its last key one whole frame before the cut (`t - 1 / FPS`). `t - 0.002` lands on the same frame and the prop drifts through the shot.
- Never call `away(N, t)` and `at(t, ...)` for the same creature at the same t: the far position wins and it arrives late.
- Bind the time in every lambda (`lambda q, t=t:`), also in helpers used by the camera. Otherwise the camera leaves the set.
- A creature lying down and sliding: film from the front quarter (az about -44), or the hair hides the face.
- Raised arm waving: `larm.raise` about -8. Positive values fold the arm over the face.
- `kain` on large boxes reads as bricks. Use `kayu` panels for desk fronts.
