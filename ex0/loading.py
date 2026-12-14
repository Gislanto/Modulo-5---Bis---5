#!/usr/bin/env python3
import importlib

imp = [("pandas","Data manipulation ready"), ("numpy", "Numerical computation ready")]
for each, part in imp:
    try:
        pda = importlib.import_module(each)
        print()
        print("=" * 88)
        print("[OK] -> SUCESS, GREAT WORK :) ")
        print(f"[OK] {each} ({pda.__version__}) - {part}")
        print("""pip is just a package installer (it requires manual work),
    whereas Poetry is a complete manager that automates everything.

    ->> pip: Only installs and uninstalls libraries.
    It requires you to create and
    activate the virtual environment (venv)
    manually and update requirements.txt by hand.

    ->> Poetry: Creates the virtual environment automatically,
    installs packages, resolves version conflicts before
    installing, and locks the exact project versions in the
    """)
    except (ImportError, OSError) as e:
        print()
        print("=" * 88)
        print(f"**{e}**\n")
        print("[MISSING]")
        print("""\nCall a Programming Boy and Say him about that WARNIG\n
    Or You Can Also Solve, How?
    Let Me Help You...\n
    In Your Terminal, please pay attention...

    write this ->>>  pip install -r ex0/requirements.txt  <<<-

    and press [ENTER BUTTON]
    Or You Can Execute Also With the Poetry.

    write this ->>>  poetry install   <<<-
    """)
print("->>>>> ALL Reagents Present and Accounted For <<<<<-")