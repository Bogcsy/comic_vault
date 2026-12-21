def uj_kepregeny(kepregenyek, cim, szam, kiado, ev, allapot, ertekeles):
    """Új képregény (szótár) hozzáadása a listához."""
    uj_elem = {
        "cim": cim,
        "szam": szam,
        "kiado": kiado,
        "ev": ev,
        "allapot": allapot,
        "ertekeles": ertekeles
    }
    kepregenyek.append(uj_elem)
    return uj_elem


def allapot_modositasa(kepregenyek, cim, uj_allapot, uj_ertekeles=None):
    """Meglévő képregény állapotának (és opcionálisan értékelésének) módosítása."""
    for kepregeny in kepregenyek:
        if kepregeny["cim"].lower() == cim.lower():
            kepregeny["allapot"] = uj_allapot
            if uj_ertekeles is not None:
                kepregeny["ertekeles"] = uj_ertekeles
            return True
    return False


def kepregeny_torlese(kepregenyek, cim, szam):
    """Meglévő képregény törlése cím és lapszám alapján."""
    for i, kepregeny in enumerate(kepregenyek):
        if kepregeny["cim"].lower() == cim.lower() and kepregeny["szam"] == szam:
            kepregenyek.pop(i)
            return True
    return False