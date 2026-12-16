#!/usr/bin/env python3

from alchemy.grimoire import light_spellbook


def validate_ingredients(ingredients: str) -> str:
    allowed = light_spellbook.light_spell_allowed_ingredients()
    found = any(item in ingredients.lower() for item in allowed)
    status = "VALID" if found else "INVALID"
    return f"{ingredients} - {status}"
