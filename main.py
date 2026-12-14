"""The Product Photo Prompt Formula (under 120 words, template+example).

Craft notes: research on product-photo prompts converges on six
locked decisions — reference/product lock (shape, label, material
unchanged), shot angle, surface/set, three-point lighting with named
modifiers, lens+aperture (85-100mm, f/8-f/11 for catalog sharpness),
and composition/negative space — plus explicit negatives (no invented
text, no props, no watermark). The template below names every slot a
seller fills, defaults included, then one filled example on a small
product (amber dropper bottle) proves it end to end. Word count kept
under the 120 cap including the example. Deterministic text.
"""
import os

# Revision pass: every slot now carries a default in brackets, so a
# seller who changes nothing still gets a studio shot, and a seller
# who changes one slot knows exactly what they traded. The example
# mirrors the template slot for slot — same angle, same lens, same
# ratio — because a formula whose example wanders teaches nothing.
# Negatives kept explicit: invented label text is the classic AI
# product-photo failure, so the template forbids it by name.
ENTRY = (
    "FORMULA: \"Studio product photo of [PRODUCT: material, colour, "
    "finish], shape and label exactly as reference, [ANGLE: 45-degree "
    "hero] on [SURFACE: seamless matte backdrop], [KEY: large softbox "
    "front-left] + [RIM: strip light back-right] + soft contact "
    "shadow, [LENS: 100mm macro, f/8], [RATIO: 4:5, top third empty], "
    "true colour, no props, no invented text, no watermark.\" "
    "EXAMPLE: amber glass dropper bottle, matte black cap, 45-degree "
    "hero on warm beige seamless, softbox front-left, rim back-right, "
    "100mm f/8, 4:5 with empty top third."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
