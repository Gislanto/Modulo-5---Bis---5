#!/usr/bin/env python3

from alchemy.grimoire.light_spellbook import light_spell_allowed_ingredients

def validate_ingredients(ingred: str) -> str:
    magic = light_spell_allowed_ingredients()
    if any(item in ingred.lower() for item in magic):
        return "VALID"
    else:
        return "INVALID"
