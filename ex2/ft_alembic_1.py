#!/usr/bin/env python3

from alchemy.elements import create_earth, create_air

if __name__ == "__main__":
    print("==== Alembic 1 ====")
    print("Accessing the Alchemy Module Using 'import alchemy' ")
    print(f"Testing Create_air: {create_air()}")
    print("Now Show That Not All Functions Can Be Reached")
    print("This Will Raise An Exception!")
    print("Testing The Hidden Create_earth: ", end="")
    print(f"{create_earth()}")
