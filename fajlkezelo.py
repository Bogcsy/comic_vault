import os

FAJLNEV = os.path.join(os.path.dirname(__file__), "kepregenyek.csv")


def adatok_betoltese():
    kepregenyek = []
    if not os.path.exists(FAJLNEV):
        return kepregenyek

    try:
        with open(FAJLNEV, "r", encoding="utf-8") as fajl:
            for sor in fajl:
                sor = sor.strip()
                if not sor:
                    continue
                adatok = sor.split(";")
                if len(adatok) == 6:
                    kepregeny = {
                        "cim": adatok[0],
                        "szam": int(adatok[1]),
                        "kiado": adatok[2],
                        "ev": int(adatok[3]),
                        "allapot": adatok[4],
                        "ertekeles": int(adatok[5])
                    }
                    kepregenyek.append(kepregeny)
    except (IOError, ValueError):
        print("Figyelmeztetés: Hiba történt a fájl beolvasásakor. ")

    return kepregenyek


def adatok_mentese(kepregenyek):
    try:
        with open(FAJLNEV, "w", encoding="utf-8") as fajl:
            for k in kepregenyek:
                sor = f"{k['cim']};{k['szam']};{k['kiado']};{k['ev']};{k['allapot']};{k['ertekeles']}\n"
                fajl.write(sor)
    except IOError as e:
        print(f"Hiba történt a mentés során: {e}")
