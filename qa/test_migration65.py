"""Regression for DOT #65. Run from repository root with Python 3."""
from pathlib import Path
import re
import textwrap

def load_function(path, name):
    source = Path(path).read_text(encoding="utf-8")
    match = re.search(r"^    def " + name + r"\(.*?\):.*?(?=^    def |^\S|\Z)", source, re.M | re.S)
    exec(textwrap.dedent(match.group()), globals())

for name in ("compact_arch_vec171", "_remap_legacy_wish18", "migrate171"):
    load_function("game/wardrobe171.rpy", name)
load_function("game/logic9.rpy", "ensure_inclinations9")

arch_names = types_ru = marks15 = range(8)
items9 = [range(8), range(8)]
paths18 = range(23)
initial_wear171 = ()
filter15 = wish18 = recent18 = -1
persona = 3
for count in (8, 10):
    valid = list(range(8)) if count == 8 else [0,1,2,3,4,5,8,9]
    for a in range(-2,11):
        for b in range(-2,11):
            inclinations = list(range(count))
            wardrobe9 = [a,b]
            past9 = [tuple(inclinations)]
            log9 = []
            expected = [valid.index(i) if i in valid else -1 for i in wardrobe9]
            for repeat in range(2):
                migrate171()
                assert wardrobe9 == expected, (count,a,b,repeat,wardrobe9)
                assert inclinations == valid and past9 == [tuple(valid)]
print("338 migration cases passed twice")
