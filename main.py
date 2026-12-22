import fajlkezelo
import kezelo
import kereso

def szam_bekerese(uzenet, min_ertek=None, max_ertek=None):
    while True:
        try:
            ertek = int(input(uzenet))
            if min_ertek is not None and ertek < min_ertek:
                print(f"Hiba: Az érték nem lehet kisebb, mint {min_ertek}!")
                continue
            if max_ertek is not None and ertek > max_ertek:
                print(f"Hiba: Az érték nem lehet nagyobb, mint {max_ertek}!")
                continue
            return ertek
        except ValueError:
            print("Hiba: Kérlek, érvényes egész számot adj meg!")

def uresseg_ellenorzese(uzenet):
    while True:
        szoveg = input(uzenet).strip()
        if not szoveg:
            print("Hiba: Ez a mező nem maradhat üresen!")
            continue
        if ";" in szoveg:
            print("Hiba: A szöveg nem tartalmazhat pontosvesszőt (;)!")
            continue
        return szoveg

def uj_kepregeny_bekerese():
    print("\n--- Új képregény rögzítése ---")
    cim = uresseg_ellenorzese("Cím: ")
    szam = szam_bekerese("Lapszám: ", min_ertek=1)
    kiado = uresseg_ellenorzese("Kiadó (pl. Marvel, DC): ")
    ev = szam_bekerese("Megjelenési év: ", min_ertek=1900, max_ertek=2030)

    while True:
        allapot = input("Állapot (olvasott / olvasatlan): ").strip().lower()
        if allapot in ["olvasott", "olvasatlan"]:
            break
        print("Hiba: Csak 'olvasott' vagy 'olvasatlan' értéket adhatsz meg!")

    ertekeles = szam_bekerese("Értékelés (1–5): ", min_ertek=1, max_ertek=5)

    return {
        "cim": cim,
        "szam": szam,
        "kiado": kiado,
        "ev": ev,
        "allapot": allapot,
        "ertekeles": ertekeles
    }

def menu_megjelenitese():
    print("\n" + "=" * 40)
    print("   COMICVAULT – KÉPREGÉNY NYILVÁNTARTÓ")
    print("=" * 40)
    print("1. Összes képregény listázása")
    print("2. Új képregény rögzítése")
    print("3. Képregény állapotának/értékelésének módosítása")
    print("4. Képregény törlése")
    print("5. Keresés cím alapján")
    print("6. Szűrés olvasatlan példányokra")
    print("7. Szűrés kiadó szerint")
    print("8. Statisztikák megtekintése")
    print("0. Kilépés és mentés")
    print("=" * 40)

def statisztikak_kiirasa(kepregenyek):
    """Összesíti és kiírja a kereso.py statisztikai függvényeinek eredményeit."""
    print("\n--- STATISZTIKÁK ---")
    if not kepregenyek:
        print("Nincs elég adat a statisztikához.")
        return

    osszes = len(kepregenyek)
    olvasatlanok = len(kereso.olvasatlanok_szurese(kepregenyek))
    olvasottak = osszes - olvasatlanok
    atlag = kereso.atlagos_ertekeles(kepregenyek)
    legjobb = kereso.legjobbra_ertekelt(kepregenyek)
    kiadok = kereso.kiadok_szerinti_osszesites(kepregenyek)

    print(f"Összes képregény: {osszes} db")
    print(f"Olvasott: {olvasottak} db | Olvasatlan: {olvasatlanok} db")
    print(f"Átlagos értékelés: {atlag} / 5")
    if legjobb:
        print(f"Legjobbra értékelt: {legjobb['cim']} #{legjobb['szam']} ({legjobb['ertekeles']}/5)")
    print("Megoszlás kiadónként:")
    for kiado, db in kiadok.items():
        print(f"  - {kiado}: {db} db")

def main():
    kepregenyek = fajlkezelo.adatok_betoltese()
    print(f"Sikeres betöltés! Jelenleg {len(kepregenyek)} képregény van a gyűjteményben.")

    while True:
        menu_megjelenitese()
        valasztas = input("Válassz egy menüpontot (0-8): ").strip()

        if valasztas == "1":
            print()
            kereso.osszes_listazasa(kepregenyek)

        elif valasztas == "2":
            uj_adat = uj_kepregeny_bekerese()
            kezelo.uj_kepregeny(
                kepregenyek,
                uj_adat["cim"],
                uj_adat["szam"],
                uj_adat["kiado"],
                uj_adat["ev"],
                uj_adat["allapot"],
                uj_adat["ertekeles"]
            )
            fajlkezelo.adatok_mentese(kepregenyek)
            print("Képregény sikeresen rögzítve!")

        elif valasztas == "3":
            cim = uresseg_ellenorzese("Melyik képregény adatait módosítod (cím): ")
            while True:
                uj_allapot = input("Új állapot (olvasott / olvasatlan): ").strip().lower()
                if uj_allapot in ["olvasott", "olvasatlan"]:
                    break
                print("Hiba: Csak 'olvasott' vagy 'olvasatlan' értéket adhatsz meg!")

            uj_ert_input = input("Új értékelés (1-5, vagy nyomj Entert, ha nem változik): ").strip()
            uj_ertekeles = None
            if uj_ert_input:
                try:
                    szam_ert = int(uj_ert_input)
                    if 1 <= szam_ert <= 5:
                        uj_ertekeles = szam_ert
                    else:
                        print("Érvénytelen értékelés (1-5 között lehet), így az értékelés változatlan marad.")
                except ValueError:
                    print("Nem számot adtál meg, így az értékelés változatlan marad.")

            siker = kezelo.allapot_modositasa(kepregenyek, cim, uj_allapot, uj_ertekeles)
            if siker:
                fajlkezelo.adatok_mentese(kepregenyek)
                print("Sikeres módosítás!")
            else:
                print("Nem található ilyen című képregény a gyűjteményben.")

        elif valasztas == "4":
            cim = uresseg_ellenorzese("Törlendő képregény címe: ")
            szam = szam_bekerese("Törlendő képregény lapszáma: ", min_ertek=1)
            siker = kezelo.kepregeny_torlese(kepregenyek, cim, szam)
            if siker:
                fajlkezelo.adatok_mentese(kepregenyek)
                print("Képregény sikeresen törölve!")
            else:
                print("Nem található képregény ezzel a címmel és lapszámmal.")

        elif valasztas == "5":
            keresett_szoveg = uresseg_ellenorzese("Add meg a keresett címet (vagy részletét): ")
            talalatok = kereso.kereses_cim_alapjan(kepregenyek, keresett_szoveg)
            print("\n--- Keresés eredménye ---")
            kereso.osszes_listazasa(talalatok)

        elif valasztas == "6":
            olvasatlanok = kereso.olvasatlanok_szurese(kepregenyek)
            print("\n--- Olvasatlan képregények ---")
            kereso.osszes_listazasa(olvasatlanok)

        elif valasztas == "7":
            keresett_kiado = uresseg_ellenorzese("Add meg a kiadó nevét (pl. Marvel, DC): ")
            talalatok = kereso.kereses_kiado_alapjan(kepregenyek, keresett_kiado)
            print(f"\n--- {keresett_kiado} kiadványai ---")
            kereso.osszes_listazasa(talalatok)

        elif valasztas == "8":
            statisztikak_kiirasa(kepregenyek)

        elif valasztas == "0":
            fajlkezelo.adatok_mentese(kepregenyek)
            print("Adatok elmentve. Viszlát!")
            break

        else:
            print("Érvénytelen választás! Kérlek, 0 és 8 közötti számot adj meg.")

if __name__ == "__main__":
    main()