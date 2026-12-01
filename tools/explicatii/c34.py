E={}
CL="""Noțiunea: clasa unui amplificator spune cât din fiecare perioadă a semnalului conduce tranzistorul (sau tubul):
• Clasa A: conduce toată perioada (360°). Este cea mai liniară, dar are randamentul cel mai mic.
• Clasa AB: conduce mai mult de jumătate, dar nu toată perioada.
• Clasa B: conduce exact jumătate din perioadă (180°).
• Clasa C: conduce mai puțin de jumătate. Are randamentul cel mai mare, dar distorsionează, așa că se folosește la CW și FM, nu la SSB.
Truc: în ordinea A → AB → B → C, timpul de conducție scade și randamentul crește."""
E['04B34K']=CL+"\nDe ce 4: în clasa A curentul circulă pe toată perioada."
E['05B34K']=CL+"\nDe ce 3: în clasa AB curentul circulă între jumătate și toată perioada."
E['06B34K']=CL+"\nDe ce 2: în clasa B curentul circulă exact jumătate din perioadă."
E['07B34K']=CL+"\nDe ce 1: în clasa C curentul circulă mai puțin de jumătate din perioadă."
E['01B35']="""Cum citești schema: un transformator (circuit acordat) de RF, o diodă în serie, apoi un condensator mic și o rezistență (sarcina), urmate de un condensator de cuplaj spre ieșirea audio.
De ce 2: dioda redresează semnalul de RF modulat în amplitudine, iar condensatorul mic filtrează purtătoarea și păstrează „anvelopa”, adică semnalul audio. Acesta este detectorul MA (detector de anvelopă).
De ce nu 1 și 3: un redresor de rețea ar avea condensatoare mari de filtraj și o sarcină de putere, iar un stabilizator ar avea o diodă Zener. (Interpretare a figurii făcută de Claude.)"""
E['02B36']="""Noțiunea: un oscilator este un amplificator care își trimite o parte din ieșire înapoi la intrare, „în fază” (reacție pozitivă). Dacă ce se întoarce e suficient cât să acopere pierderile circuitului LC, oscilația se întreține singură.
De ce 3: e nevoie de reacție pozitivă suficient de mare.
De ce nu celelalte: reacția negativă stabilizează și oprește oscilația. Cu un câștig sub 1, oscilația se stinge. Neutrodinarea servește tocmai la evitarea oscilațiilor nedorite."""
OSC="""Fapt de reținut: Colpitts, Clapp, Hartley și Vackar sunt numele unor scheme clasice de oscilatoare LC, după inventatorii lor.
• Colpitts: reacția se ia de la un divizor capacitiv.
• Hartley: reacția se ia de la o priză pe bobină.
• Clapp și Vackar: variante îmbunătățite ale schemei Colpitts, cu stabilitate de frecvență mai bună."""
for k in ['03A36J','04A36J','05A36J','06A36J']: E[k]=OSC+"\nRăspunsul: sunt oscilatoare."
E['04B37J']="""Noțiunea: PLL („buclă cu calare pe fază”) ține un oscilator (OCT, oscilator controlat în tensiune) la o frecvență precisă, comparându-l cu un oscilator de referință cu cuarț (XO).
Cum citești schema: comparatorul de fază (CF) produce o tensiune de eroare care are și componente rapide (zgomot, „riplu”). Filtrul trece-jos (FTJ) le netezește și lasă să treacă doar o tensiune continuă lentă, care reglează OCT-ul.
De ce 2: FTJ înseamnă filtru trece-jos. În această schemă nu este un filtru cu cuarț."""
SUP="""Noțiunea, receptorul superheterodină: semnalul de la antenă este amplificat (ARF sau AIF, amplificator de înaltă frecvență), apoi intră într-un mixer (MIX) împreună cu semnalul unui oscilator local (VFO). Mixerul îl mută pe o frecvență fixă, numită frecvență intermediară (FI). Acolo semnalul este amplificat și filtrat (AFI), apoi detectat (DET sau DP), iar audio-ul este amplificat (AAF sau AJF) până la difuzor.
• O singură schimbare de frecvență înseamnă un singur mixer cu un oscilator local. Dublă schimbare înseamnă două mixere, deci încă un oscilator.
• Pentru SSB și CW mai trebuie un oscilator de bătăi (BFO), care „reface” purtătoarea la detecție."""
E['01A41']=SUP+"\nDe ce 3: schema are mixer, oscilator local (VFO) și amplificator FI, deci este superheterodină.\nDe ce nu 4: un receptor cu amplificare directă nu are mixer și nici FI."
E['02B41J']=SUP+"\nRaționament: SSB are nevoie de BFO (1 oscilator). Al doilea oscilator este VFO-ul pentru singura schimbare de frecvență. 2 oscilatoare = superheterodină cu simplă schimbare de frecvență."
E['03B41J']=SUP+"\nRaționament: BFO + două oscilatoare locale (câte unul pentru fiecare mixer) = 3 oscilatoare, deci superheterodină cu dublă schimbare de frecvență."
E['04A41K']="""Noțiunea: receptorul cu amplificare directă (de exemplu un receptor cu detector cu diodă pentru AM) doar amplifică semnalul de la antenă și îl detectează. Nu schimbă frecvența, deci nu are nevoie de oscilator.
De ce 1: poate să nu conțină oscilatoare.
De ce nu 4: receptorul cu conversie directă are obligatoriu un oscilator, care mută semnalul direct în audio."""
E['05A41K']="""Noțiunea: semnalul AM conține purtătoarea, așa că poate fi detectat cu o simplă diodă (detector de anvelopă), fără să produci nimic local.
De ce 4: minimum zero oscilatoare, de exemplu la un receptor cu amplificare directă."""
E['06A41K']="""Noțiunea: telegrafia (CW, A1A) este o purtătoare întreruptă, fără ton audio. Ca să auzi un ton, trebuie să o „bați” cu un semnal produs în receptor, cu o frecvență puțin diferită. Diferența dintre cele două se aude ca un fluierat.
De ce 3: minimum un oscilator. La un receptor cu conversie directă, același oscilator face și conversia, și „bătăile”."""
E['07A41K']="""Noțiunea: la SSB purtătoarea este suprimată la emisie. Receptorul trebuie să o refacă local cu un oscilator, ca să obțină din nou vocea.
De ce 3: minimum un oscilator (de exemplu receptorul cu conversie directă, unde același oscilator mută semnalul direct în audio)."""
E['01B42']=SUP+"\nÎn figură: semnalul trece prin AR, MIX (cu VF = oscilator variabil), AFI, DE (detector) și AA. Lângă detector este un BF (oscilator de bătăi).\nDe ce 1: detectorul poate primi AM (A3E). Cu BFO-ul poate demodula și SSB (J3E) și telegrafie (A1A). Pentru FM (F3E) ar fi nevoie de un discriminator sau detector de frecvență, care lipsește din schemă."
E['02A42J']=SUP+"\nDe ce 1: schema are un singur mixer (MIX) cu un singur oscilator local (VFO), plus BFO la detector, deci este o superheterodină cu simplă schimbare de frecvență."
ORD="\nOrdinea blocurilor (de la antenă la difuzor): AIF (amplificator de înaltă frecvență) → MIX (mixer, primește și VFO) → AFI (amplificator de frecvență intermediară) → DP (detector de produs, primește și BFO) → AJF (amplificator de joasă frecvență). Blocul nemarcat este cel care lipsește din această ordine."
E['03B42J']=SUP+ORD+"\nAici lipsește primul bloc de după antenă, deci amplificatorul de înaltă frecvență."
E['04B42J']=SUP+ORD+"\nAici lipsește blocul dintre AIF și AFI, cel la care vine și VFO-ul, deci mixerul."
E['05B42J']=SUP+ORD+"\nAici lipsește blocul care intră în mixer de jos, adică oscilatorul local cu frecvență variabilă (VFO)."
E['06B42J']=SUP+ORD+"\nAici lipsește blocul dintre mixer și detector, deci amplificatorul de frecvență intermediară."
E['07B42J']=SUP+ORD+"\nAici lipsește blocul care intră în detectorul de produs, adică oscilatorul de bătăi (BFO)."
E['08B42J']=SUP+ORD+"\nAici lipsește ultimul bloc, cel dinaintea difuzorului, deci amplificatorul de joasă frecvență."
E['09B42J']=SUP+ORD+"\nAici lipsește blocul dintre AFI și AJF, care primește și BFO-ul. Acesta este detectorul de produs, folosit pentru SSB și CW."
E['02B44']="""Noțiunea: într-o superheterodină, cât de „lată” este fereastra de frecvențe pe care o auzi (selectivitatea) este stabilit în principal de filtrul din amplificatorul de frecvență intermediară (de exemplu un filtru cu cuarț de 2,4 kHz pentru SSB).
De ce 3: lărgimea de bandă e dată de tipul filtrului din FI. Numărul de etaje, antena sau viteza de scanare nu o stabilesc."""
