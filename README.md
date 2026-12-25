# nicecubejourney-skills-v1

Skill Claude Code **komedi-shorts-3d**, beserta alat dan contohnya.

Bikin Shorts komedi 3D gaya Roblox, 35-45 detik, dengan dialog, subtitle per kata, dan musik sendiri. Kamu kasih ide dan persetujuan;
Claude Code yang nulis naskah, bikin adegan, dan render lewat Blender di komputermu.

> **Karakter dan cerita di sini cuma contoh gaya.** Ucup, hantu-hantunya, dan 9 episodenya ada supaya kamu bisa lihat cara kerjanya.
> Pakai karakter, latar, dan ceritamu sendiri; tidak harus hantu, tidak harus berseri.

## Isi

| Folder | Isinya |
|---|---|
| `skill/komedi-shorts-3d/` | Instruksi buat Claude: cerita, suara, adegan, tren, daftar kesalahan yang pernah kejadian |
| `engine/` | Tambahan buat Town Story Engine: alat `komedi.py`, musik, tekstur, karakter, lokasi, 9 adegan contoh sebagai referensi |
| `stories/` | Dialog 9 episode contoh, tanpa rekaman suara |
| `pasang.py` | Pemasang |

## Yang dibutuhkan

Claude Code, Blender 5.2 atau lebih baru, Python 3.10 atau lebih baru, FFmpeg, Git. Buat dialog: ElevenLabs atau alat suara lain.
Opsional: whisper.cpp (`whisper-cli`) dan model `ggml-medium.bin` di `town-engine/models/`, supaya subtitle pas per kata.

Dites di macOS (Apple M4 Pro, 24 GB, Blender 5.2.2). Windows dan Linux belum dites.

## Pasang

Jalankan dari folder project baru:

```bash
git clone https://github.com/mvhamadiqbalriv/nicecubejourney-skills-v1
git clone https://github.com/CocajolaOffical/town-story-engine town-engine
git -C town-engine checkout 709befb
python3 -m venv .venv
.venv/bin/python -m pip install -r town-engine/requirements.txt
.venv/bin/python nicecubejourney-skills-v1/pasang.py .
```

## Coba dulu, tanpa ElevenLabs

```bash
cd town-engine
../.venv/bin/python bounce/tools/komedi.py voice macet
../.venv/bin/python bounce/tools/komedi.py preview macet
```

Hasilnya `stories/macet/macet_pratinjau.mp4`, dengan suara sementara dari komputer.

## Bikin video sendiri

Buka folder project di Claude Code, lalu ketik:

> Pakai skill komedi-shorts-3d. Karakternya [tokoh kamu], ceritanya [ide kamu]. Bikin proposalnya dulu, jangan eksekusi sebelum gue acc.

## Izin

[MIT](LICENSE): boleh dipakai, diubah, dan dibagikan, asal teks lisensinya ikut. Kode dari project lain, avatar Roblox, dan suara punya
ketentuan sendiri; baca [NOTICE.md](NOTICE.md) sebelum membagikan atau memonetisasi hasilnya.
