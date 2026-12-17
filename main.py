"""Midnight Pantry Rescue: chili-crisp tuna rice with a jammy egg.

Writes one recipe card to /output/entry.txt. Deterministic, no network.
"""

import hashlib
import os
from pathlib import Path

EXPECTED_BYTES = 914
EXPECTED_SHA256 = "07dd1fe679843dfc70487aacc139fd215147aa849bbddfdc574c638554106889"

CARD = """\
CHILI-CRISP TUNA RICE, JAMMY EGG
Serves 1 | 10 minutes | one small pan, no shopping

Pantry: 150 g cooked rice (microwave pouch ok); one 145 g tin tuna in
oil, undrained; 1 egg; 80 g frozen peas; 2 spring onions, sliced.
Sauce, ratio 3:2:1:1 - 3 tsp soy, 2 tsp rice vinegar or lemon, 1 tsp
sesame oil, 1 tsp sugar. Plus 1-2 tsp chili crisp.

1. Boil the egg exactly 6 min 30 sec; cool in cold water, peel.
   Meanwhile microwave rice 2 min, or fry leftover rice 3 min.
2. Tip tuna with all its oil into a hot, dry pan. Leave untouched
   90 seconds so edges crisp, then break into chunks.
3. Add peas and onion; stir 1 min. Fold in rice and sauce; fry
   2 min until glossy and a few grains toast.
4. Bowl it, halve the egg on top, spoon chili crisp over.

Pro tip: never drain the tuna. Its oil is your frying fat and carries
the flavour; crisping before stirring stops it tasting like plain
canned fish on rice.
"""


def main() -> None:
    text = CARD
    assert 600 <= len(text) <= 1000, len(text)
    raw = text.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
