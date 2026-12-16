#!/usr/bin/env python3

from alchemy.grimoire.light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list:
    return ["earth", "air", "fire", "water"]


def light_spell_record(name: str, ingred: str) -> str:
    val = validate_ingredients(ingred)
    if val == "VALID":
        return f"Spell Recorded: {name} - {val}"
    return f"Spell Rejected: {name} - {val}"
