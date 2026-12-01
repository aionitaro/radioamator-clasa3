E={}
PR="""Noțiunea: n rezistoare identice R legate în paralel dau o rezistență totală R/n, mai mică decât fiecare. De aici rezultă R = R_total × n. Sarcinile artificiale se fac din mai multe rezistoare în paralel ca să suporte o putere mai mare (puterea se împarte între ele)."""
E['01B31J']=PR+"\nCalcul: R = 75 Ω × 8 = 600 Ω."
E['02B31J']=PR+"\nCalcul: R = 50 Ω × 8 = 400 Ω."
E['03B31J']=PR+"\nCalcul: R = 75 Ω × 6 = 450 Ω."
E['04B31J']=PR+"\nCalcul: R = 50 Ω × 6 = 300 Ω."
E['09B31K']="""Noțiunea: în curent alternativ, tensiunile pe bobină (U_L) și pe condensator (U_C) sunt în opoziție: una „împinge” când cealaltă „trage”. De aceea se scad, nu se adună. Tensiunea pe rezistență este decalată cu 90° față de ele.
Formula: U = √(U_R² + (U_L − U_C)²).
Calcul: U_L − U_C = 300 − 300 = 0, deci U = √(50²) = 50 V.
Observație: circuitul este la rezonanță. Pe bobină și pe condensator pot apărea tensiuni mult mai mari decât tensiunea sursei. Capcana este să aduni 300 + 300 + 50 = 650 V."""
DIV="""Cum citești figura: sursa U alimentează în serie potențiometrul rp, rezistorul r și ampermetrul A. Voltmetrul V1 măsoară tensiunea pe rp, iar V2 pe r. Raționamentul are trei pași:
1. Curentul: I = U / (rp + r). Dacă rezistența totală crește, curentul (A) scade, și invers.
2. V2 = I · r, adică tensiunea pe rezistorul fix.
3. V1 = U − V2, pentru că cele două tensiuni însumate dau mereu U."""
E['22B31M']=DIV+"\nAici rp crește, deci rezistența totală crește și A scade. V2 = I·r scade (I mai mic, r neschimbat). V1 = U − V2 crește. Răspunsul este 1."
E['23B31M']=DIV+"\nAici rp scade, deci rezistența totală scade și A crește. V2 = I·r crește. V1 = U − V2 scade. Răspunsul este 4."
E['24B31M']=DIV+"\nAici r scade, deci rezistența totală scade și A crește. Pe rp, care a rămas neschimbat, V1 = I·rp crește. V2 = U − V1 scade. Răspunsul este 3."
E['25B31M']=DIV+"\nAici r crește, deci A scade. V1 = I·rp scade. V2 = U − V1 crește. Răspunsul este 2."
CAP="""Regulile pentru condensatoare (sunt inverse față de rezistoare):
• În paralel, capacitățile se adună: C = C1 + C2.
• În serie: 1/C = 1/C1 + 1/C2. Două condensatoare egale în serie dau jumătate din valoare (100 pF în serie cu 100 pF = 50 pF).
Metoda: pornești de la capătul cel mai îndepărtat de bornele A–B și reduci circuitul pas cu pas. Liniile fără componente sunt fire: toate punctele unite de un fir sunt același nod."""
E['29B31']=CAP+"""
Pas 1: 100 pF (dreapta) în serie cu 100 pF (sus, al doilea) dau 50 pF.
Pas 2: aceste 50 pF sunt în paralel cu 50 pF (vertical), deci 100 pF.
Pas 3: în serie cu primul de 100 pF, rezultă 50 pF."""
E['28B31']=CAP+"""
Circuitul este o „scară” care se repetă. Pornind din dreapta: 100 pF în serie cu 100 pF dau 50 pF, iar în paralel cu 50 pF rezultă 100 pF. Repeți același pas de încă două ori și obții tot 100 pF. La final, 100 pF (primul de sus) în serie cu 100 pF dau 50 pF."""
E['26B31']=CAP+"""
Identifică nodurile: A, nodul de sus dintre cele două de 100 pF (n1), nodul din dreapta sus (n2), B (stânga jos, unde începe primul 50 pF oblic) și nodul de jos din dreapta lui 100 pF (n3). Firele oblice fără condensator duc la n3, la fel și capătul de jos al condensatorului vertical.
Pas 1: între n2 și n3 sunt două condensatoare de 50 pF (cel oblic din dreapta și cel vertical) în paralel, deci 100 pF.
Pas 2: 100 pF (n1–n2) în serie cu acești 100 pF dau 50 pF, care sunt în paralel cu 50 pF (n1–n3). Între n1 și n3 rezultă 100 pF.
Pas 3: între n3 și B este 100 pF (jos). În serie cu cei 100 pF de la pasul 2 rezultă 50 pF, care sunt în paralel cu 50 pF (B–n1). Între n1 și B rezultă 100 pF.
Pas 4: 100 pF (A–n1) în serie cu 100 pF dau 50 pF.
(Rezolvare reconstruită de Claude din figură.)"""
E['27B31']=CAP+"""
Truc: cele două „X”-uri sunt fire, nu condensatoare. Urmărește-le: ele leagă nodul din mijloc de jos de A, iar nodul din mijloc de sus de B. Dacă urmărești și restul firelor, fiecare dintre cele 5 condensatoare de 10 pF ajunge să aibă un capăt la A și celălalt la B, deci toate sunt în paralel.
Calcul: 5 × 10 pF = 50 pF.
(Rezolvare reconstruită de Claude din figură.)"""
E['30B31']=CAP+"""
Firele dreptunghiulare de sus leagă între ele capetele alternative ale celor 4 condensatoare de 25 pF: toate patru ajung între A și nodul M de jos al „parantezei”. Fiind în paralel, dau 4 × 25 = 100 pF între A și M.
Din M, 100 pF merg la B. În serie: 100 pF și 100 pF dau 50 pF între A și B.
Condensatorul de 50 pF din dreapta este legat direct între A (prin fir) și B, deci în paralel: 50 + 50 = 100 pF.
(Rezolvare reconstruită de Claude din figură.)"""
E['31B31']=CAP+"""
La fel ca la figura cu 25 pF: firele leagă cele 4 condensatoare de 20 pF astfel încât fiecare ajunge între A și B. Aici „paranteza” de jos merge direct la B, fără condensator. Condensatorul de 20 pF din dreapta este și el între A și B.
Calcul: 5 × 20 pF = 100 pF.
(Rezolvare reconstruită de Claude din figură.)"""
