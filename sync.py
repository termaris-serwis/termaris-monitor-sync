"""Synchronizacja odczytów z panelu Termaris Monitor do pliku CSV."""
import configparser
import csv
import time

import requests

konfig = configparser.ConfigParser()
konfig.read("config.ini", encoding="utf-8")


def zaloguj(sesja):
    p = konfig["portal"]
    odp = sesja.post(p["adres"] + "/", data={"login": p["login"], "haslo": p["haslo"]}, timeout=30)
    if "Nieprawidłowy" in odp.text:
        raise SystemExit("Logowanie do panelu nie powiodło się – sprawdź config.ini")


def pobierz_odczyty(sesja):
    # TODO: endpoint eksportu po migracji panelu (patrz dokumentacja w README)
    return []


def zapisz(odczyty):
    with open(konfig["eksport"]["plik"], "a", newline="", encoding="utf-8") as f:
        csv.writer(f, delimiter=";").writerows(odczyty)


if __name__ == "__main__":
    with requests.Session() as sesja:
        zaloguj(sesja)
        while True:
            zapisz(pobierz_odczyty(sesja))
            time.sleep(int(konfig["eksport"]["interwal_min"]) * 60)
