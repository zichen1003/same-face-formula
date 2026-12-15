# SPDX-License-Identifier: MIT
import os

ENTRY = """SAME FACE: copy locks; vary [slots].
FACE Mara Venn,34: oval, square jaw, high cheekbones; wide almond hazel eyes, left gold-flecked; straight low brows; narrow nose, upturned tip; thin upper/full lower lip; left-cheek mole, no cleft; olive skin, pores/fine lines; black centre part, widow's peak, collarbone hair. No age/slim/beautify/mirror.
STYLE+LIGHT: photoreal 85mm f/2.8; teal shadows/amber highlights, matte skin, 35mm grain; key softbox left 45° 5600K, cool rim right, 3:1 fill, deep shadow; no neon/CGI gloss.
TEMPLATE: [FACE]+[STYLE+LIGHT]+[scene=rain tram stop]+[pose=3/4, eyes to lens]+[wardrobe=trench/knit]+[camera=waist-up]+'identical Mara'
3 SCENES: 1 dawn market/oranges; 2 night library/reading, lamp only; 3 windy cliff, hair back, mole fixed.
CHECK pass/fail: mole left? eye/brow/nose/lip exact? part/hairline same? key left/rim right/5600K/teal-amber? pores+grain, not plastic? 5 fingers, no text. Fail: reroll, change scene/pose only. Swap FACE=reuse.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
