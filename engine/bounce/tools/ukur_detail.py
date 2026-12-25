"""How much of the picture is empty? Run from town-engine after a preview or final: python bounce/tools/ukur_detail.py <story> [more stories]

"polos%" is the share of the upper picture without any texture. Aim for 45 or less.
"""
import glob
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image

STORIES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "stories")


def m(f):
    a = np.asarray(Image.open(f).convert("RGB").resize((1080, 1920)), float)
    lum = a @ [.2126, .7152, .0722]
    up = lum[:int(lum.shape[0] * .7)]
    b = up[:up.shape[0] // 24 * 24].reshape(-1, 24, 45, 24).std(axis=(1, 3))
    return [100 * (b < 2.5).mean(), lum.std(), 100 * (lum < 40).mean(), 100 * (lum > 235).mean(), (a.max(2) - a.min(2)).mean()]


if len(sys.argv) < 2:
    sys.exit(__doc__)
print("%-12s %7s %7s %7s %7s %7s" % ("story", "polos%", "kontras", "gelap%", "silau%", "warna"))
for n in sys.argv[1:]:
    fs = next((x for x in (sorted(glob.glob("%s/%s/%s/frames/*.png" % (STORIES, n, k))) for k in ("final", "preview")) if x), None)
    if not fs:
        print(n, "has no frames yet")
        continue
    with ThreadPoolExecutor(8) as ex:
        print("%-12s " % n + " ".join("%7.1f" % x for x in np.mean(list(ex.map(m, fs[::24])), axis=0)))
