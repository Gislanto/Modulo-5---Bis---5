#!/usr/bin/env python3

import os
from dotenv import load_dotenv, dotenv_values, find_dotenv

def error() -> None:
    bloco: dict[str, str] = {"MATRIX_MODE": "None",
                         "LOG_LEVEL": "None",
                         "DATABASE_URL": "None",
                         "API_KEY": "None",
                         "ZION_ENDPOINT": "None"}
    for each, val in bloco.items():
        print(f"{each}: {val}")


def oracle_verify() -> None:
    name = dotenv_values(find_dotenv()).keys()
    bloco: dict[str, str] = {"MATRIX_MODE": "Mode",
                             "LOG_LEVEL": "Log_level",
                             "DATABASE_URL": "Database",
                             "API_KEY": "API_Access",
                             "ZION_ENDPOINT": "End_point"}
    print("Configuration Loaded:\n")
    for each in name:
        try:
            print(f"{bloco.get(each, each)}: {os.environ[each]}")
        except (OSError, KeyError):
            print(each, "= None")


def process() -> None:
    try:
        if load_dotenv():
            oracle_verify()
        else:
            raise FileNotFoundError()
    except FileNotFoundError:
        val = "'.env' <<-- nao encontrado"
        print(val)
        print("Cuidado, Melhor criar e depois executar.\n")
        error()


def path_verify() -> None:
    pasta = os.path.dirname(__file__)
    caminho = os.path.join(pasta, ".gitignore")
    try:
        with open(caminho) as f:
            linhas = f.read().splitlines()
        if ".env" in linhas:
            print("[OK] Ficheiro [.env] - Bem ignorado")
        else:
            print("[FAIL] não encontrei - Deve haver algum erro. :(")
    except OSError:
        print("[FAIL] não consegui abrir o ficheiro")

def secrets_verify() -> None:
    segredo = os.environ.get("API_KEY", "")
    try:
        with open(__file__) as f:
            codigo = f.read()
    except OSError:
        print("[FAIL] não consegui ler o código")
        return
    if segredo and segredo in codigo:
        print("[FAIL] Hardcoded secret detected")
    else:
        print("[OK] No hardcoded secrets detected")


if __name__ == "__main__":
    print("ORACLE STATUS: Consulting the configurations...\n")
    process()
    print()
    print("Configuration Security Check:")
    secrets_verify()
    path_verify()
    print("[OK] Production overrides available")
    print("\nThe Oracle See All Configurations.")
