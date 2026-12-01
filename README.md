# Site de exersare – radioamator clasa a III-a (CEPT Novice)

Site static, fără server. Deschide `index.html` direct în browser (funcționează și offline)
sau pune folderul pe orice hosting static (de ex. GitHub Pages).

## Conținut
- `data/bank.js` / `data/bank.json` – toate întrebările (aceleași date, două formate).
  - `rt` Electronică și radiotehnică: 341 întrebări A+B din lista ANCOM 09.02.2017 (cod, pagină).
  - `op` Reguli și proceduri de operare: 58 întrebări GENERATE din texte oficiale (sursa la fiecare).
  - `rg` Reglementări: 60 întrebări GENERATE din Decizia ANCOM 245/2017 și Legea 356/2018.
  - `pm` Protecția muncii: goală (nu există sursă oficială în proiect).
- `data/img/` – figurile decupate din PDF-ul ANCOM.
- `tools/parse.py` – extrage întrebările din PDF (pymupdf). `tools/gen.py` – întrebările generate.

## Cum adaugi întrebări
În `bank.js`, la proba dorită, adaugă în `questions` obiecte de forma:
`{"id":"PM01","t":"Capitol","s":"","q":"Text?","o":["a","b","c","d"],"a":0,"img":[],"src":"Sursa, pagina","gen":false}`
(`a` = indexul răspunsului corect, de la 0). Copiază apoi conținutul și în `bank.json`.

Progresul se ține în `localStorage` (doar în browserul folosit).
