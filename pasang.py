"""Pasang paket Komedi Shorts 3D ke folder project yang berisi town-engine.

    python pasang.py <folder project>            pasang
    python pasang.py <folder project> --cek      cuma lihat, tidak mengubah apa pun

Tujuh file engine diganti; aslinya disalin dulu ke town-engine/cadangan_paket. Kalau versi engine berbeda, tidak ada yang diubah.
"""
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def text(p):
    with open(p, encoding="utf-8", newline="") as fh:
        return fh.read().replace("\r\n", "\n")


def files(folder):
    for d, _, names in os.walk(folder):
        for n in sorted(names):
            if n.endswith((".py", ".json", ".md")):
                p = os.path.join(d, n)
                yield os.path.relpath(p, folder).replace(os.sep, "/"), p


def main():
    args = [a for a in sys.argv[1:] if a != "--cek"]
    if len(args) != 1:
        sys.exit(__doc__)
    check, root = "--cek" in sys.argv, os.path.abspath(args[0])
    engine = os.path.join(root, "town-engine")
    if not os.path.isfile(os.path.join(engine, "bounce", "run.py")):
        sys.exit("Tidak ada town-engine di " + root)
    with open(os.path.join(HERE, "engine-asli.json"), encoding="utf-8") as fh:
        asli = json.load(fh)
    todo, bad = [], []
    for rel, src in files(os.path.join(HERE, "engine")):
        dst = os.path.join(engine, rel)
        if os.path.exists(dst):
            if text(dst) == text(src):
                continue
            if hashlib.sha256(text(dst).encode()).hexdigest() != asli.get(rel):
                bad.append(rel)
        todo.append((src, dst, rel))
    if bad:
        sys.exit("Tidak ada yang diubah. File ini beda dari engine versi 709befb:\n  " + "\n  ".join(bad))
    for folder, target in (("skill", os.path.join(root, ".claude", "skills")), ("stories", os.path.join(root, "stories"))):
        for rel, src in files(os.path.join(HERE, folder)):
            dst = os.path.join(target, rel)
            if not os.path.exists(dst):                   # punya kamu tidak pernah ditimpa
                todo.append((src, dst, None))
    for src, dst, rel in todo:
        if check:
            print("ganti " if os.path.exists(dst) else "tambah", os.path.relpath(dst, root))
            continue
        if rel and os.path.exists(dst):
            keep = os.path.join(engine, "cadangan_paket", rel)
            if not os.path.exists(keep):
                os.makedirs(os.path.dirname(keep), exist_ok=True)
                shutil.copy2(dst, keep)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
    print("%d file %s." % (len(todo), "akan berubah" if check else "terpasang"))


if __name__ == "__main__":
    main()
