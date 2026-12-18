#!/usr/bin/env python3

from alchemy.grimoire.light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(name: str, ingred: str) -> str:
    result = validate_ingredients(ingred)
    if result.endswith("- VALID"):
        return f"Spell recorded: {name} ({result})"
    return f"Spell rejected: {name} ({result})"
