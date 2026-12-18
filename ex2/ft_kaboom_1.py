#!/usr/bin/env python3

from alchemy.grimoire.dark_spellbook import dark_spell_recorded

if __name__ == "__main__":
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now- THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    print(dark_spell_recorded("Forbidden", "blood"))
