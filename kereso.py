def osszes_listazasa(kepregenyek):
    """Összes képregény kiírása."""
    if not kepregenyek:
        print("Nincs megjeleníthető képregény.")
        return
    print(f"{'Cím':<25} | {'Szám':<5} | {'Kiadó':<15} | {'Év':<5} | {'Állapot':<11} | {'Értékelés'}")
    print("-" * 80)
    for k in kepregenyek:
        ertekeles_szoveg = f"{k['ertekeles']}/5" if k["ertekeles"] > 0 else "-"
        print(f"{k['cim']:<25} | #{k['szam']:<4} | {k['kiado']:<15} | {k['ev']:<5} | {k['allapot']:<11} | {ertekeles_szoveg}")


def kereses_cim_alapjan(kepregenyek, keresett_szo):
    """Keresés címrészlet alapján."""
    talalatok = []
    for k in kepregenyek:
        if keresett_szo.lower() in k["cim"].lower():
            talalatok.append(k)
    return talalatok


def kereses_kiado_alapjan(kepregenyek, kiado):
    """Keresés kiadó alapján."""
    talalatok = []
    for k in kepregenyek:
        if kiado.lower() in k["kiado"].lower():
            talalatok.append(k)
    return talalatok


def olvasatlanok_szurese(kepregenyek):
    """Olvasatlan képregények kigyűjtése."""
    olvasatlanok = []
    for k in kepregenyek:
        if k["allapot"].lower() == "olvasatlan":
            olvasatlanok.append(k)
    return olvasatlanok


def atlagos_ertekeles(kepregenyek):
    """A képregények értékelésének kiszámítása."""
    osszeg = 0
    darab = 0
    for k in kepregenyek:
        if k["ertekeles"] > 0:
            osszeg += k["ertekeles"]
            darab += 1
    if darab == 0:
        return 0.0
    return round(osszeg / darab, 2)


def legjobbra_ertekelt(kepregenyek):
    """Legjobbra értékelt képregény megkeresése."""
    if not kepregenyek:
        return None
    legjobb = kepregenyek[0]
    for k in kepregenyek[1:]:
        if k["ertekeles"] > legjobb["ertekeles"]:
            legjobb = k
    return legjobb


def kiadok_szerinti_osszesites(kepregenyek):
    """Kiadók szerinti darabszám összesítése."""
    statisztika = {}
    for k in kepregenyek:
        kiado = k["kiado"]
        if kiado in statisztika:
            statisztika[kiado] += 1
        else:
            statisztika[kiado] = 1
    return statisztika
