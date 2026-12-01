E={}
E['01A32']="""Noțiunea: reactanța condensatorului, Xc = 1/(2πfC), scade când frecvența crește. La frecvențe joase condensatorul e „ca un întrerupător deschis”, iar la frecvențe înalte e „ca un fir”.
În figură: R este în serie pe calea semnalului, iar C este legat spre masă la ieșire. Frecvențele înalte trec ușor prin C, deci se scurg la masă. Frecvențele joase nu „văd” condensatorul și ajung la ieșire.
De ce 2: este un filtru trece-jos. Dacă R și C ar fi inversate (C în serie, R la masă), filtrul ar fi trece-sus."""
FIL="""Cum recunoști filtrele LC:
• O bobină (L) lasă să treacă frecvențele joase și le blochează pe cele înalte. Un condensator (C) face invers.
• Trece-jos: L în serie pe cale, C spre masă (schema 2: bobina în serie, condensatoarele la masă).
• Trece-sus: C în serie pe cale, L spre masă (schema 3: condensatoarele în serie, bobina la masă).
• Trece-bandă: circuite rezonante LC care lasă să treacă doar o bandă în jurul frecvenței de rezonanță (schema 1: circuite LC acordate, cuplate între ele).
• Oprește-bandă: un circuit rezonant care „taie” o bandă. Niciuna dintre cele trei scheme nu este de acest tip."""
E['02A32J']=FIL+"\nDe ce 1: schema 1 conține circuite acordate (LC), deci este trece-bandă."
E['03A32J']=FIL+"\nDe ce 3: în schema 3 condensatoarele sunt în serie și bobina e la masă, deci este trece-sus."
E['04A32J']=FIL+"\nDe ce 2: în schema 2 bobina e în serie și condensatoarele sunt la masă, deci este trece-jos."
E['05A32J']=FIL+"\nDe ce 4: niciuna dintre schemele 1, 2 și 3 nu este un filtru oprește-bandă."
E['06B32']="""Cum citești graficul: pe axa orizontală este frecvența f, iar pe verticală este cât trece din semnal (K). Curba e sus la frecvențe joase, coboară aproape de zero între f1 și f2, apoi urcă din nou.
De ce 2: filtrul blochează doar banda dintre f1 și f2, deci este oprește-bandă. La un trece-bandă curba ar avea forma opusă: sus între f1 și f2, jos în rest."""
XS="""Noțiunea: reactanța bobinei crește cu frecvența (XL = 2πfL), iar cea a condensatorului scade (XC = 1/(2πfC)). Într-un circuit serie LC ele se scad: X = XL − XC. Dacă XL e mai mare, circuitul are caracter inductiv; dacă XC e mai mare, are caracter capacitiv.
La 1000 Hz cele două reactanțe sunt egale (rezonanță). Dacă frecvența se dublează, XL se dublează și XC se înjumătățește. Dacă frecvența se înjumătățește, invers."""
E['14B32M']=XS+"\nCalcul la 2000 Hz: XL = 500 Ω, XC = 125 Ω, deci X = 375 Ω, inductiv."
E['15B32M']=XS+"\nCalcul la 500 Hz: XL = 125 Ω, XC = 500 Ω, deci X = 375 Ω, capacitiv."
E['16B32M']=XS+"\nCalcul la 2000 Hz: XL = 1000 Ω, XC = 250 Ω, deci X = 750 Ω, inductiv."
E['17B32M']=XS+"\nCalcul la 500 Hz: XL = 250 Ω, XC = 1000 Ω, deci X = 750 Ω, capacitiv."
Q="""Noțiunea: factorul de calitate Q arată cât de „ascuțit” (selectiv) este un circuit acordat. Cu cât Q e mai mare, cu atât banda de trecere e mai îngustă.
Formula: Q = f_centrală / lărgimea de bandă la −3 dB."""
E['25B32N']=Q+"\nCalcul: Q = 7000 kHz / 280 kHz = 25."
E['26B32N']=Q+"\nCalcul: Q = 7000 / 140 = 50."
E['27B32N']=Q+"\nCalcul: Q = 7000 / 70 = 100."
RCF="""Noțiunea: după redresare, tensiunea „pulsează”. Filtrul C–R–C (în formă de π) o netezește: condensatoarele se încarcă și „umplu golurile”, iar rezistorul oprește pulsațiile.
Cum citești valorile:
• Tensiunea de lucru a condensatoarelor (350 V sau 35 V) arată tensiunea redresorului: mare sau mică.
• Rezistorul suportă un curent maxim I = √(P/R). Prin el trece tot curentul consumat, deci de aici afli dacă curentul e mic sau mare.
• Condensatoarele mari (sute sau mii de μF) sunt necesare când curentul e mare."""
E['01B33J']=RCF+"\nCalcul: 350 V înseamnă tensiune mare. I = √(10/1000) = 0,1 A, un curent mic. Răspunsul este 1."
E['02B33J']=RCF+"\nCalcul: 35 V înseamnă tensiune mică. I = √(10/1000) = 0,1 A, un curent mic. Răspunsul este 3."
E['03B33J']=RCF+"\nCalcul: 350 V înseamnă tensiune mare. I = √(30/500) ≈ 0,25 A, iar condensatoarele de 300 μF indică un curent mare. Răspunsul este 4."
E['04B33J']=RCF+"\nCalcul: 35 V înseamnă tensiune mică. I = √(30/300) ≈ 0,32 A, iar condensatoarele de 3000 μF indică un curent mare. Răspunsul este 2."
E['06B33']="""Cum citești schema: un tranzistor este pus în serie între intrare și ieșire. Baza lui este ținută la o tensiune fixă de o diodă Zener (alimentată printr-un rezistor), iar la ieșire este un condensator.
De ce 1: este un stabilizator de tensiune în serie. Dioda Zener dă o tensiune de referință constantă, iar tranzistorul „copiază” această tensiune la ieșire (minus aproximativ 0,6 V) și furnizează curentul.
De ce nu celelalte: schema nu are reacție care să o facă să oscileze, deci nu e oscilator. Nu e nici invertor."""
RI="""Noțiunea: o sursă reală are o rezistență internă Ri. Tensiunea „pierdută” când dai curent este E − U = I · Ri, deci Ri = (U_gol − U_sarcină) / I."""
for k,i,r in [('07B33K',1,4),('08B33K',2,2),('09B33K',0.5,8),('10B33K',0.25,16)]:
    E[k]=RI+f"\nCalcul: Ri = (16 − 12) / {str(i).replace('.',',')} = {r} Ω."
MP=RI+"\nPuterea maximă pe sarcină se obține când Rs = Ri (teorema transferului maxim de putere)."
for k,i,r in [('11B33K',1,4),('12B33K',2,2),('13B33K',0.5,8),('14B33K',0.25,16)]:
    E[k]=MP+f"\nCalcul: Ri = 4 V / {str(i).replace('.',',')} A = {r} Ω, deci Rs = {r} Ω."
SC=RI+"\nLa scurtcircuit, sarcina are 0 Ω și singura rezistență din circuit este Ri: I_sc = E / Ri. Aici E = 16 V (tensiunea de mers în gol)."
for k,i,r,isc in [('15B33L',1,4,4),('16B33L',2,2,8),('17B33L',0.5,8,2),('18B33L',0.25,16,1)]:
    E[k]=SC+f"\nCalcul: Ri = 4 / {str(i).replace('.',',')} = {r} Ω. I_sc = 16 / {r} = {isc} A."
