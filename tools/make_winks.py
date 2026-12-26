"""Finn's wink faces (assets/generated/faces/wink*.png), pieced together from the drawn expressions."""
import os
from PIL import Image
F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "generated", "faces")
o = lambda n: Image.open(os.path.join(F, n + ".png")).convert("RGBA")
X = 516                                                   # between the eyes
def mix(name, base, eye, mouth=None, side="r"):
    b, e = o(base), o(eye)
    box = (X, 0, 1024, 630) if side == "r" else (0, 0, X, 630)
    b.paste(e.crop(box), box[:2])
    if mouth:
        m = (0, 650, 1024, 1024)
        b.paste(o(mouth).crop(m), m[:2])
    b.save(os.path.join(F, name + ".png"))
mix("wink", "grin", "joy")                                # the perfect one
mix("wink_bad1", "shock", "pain", "pain")
mix("wink_bad2", "smug", "shock", "smug")
mix("wink_bad3", "happy", "pain", "dizzy")
