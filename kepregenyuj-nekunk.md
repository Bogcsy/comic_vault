# ComicVault – Képregény-nyilvántartó

## 1. A program rövid bemutatása:
A **ComicVault** egy Python nyelven készült, konzolos képregény-nyilvántartó alkalmazás. A program segít rendszerezni a saját képregénygyűjteményünket: nyilvántarthatjuk, milyen füzeteink vannak, és melyeket olvastuk már el. A program az adatokat **CSV fájlban** tárolja, így azok újraindítás után is megmaradnak.

---

## 2. Tervezet és funkciók:

- **Gyűjtemény megtekintése:** Az összes rögzített képregény kiírása egymás alá.
- **Új képregény hozzáadása:** Új füzet felvétele (cím, lapszám, kiadó, olvasott-e).
- **Képregény törlése:** Meglévő képregény törlése a listából sorszám vagy cím alapján.
- **Keresés cím alapján:** Egy adott képregény megkeresése a cím beírásával.
- **Egyszerű összesítő:** Kiírja, hogy összesen hány képregény van a gyűjteményben, és ebből hányat olvastunk már el.
- **Fájlkezelés:** Automatikus betöltés és mentés `kepregenyek.csv` fájlba.

---

## 3. Adatszerkezet és fájlformátum:

### Programon belüli tárolás
A program a képregényeket egy listában tárolja, ahol minden egyes képregény egy szótár:
#Példa:
```python
{
    "cim": "Pókember",
    "szam": 1,
    "kiado": "Marvel",
    "olvasott": "igen"
}
```

### Fájlban történő tárolás: 

#Példa: 
```text(csv)
cim;szam;kiado;olvasott
Pókember;1;Marvel;igen
Batman;14;DC;nem
```

## 4. A program moduljai:
(Modul neve, felelős feladata és függvényei) 

 main.py`: Tag A : Budai Boglárka  Feladat: A főprogram. Kezeli a főmenüt (`while` ciklus), bekéri a felhasználótól a választásokat és az új képregények adatait. 
 fajlkezelo.py Tag A: Budai Boglárka Feladat:  Az adatok CSV fájlba mentését (`mentes()`) és beolvasását (`betoltes()`) végzi (`open`, `split`, `strip` használatával).
 kepregeny_kezelo.py Tag B: Eisenbacher Erika Feladat: A gyűjtemény kezelését végző függvényeket tartalmazza: `listazas()`, `hozzaadas()`, `torles()`, `kereses()`, `osszesites()`. 

## 5. Csapattagok
Tag A: Budai Boglárka (GitHub név: Bogcsy) – Menürendszer és CSV fájlkezelés
Tag B: Eisenbacher Erika (GitHub név: erikaeisenbacher) – Listaműveletek, keresés és összesítő

