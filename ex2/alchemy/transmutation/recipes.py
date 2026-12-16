#!/usr/bin/env python3

from alchemy.potions import strength_potion
from alchemy.elements import create_air
from elements import create_fire


def lead_to_gold() -> str:
    s = "Recipe Transmuting Lead To Gold: brew "
    p = create_air()
    t = strength_potion()
    q = create_fire()
    return f"{s}'{p}' and '{t}' mixed with '{q}'"
