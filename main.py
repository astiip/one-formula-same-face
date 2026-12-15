# Mara stays Mara: paste the lock whole, change only the slots.
import os

ENTRY = """Steal this lock: paste it once and she stops turning into her own cousin every render.
FACE LOCK (verbatim): Mara Vell, 32, oval face, wide-set amber eyes, straight dark brows, long straight nose, full lower lip, chin dimple, scar on left cheekbone, center-parted black bob at jaw, warm olive skin, visible pores.
STYLE+LIGHT LOCK: matte gouache, dry-brush grain, palette teal/rust/cream only, warm key from camera-left 45 degrees, cool teal rim from right, soft shadows, no gloss.
TEMPLATE: [FACE LOCK]+[STYLE+LIGHT LOCK]+{scene}+{pose=three-quarter, chin level}+{wardrobe=rust coat}+{camera=50mm eye level}. Negative: no face drift, extra fingers, palette creep.
SCENES: 1) Rainy tram window, scar lit by warm key. 2) Dawn bakery, same amber eyes, teal rim. 3) Rooftop dusk, chin dimple, same palette and grain.
CHECK pass/fail: scar left? eyes wide-set? bob at jaw? key left, rim teal? palette locked? five fingers? Any fail: re-render, never edit the lock."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
