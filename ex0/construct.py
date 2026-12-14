#!/usr/bin/env python3

import sys
import site

print("\n ========== Status Laboratorio ========== ")
print("Current Python: ", end="")
print(sys.executable)
name = sys.prefix.split("/")[-1]
if sys.prefix != sys.base_prefix:
    print("Virtual Enviroment: ", end="")
    print(name)
    print(f"Enviroment Path: {sys.prefix}")
    print(f"""Sucess: You are Working in an Isolated environment!
Safe to Install Reagents Without Affecting The Global System.

Reagent Install  Path:
{site.getsitepackages()[0]}""")
else:
    print("""\nVirtual Enviroment: None detected\n
Warning: You are in the Global Enviroment!
Every Reagent you Install Here Leaks Into the Whole System\n
To Seal the Laboratory, Run:
Python3 -m venv #name_example
Source #name_example/bin/activate -> This On Unix [Ok]
#name_example\\Scripts\\activate -> This On Windows [Ok]
\nThen Run This Program Again""")
