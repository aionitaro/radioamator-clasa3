E={}
OHM="Legea lui Ohm: I = U / R (curentul = tensiunea împărțită la rezistență). Unități: U în volți (V), R în ohmi (Ω), I în amperi (A). 1 kΩ = 1000 Ω, 1 mA = 0,001 A."
E['01A11']="""Noțiunea: un izolator (dielectric) nu lasă curentul să treacă. Dar dacă îl pui într-un câmp electric foarte puternic (tensiune mare pe o grosime mică), la un moment dat „cedează” și se străpunge.
De ce 3: rigiditatea dielectrică este exact câmpul electric maxim pe care îl suportă izolatorul fără să se străpungă (se măsoară în kV/mm).
De ce nu celelalte: sarcina, fluxul și inducția electrică sunt mărimi înrudite, dar definiția rigidității se referă la intensitatea câmpului electric."""
E['03A11']="""Noțiunea: în metale, o parte din electroni nu sunt legați de un anumit atom. Aceștia sunt „electroni liberi” și se pot mișca prin material.
De ce 1: un material este conductor tocmai pentru că are electroni liberi care se deplasează când aplici o tensiune.
De ce nu celelalte: varianta 2 descrie mai degrabă semiconductorii. Varianta 3 e greșită pentru că uleiurile minerale sunt izolatoare. Varianta 4 cade, fiindcă 1 e corectă."""
E['04B11L']=OHM+"""
Calcul: I = 15 V / 10 000 Ω = 0,0015 A = 1,5 mA.
Capcana: dacă uiți că 10 kΩ înseamnă 10 000 Ω, obții 1,5 A sau 150 mA."""
E['05B11L']=OHM+"""
Calcul: I = 15 V / 1000 Ω = 0,015 A = 15 mA."""
E['06B11']="""Noțiunea: tensiunea electrică (U, în volți) este „diferența de potențial” dintre două puncte. Ea este cea care „împinge” curentul prin conductor, așa cum diferența de nivel face apa să curgă.
De ce 3: definiția tensiunii electrice este exact diferența de potențial.
De ce nu celelalte: inducția electromagnetică e fenomenul apariției unei tensiuni într-un câmp magnetic variabil. Rezistivitatea e o proprietate a materialului. Tensiunea magnetomotoare ține de circuitele magnetice."""
E['07A11']="""Noțiunea: curentul electric (I, în amperi) este mișcarea ordonată a sarcinilor electrice. În conductoarele metalice, sarcinile care se mișcă sunt electronii liberi.
De ce 2: curentul înseamnă transportul electronilor liberi prin conductor.
De ce nu celelalte: varianta 1 definește tensiunea, nu curentul. Varianta 3 descrie capacitatea bateriei (în A·h)."""
E['08A11']="""Unitățile de bază: tensiunea se măsoară în volți (V), curentul în amperi (A), inductanța în henry (H) și capacitatea în farazi (F).
De ce 2: unitatea tensiunii este voltul."""
E['09A11']="""Noțiunea: puterea (P) arată cât de repede se consumă sau se produce energie. Se măsoară în wați (W): P = U · I.
De ce 2: în wați se măsoară puterea.
De ce nu celelalte: energia și lucrul mecanic se măsoară în jouli (J) sau în W·h. Capacitatea se măsoară în farazi."""
E['10B11']="""Noțiunea: energia = puterea × timpul (W = P · t). Dacă puterea e în wați și timpul în ore, energia iese în wați-oră (Wh).
Calcul: 200 W × 5 h = 1000 Wh = 1 kWh.
De ce nu celelalte: 2000 Wh e dublul valorii corecte, „Vah” nu este unitatea corectă aici, iar 437 J este mult prea puțin (1 kWh = 3 600 000 J)."""
E['21A11']="""Noțiunea: puterea disipată pe o rezistență este P = U² / R, deci puterea crește cu pătratul tensiunii.
Calcul: dacă U devine 2U, puterea devine (2U)²/R = 4·U²/R, adică de 4 ori mai mare.
Capcana: e tentant să alegi „de 2 ori”, dar dublarea tensiunii dublează și curentul, iar P = U · I crește de 2 × 2 = 4 ori."""
E['22A11']="""Noțiunea: P = U² / R. Cu tensiunea U constantă, puterea este invers proporțională cu R.
Calcul: dacă R devine 2R, puterea devine U²/(2R), adică jumătate.
Intuitiv: o rezistență mai mare lasă să treacă un curent mai mic, deci se încălzește mai puțin."""
BULB="""Noțiunea: becul și rezistența sunt în serie, deci prin amândouă trece același curent. Ca becul să meargă „nominal”, la bornele lui trebuie să fie exact tensiunea lui nominală, iar restul tensiunii sursei cade pe rezistență.
Pasul 1, curentul becului: I = P_bec / U_bec.
Pasul 2, tensiunea pe rezistență: U_R = U_sursă − U_bec."""
def bulbR(P,Ub,Us,ans):
    I=P/Ub; UR=Us-Ub
    return BULB+f"""
Calcul: I = {P} W / {Ub} V = {fmt(I)} A. U_R = {Us} − {Ub} = {UR} V. R = U_R / I = {UR} / {fmt(I)} = {fmt(UR/I)} Ω, deci răspunsul este {ans}."""
def bulbP(P,Ub,Us,ans):
    I=P/Ub; UR=Us-Ub
    return BULB+f"""
Pasul 3, puterea pe rezistență: P_R = U_R · I.
Calcul: I = {P} W / {Ub} V = {fmt(I)} A. U_R = {Us} − {Ub} = {UR} V. P_R = {UR} V × {fmt(I)} A = {fmt(UR*I)} W, deci răspunsul este {ans}."""
def fmt(x):
    s=('%.4f'%x).rstrip('0').rstrip('.'); return s.replace('.',',')
E['23B11K']=bulbR(100,100,200,'100 Ω')
E['24B11K']=bulbR(50,100,200,'200 Ω')
E['25B11K']=bulbR(200,100,200,'50 Ω')
E['28A11L']="""Noțiunea: puterea pe o rezistență se poate scrie P = I² · R, deci I = √(P / R).
Calcul: I = √(100 W / 100 Ω) = √1 = 1 A.
Verificare: 1² × 100 = 100 W."""
E['30B11L']="""Noțiunea: P = I² · R, deci I = √(P / R).
Calcul: I = √(5 / 500) = √0,01 = 0,1 A.
Verificare: 0,1² × 500 = 0,01 × 500 = 5 W."""
E['31B11L']="""Noțiunea: P = U² / R, deci U = √(P · R).
Calcul: U = √(100 × 100) = √10 000 = 100 V.
Verificare: 100² / 100 = 100 W."""
E['34A11M']=bulbP(100,100,200,'100 W')
E['35B11M']=bulbP(25,10,30,'50 W')
E['36B11M']=bulbP(100,100,300,'200 W')
E['37A11M']=bulbP(75,10,20,'75 W')
E['38B11M']=bulbP(10,10,60,'50 W')
PAR="""Noțiunea: elementele legate în paralel au aceeași tensiune la borne, oricum ar fi sursa (ideală sau cu rezistență internă). Pentru fiecare, P = U² / R, deci puterile sunt invers proporționale cu rezistențele: P2 / P1 = R1 / R2.
Rezistența internă a sursei este o informație care te poate încurca: ea schimbă tensiunea comună, dar nu și raportul dintre puteri."""
E['39B11M']=PAR+"\nCalcul: P2 = P1 · R1 / R2 = 10 W × 10 / 50 = 2 W."
E['40B11M']=PAR+"\nCalcul: P2 = 10 W × 10 / 20 = 5 W."
E['43B11M']=PAR+"\nCalcul: P2 = 1 W × 100 / 50 = 2 W."
E['44A11']="""Noțiunea: dacă tensiunea aplicată pe un izolator crește peste o anumită limită, izolatorul se „rupe” electric și începe să conducă. Aceasta este străpungerea.
De ce 3: cea mai mică tensiune la care se întâmplă asta se numește tensiune de străpungere.
De ce nu celelalte: tensiunea de avalanșă și tensiunea Zener țin de joncțiunile semiconductoare (diode). Tensiunea anodică este tensiunea de alimentare a unui tub electronic."""
CUR="""Noțiunea: în paralel, tensiunea este aceeași pe ambele rezistențe: U = I1 · R1 = I2 · R2. De aici rezultă I2 = I1 · R1 / R2, adică prin rezistența mai mică trece curentul mai mare."""
E['45B11N']=CUR+"\nCalcul: U = 0,1 × 100 = 10 V. I2 = 10 / 50 = 0,2 A."
E['46B11N']=CUR+"\nCalcul: U = 0,1 × 150 = 15 V. I2 = 15 / 50 = 0,3 A."
E['47B11N']=CUR+"\nCalcul: U = 0,4 × 100 = 40 V. I2 = 40 / 400 = 0,1 A."
E['48B11N']=CUR+"\nCalcul: U = 0,6 × 50 = 30 V. I2 = 30 / 150 = 0,2 A."
PREF="""Prefixe: mili (m) = 1/1000 = 0,001; micro (μ) = 1/1 000 000 = 0,000001. Deci 1 A = 1000 mA = 1 000 000 μA, iar 1 mA = 1000 μA.
Truc: din unități în mili mută virgula 3 locuri la dreapta; din unități în micro, 6 locuri."""
E['57A11R']=PREF+"\nCalcul: 0,00002 A × 1 000 000 = 20 μA."
E['58A11R']=PREF+"\nCalcul: 0,0002 mA × 1000 = 0,2 μA."
E['59A11R']=PREF+"\nCalcul: 2 mA / 1000 = 0,002 A."
E['60A11R']=PREF+"\nCalcul: 200 μA / 1 000 000 = 0,0002 A."
E['61A11S']=PREF+"\nCalcul: 100 μV / 1 000 000 = 0,0001 V."
E['62A11S']=PREF+"\nCalcul: 10 μV / 1 000 000 = 0,00001 V."
E['63A11S']=PREF+"\nCalcul: 1 μV / 1 000 000 = 0,000001 V."
E['64A11S']=PREF+"\nCalcul: 0,1 mV / 1000 = 0,0001 V."
