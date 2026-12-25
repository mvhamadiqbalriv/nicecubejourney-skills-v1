# New characters, places and props

The creatures, sets and props listed below are examples to study or borrow parts from. Design the user's own.

Look at a still of everything before animating it: copy `bounce/scenes/kantor_still.py`.

**Creature** (`bounce/render/<name>.py`, like `tuyul.py` or `ondel.py`)
- `build(k)`: parts from `k.box`, `k.sphere`, `k.cyl`, `k.torus`, hung on named empties (`piv`). Faces +y, feet at z = 0.
- It needs: body, head, two arms, legs or feet, pupils, lids, brows, tears, and a mouth or jaw that opens. Big eyes, one
  silly detail (the single hair, the moustache). Put the eye spheres clearly in front of the head or they look bumpy.
- Things it holds are empties under the right hand, scale 0.001 until shown.
- Register: name in `STYLES` and an `elif` in `render/creatures.py`.
- In the scene: `Puppet("<name>", REST, rig)`. `rig(b, n)` turns the channels into rotations. Channels that must switch
  at once (held things) go in `raw=`.

**Place** (`bounce/render/setlib/<name>.py` and `.json`, like `kamar_kos`)
- Vertical video shows a lot of ceiling: rooms at least 15 high, with a dark matte ceiling, and the light below it.
- Walls go through `cutaway(...)` so the camera can stand outside. Bright walls, a clear floor of about 12 x 6 studs.
- The `look` in the json is a name in `LOOKS` (`render/sets.py`): `kampung` for night outdoors, `kos` for a room at night.

**Props** (`bounce/render/props_kos.py`): one function, add it to `BUILDERS` there and its size to `core/propinfo.py`
(`hand=True` if a person holds it).

Existing: mango, note, bowl_broth, bowl_full, fried_egg, celengan, moth, cash, phone (built in), and the engine's library.

Creatures: ondel (its episode is not in this package), tuyul, kunti (with suitcase), pocong. Road props (`props_jalan.py`): mobil_ucup/merah/biru/putih/hijau, macet_depan,
macet_belakang, bus_basuri, awan, lautan_awan, papan_spbu. Cars are props, so a whole jam can vanish behind a cut (`vis`).

Added with episodes 4 to 6. Creatures: poci (pocong with a fuse), gende (genderuwo, 10.6 tall), jin (9.4 tall, use the `size` channel), hape
(phone with a smiling, talking screen). Props: `props_rooftop.py`, `props_lari.py`, `props_dapur.py` (teapot, fried rice, golden palace, pans,
smoke `asap`, coloured lights `cahaya_hp`, `disko_a` to `disko_d` that switch with `vis`).
- One set can hold several places far apart (`dapur`: day x 0, night x 100, inside the teapot x 200), so a flashback or a night needs no second scene.
