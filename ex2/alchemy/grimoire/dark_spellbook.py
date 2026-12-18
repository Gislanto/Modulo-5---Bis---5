#!/usr/bin/env python3

from alchemy.grimoire.dark_validator import dark_validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_recorded(name: str, ingred: str) -> str:
    val = dark_validate_ingredients(ingred)
    if val == "VALID":
        return "VALID"
    return "INVALID"
