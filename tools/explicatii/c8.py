E={}
PPM="""Noțiunea: ppm înseamnă „părți per milion”. Eroarea relativă de 1 ppm înseamnă 1 Hz la fiecare 1 000 000 Hz (1 MHz) măsurați.
Formula: eroarea absolută = frecvența în MHz × numărul de ppm, rezultatul fiind în Hz."""
for k,f,p in [('02B81J',100,1),('03B81J',100,10),('04B81J',10,10),('05B81J',10,1),('06B81J',30,10),('07B81J',20,10),('08B81J',20,5),('09B81J',100,5)]:
    E[k]=PPM+f"\nCalcul: {f} MHz × {p} ppm = ±{f*p} Hz."
E['10B81J']="""Noțiunea: procentul înseamnă „părți la sută”, iar ppm „părți la milion”. 1% = 10 000 ppm.
Calcul: 0,05% × 10 000 = 500 ppm. Altfel spus: 0,05/100 = 0,0005, iar 0,0005 × 1 000 000 = 500."""
MK="""Noțiunea: un „marker de frecvență” (calibrator cu cuarț) este un oscilator cu cuarț foarte precis (de exemplu 100 kHz) care produce un semnal dreptunghiular. Semnalul dreptunghiular conține multe armonici: 100, 200, 300 kHz… până la zeci de MHz. Fiecare armonică este un „semn” la o frecvență cunoscută exact, după care verifici scala receptorului."""
E['02B82J']=MK+"\nDe ce 1: produce un semnal dreptunghiular cu frecvența precis cunoscută."
E['03B82J']=MK+"\nDe ce 2: se folosește la calibrarea în frecvență a receptoarelor sau a vobulatoarelor."
E['04B82J']=MK+"\nDe ce 3: radioamatorii îl numesc calibrator cu cuarț."
DIP="""Noțiunea: dip-metrul este un oscilator LC acordabil, cu bobina în exterior și un instrument cu ac. Apropii bobina de un circuit rezonant și rotești acordul. Când frecvența oscilatorului ajunge la frecvența de rezonanță a circuitului, acesta „trage” energie și acul scade brusc (de aici „dip” = cădere). Pe scală citești frecvența aproximativă."""
E['05B82K']=DIP+"\nDe ce 4: este un oscilator LC variabil, cu indicator analogic."
E['06B82K']=DIP+"\nDe ce 4: utilizarea principală este măsurarea aproximativă a frecvenței de rezonanță a circuitelor (bobine, antene, trape)."
BB="""Noțiunea: un motor cu colector și perii (bormașină, aspirator, uscător de păr) produce scântei mici la fiecare rotire. Fiecare scânteie este un impuls brusc, care conține frecvențe pe o bandă foarte largă. Se aude ca un zgomot „hârâit” pe multe frecvențe. Periile uzate fac mai multe scântei, deci mai multe perturbații.
De ce nu celelalte: becul cu incandescență nu face scântei. Întrerupătorul face doar o scânteie scurtă la acționare. Telefonul mobil emite pe frecvențe precise, deci nu este un perturbator de bandă largă."""
E['01B91J']=BB+"\nRăspunsul: bormașina cu comutație proastă."
E['02B91J']=BB+"\nRăspunsul: aspiratorul cu comutație proastă."
E['03B91J']=BB+"\nRăspunsul: uscătorul de păr cu comutație proastă."
E['05B91']="""Noțiunea: în televizorul analogic, amplificatorul de frecvență intermediară (FI) prelucrează împreună imaginea și sunetul (calea comună). Imaginea ocupă cea mai mare parte din bandă, deci este cea mai sensibilă la perturbații.
De ce 1: perturbația apare în primul rând în imagine (dungi, „zăpadă”). (Răspunsul este cel oficial; explicația este reconstruită de Claude.)"""
E['09B91']="""Noțiunea: compatibilitatea electromagnetică (EMC) înseamnă că aparatele electronice pot funcționa unele lângă altele fără să se deranjeze. Fiecare aparat emite puțin și suportă suficient (imunitate).
De ce 4: aceasta este definiția. Celelalte variante vorbesc despre polarizare, care nu are legătură cu EMC."""
E['01B92']="""Noțiunea: chiar și un semnal sinusoidal perfect (fără armonici) poate deranja un aparat vecin: de exemplu un televizor sau un amplificator audio care nu este destul de selectiv și este „copleșit” de un semnal puternic din apropiere.
De ce 4: poate produce interferențe. Varianta 1 este falsă. Variantele 2 și 3 contrazic ideea de semnal „pur sinusoidal” (unul pur nu are armonici)."""
E['02B93']="""Noțiunea: înainte de orice, verifici dacă problema e într-adevăr de la tine. Uită-te întâi la aparatele din propria casă (televizor, radio, telefon) în timp ce emiți. Dacă le perturbi pe ale tale, e foarte probabil să le perturbi și pe ale vecinilor, iar problema se poate rezolva la sursă (filtre, împământare, putere mai mică).
De ce 1: este primul pas recomandat. Oprirea completă a stației sau „găsirea vinovatului” vin abia după această verificare."""
