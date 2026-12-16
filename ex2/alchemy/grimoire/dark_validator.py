#!/usr/bin/env python3

from alchemy.grimoire.dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingred: str) -> str:
    magic = dark_spell_allowed_ingredients()
    if any(item in ingred.lower() for item in magic):
        return "VALID"
    return "INVALID"
