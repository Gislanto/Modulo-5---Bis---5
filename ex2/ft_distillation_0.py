#!/usr/bin/env python3

from alchemy.potions import healing_potion, strength_potion

if __name__ == "__main__":
    print("==== Distillation 0 ====")
    print("Direct Access to Alchemy/potions.py")
    print(f"Testing Strength_potion: {strength_potion()}")
    print(f"Testing Healing_potion: {healing_potion()}")
