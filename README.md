# comic_vault
Ez egy képregény nyilvántartó: A **ComicVault** egy Python nyelven készült, konzolos képregény-nyilvántartó alkalmazás. A program segít rendszerezni a saját képregénygyűjteményünket: nyilvántarthatjuk, milyen füzeteink vannak, és melyeket olvastuk már el. A program az adatokat **CSV fájlban** tárolja, így azok újraindítás után is megmaradnak.

## Funkciók
- Új képregény hozzáadása a gyűjteményhez
- Meglévő képregény olvasottsági állapotának és értékelésének módosítása
- Képregény törlése cím és lapszám alapján
- A teljes gyűjtemény átlátható listázása
- Keresés címrészlet vagy kiadó alapján
- Olvasatlan képregények szűrése
- Statisztikák: értékelés, legjobbra értékelt képregény, kiadók szerinti darabszám

## Adatszerkezet (`kepregenyek.csv`)
Az adatokat pontosvesszővel (`;`) elválasztott CSV fájl tárolja a következő oszlopokkal:
`cim;szam;kiado;ev;allapot;ertekeles`

## Modulok

### `kezelo.py`
A képregénylista módosításáért felelős modul:
- `uj_kepregeny(kepregenyek, cim, szam, kiado, ev, allapot, ertekeles)` – Új képregény hozzáadása a listához.
- `allapot_modositasa(kepregenyek, cim, uj_allapot, uj_ertekeles=None)` – Meglévő képregény állapotának és értékelésének frissítése.
- `kepregeny_torlese(kepregenyek, cim, szam)` – Képregény eltávolítása cím és lapszám alapján.

### `kereso.py`
A megjelenítésért, keresésért és statisztikákért felelős modul:
- `osszes_listazasa(kepregenyek)` – A képregények kiírása a konzolra.
- `kereses_cim_alapjan(kepregenyek, keresett_szo)` – Keresés címrészlet alapján (kis- és nagybetű függetlenül).
- `kereses_kiado_alapjan(kepregenyek, kiado)` – Szűrés kiadó neve alapján.
- `olvasatlanok_szurese(kepregenyek)` – Az olvasatlan képregények kigyűjtése.
- `atlagos_ertekeles(kepregenyek)` – A képregények értékelésének kiszámítása.
- `legjobbra_ertekelt(kepregenyek)` – A legjobbra értékelt képregény megkeresése.
- `kiadok_szerinti_osszesites(kepregenyek)` – Kiadónkénti darabszám összesítése.