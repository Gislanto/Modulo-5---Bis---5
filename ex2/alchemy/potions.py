#!/usr/bin/env python3
from elements import create_fire, create_water
from .elements import create_air, create_earth


def healing_potion() -> str:
    s = "Healing Potion Brewed With "
    t = create_earth()
    q = create_air()
    return f"{s}{t} and {q} "


def strength_potion() -> str:
    s = "Strength Potion Brewed With "
    t = create_fire()
    q = create_water()
    return f"{s}{t} and {q}"
