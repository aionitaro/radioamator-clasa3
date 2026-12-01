# Site de exersare – radioamator clasa a III-a (CEPT Novice)

Site static, fără server. Deschide `index.html` direct în browser (funcționează și offline)
sau pune folderul pe orice hosting static (de ex. GitHub Pages).

## Conținut
- `data/bank.js` / `data/bank.json` – toate întrebările (aceleași date, două formate).
  - `rt` Electronică și radiotehnică: 342 întrebări A+B din lista ANCOM 09.02.2017 (cod, pagină).
  - `op` Reguli și proceduri de operare: 58 întrebări GENERATE din texte oficiale (sursa la fiecare).
  - `rg` Reglementări: 60 întrebări GENERATE din Decizia ANCOM 245/2017 și Legea 356/2018.
  - `pm` Protecția muncii: 46 întrebări GENERATE din „Ghid de protecția muncii pentru radioamatori” (radioclub YO3HEY,
    nu e document ANCOM), pe temele programei CEPT Novice cap. 10; la primul ajutor se indică și ghidurile ERC 2021.
    Întrebările și explicațiile sunt în `tools/explicatii/pm_e.py`.
- `data/img/` – figurile decupate din PDF-ul ANCOM.
- `data/radiotehnica.json`, `data/generate.json` – întrebările brute (fără explicații).
- `tools/parse.py` – extrage întrebările din PDF (pymupdf). `tools/gen.py` – întrebările generate.
- `tools/explicatii/*.py` – explicații pas cu pas pentru fiecare întrebare (noțiunea, calculul, de ce
  celelalte variante sunt greșite). **Sunt scrise de Claude pentru învățare și nu fac parte din lista oficială ANCOM.**
  Unde explicația se bazează pe interpretarea unei figuri, scrie asta explicit.
- `tools/build_bank.py` – reconstruiește `bank.js` și `bank.json` din fișierele de mai sus:
  `python3 tools/build_bank.py`

## Cum adaugi întrebări
În `bank.js`, la proba dorită, adaugă în `questions` obiecte de forma:
`{"id":"PM01","t":"Capitol","s":"","q":"Text?","o":["a","b","c","d"],"a":0,"img":[],"src":"Sursa, pagina","gen":false}`
(`a` = indexul răspunsului corect, de la 0). Copiază apoi conținutul și în `bank.json`.

Progresul se ține în `localStorage` (doar în browserul folosit).
