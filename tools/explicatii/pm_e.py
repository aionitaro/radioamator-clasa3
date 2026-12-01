"""Proba de protecția muncii: întrebări GENERATE de Claude + explicații.
Sursa principală: „Ghid de protecția muncii pentru radioamatori”, PDF publicat de radioclubul YO3HEY
(https://yo3hey.ro/wp-content/uploads/2023/02/ghid-protectia-muncii-radioamatori.pdf).
Ghidul NU este un document ANCOM. Textul extras nu are numere de pagină, așa că trimiterile sunt la
capitolele și secțiunile ghidului. Temele cap. I corespund programei CEPT Novice, cap. 10 (10.1–10.4).
build_bank.py citește PM_Q (întrebările) și E (explicațiile)."""

G = "Ghid de protecția muncii pentru radioamatori (radioclub YO3HEY, yo3hey.ro; nu e document ANCOM)"
PROG = {"10.1": "programa CEPT Novice, cap. 10.1 Corpul uman",
        "10.2": "programa CEPT Novice, cap. 10.2 Rețeaua de alimentare",
        "10.3": "programa CEPT Novice, cap. 10.3 Pericole",
        "10.4": "programa CEPT Novice, cap. 10.4 Trăsnete"}
T = {"10.1": "10.1 Corpul uman", "10.2": "10.2 Rețeaua de alimentare", "10.3": "10.3 Pericole",
     "10.4": "10.4 Trăsnete", "eq": "Echipamente și antene", "pa": "Primul ajutor"}
ERC = ("European Resuscitation Council, Guidelines 2021: Basic Life Support "
       "(https://www.cprguidelines.eu/assets/guidelines/European-Resuscitation-Council-Guidelines-2021-Ba.pdf)")

PM_Q, E = [], {}
def q(id, topic, sec, text, opts, ans, expl, src=None):
    if src is None:
        src = f"{G}, {sec}" + (f". Tema apare în {PROG[topic]}." if topic in PROG else ". Tema nu apare explicit în programa CEPT Novice.")
    PM_Q.append(dict(id=id, t=T[topic], q=text, opts=opts, ans=ans, src=src))
    E[id] = expl

ONE = "Notă: ghidul spune că valorile sunt medii, nu garantate; ele variază cu sexul, vârsta și umiditatea pielii."

q("M01", "10.1", "cap. I, secț. 1.1",
  "Peste ce tensiune se poate produce, în medie, electrocutarea?",
  ["6 V", "12 V", "24 V", "230 V"], 2,
  "Noțiunea: electrocutarea înseamnă trecerea unui curent periculos prin corp. Curentul depinde de tensiune și de rezistența corpului (I = U / R).\n"
  "De ce 3: ghidul spune că electrocutarea se poate produce în medie la peste 24 V. De aceea tot ce depășește 24 V se consideră „sub tensiune”.\n"
  "Capcana: 230 V e tensiunea rețelei. E desigur periculoasă, dar pragul de pericol e mult mai jos.\n" + ONE)

q("M02", "10.1", "cap. I, secț. 1.1",
  "Care este curentul maxim, în curent alternativ, care poate trece prin corpul omenesc fără a-l pune în pericol?",
  ["1 mA", "10 mA", "50 mA", "100 mA"], 1,
  "De ce 2: ghidul dă 10 mA în curent alternativ (c.a.) și 50 mA în curent continuu (c.c.).\n"
  "Truc: alternativul e mai periculos, deci are pragul mai mic: 10 mA c.a. și 50 mA c.c.\n"
  "Capcana: 50 mA este valoarea pentru curent continuu. Ghidul mai spune că fibrilația inimii poate apărea și la 17 mA.\n" + ONE)

q("M03", "10.1", "cap. I, secț. 1.1",
  "Care este curentul maxim, în curent continuu, care poate trece prin corpul omenesc fără a-l pune în pericol?",
  ["10 mA", "25 mA", "50 mA", "500 mA"], 2,
  "De ce 3: ghidul dă 50 mA în curent continuu și 10 mA în curent alternativ.\n"
  "Capcana: 10 mA este pragul pentru alternativ. Cine încurcă cele două valori greșește aici.\n"
  "Observație: în ghid scrie „curent continuu (c.a)”, ceea ce e evident o greșeală de tipar pentru „c.c.”.\n" + ONE)

q("M04", "10.1", "cap. I, secț. 1.3 (Condensatoare încărcate)",
  "Care este traseul cel mai periculos al curentului prin corp?",
  ["Între două degete ale aceleiași mâini", "Între cele două brațe sau între un braț și piciorul opus",
   "Între cele două picioare, ținute apropiat", "Pe suprafața pielii unui singur braț"], 1,
  "Noțiunea: cel mai grav e când curentul trece prin inimă, pentru că o poate opri sau o poate face să bată haotic (fibrilație).\n"
  "De ce 2: între brațe, sau între un braț și piciorul opus, drumul curentului trece prin piept, adică prin inimă. Asta spune ghidul.\n"
  "De ce nu celelalte: la variantele 1, 3 și 4 curentul nu trece prin piept. Asta nu le face sigure, dar sunt mai puțin periculoase.\n"
  "Truc practic (ghidul, cap. V.A): când trebuie să atingi ceva, folosește dacă se poate o singură mână. Așa nu închizi circuitul prin piept.")

q("M05", "10.1", "cap. I, secț. 1.1",
  "Pentru cine este mai mare pericolul de electrocutare, potrivit ghidului?",
  ["Pentru persoanele odihnite, cu încălțăminte uscată", "Pentru persoanele care lucrează doar în curent continuu",
   "Pentru radioamatorii cu experiență", "Pentru persoanele obosite, bolnave sau care au consumat băuturi alcoolice"], 3,
  "De ce 4: ghidul spune explicit că pericolul e mai mare pentru persoanele obosite, bolnave sau care au băut alcool. Atenția și reflexele sunt scăzute, iar greșelile vin mai ușor.\n"
  "Capcana: experiența nu protejează. Varianta 3 sună liniștitor, dar ghidul nu o susține.")

q("M06", "10.1", "cap. I, secț. 1.1",
  "De ce sunt mai expuse electrocutării persoanele aflate în medii umede sau cu pielea transpirată?",
  ["Pentru că apa scade rezistența electrică a pielii, deci prin corp trece un curent mai mare",
   "Pentru că umezeala crește tensiunea rețelei", "Pentru că umezeala transformă curentul alternativ în curent continuu",
   "Nu sunt mai expuse; umezeala nu contează"], 0,
  "Noțiunea: după legea lui Ohm, I = U / R. La aceeași tensiune, dacă rezistența corpului scade, curentul crește.\n"
  "De ce 1: pielea uscată are o rezistență relativ mare. Udă sau transpirată, rezistența ei scade mult, deci curentul e mai mare. Ghidul trece persoanele din medii umede sau cu pielea umedă printre cele cu risc mai mare.\n"
  "De ce nu 2 și 3: umezeala nu schimbă tensiunea sursei și nici tipul curentului.\n"
  "(Legătura cu legea lui Ohm este explicația lui Claude; ghidul enumeră doar factorul de risc.)")

q("M07", "10.1", "cap. I, secț. 1.1 (regula celor 5 pași)",
  "Care este primul pas înainte de a lucra la o instalație electrică?",
  ["Verificarea lipsei tensiunii", "Legarea la masă și scurtcircuitarea alimentării",
   "Deconectarea, adică scoaterea instalației de sub tensiune", "Marcarea și delimitarea zonei de lucru"], 2,
  "Noțiunea: regula de bază din ghid este „Nu se lucrează sub tensiune!”. Ea se aplică în 5 pași, în ordine:\n"
  "• 1) deconectarea (scoaterea de sub tensiune);\n• 2) împiedicarea reconectării;\n• 3) verificarea lipsei tensiunii;\n"
  "• 4) legarea la masă și scurtcircuitarea alimentării;\n• 5) marcarea și delimitarea zonei de lucru.\n"
  "De ce 3: deconectarea vine prima. Celelalte variante sunt pași reali, dar vin după ea.\n"
  "Truc: „Taie, blochează, verifică, leagă, marchează.”")

q("M08", "10.1", "cap. I, secț. 1.1 (regula celor 5 pași)",
  "După ce ai deconectat instalația și ai împiedicat reconectarea ei, ce urmează?",
  ["Verifici că nu mai există tensiune", "Începi imediat lucrul", "Reconectezi pentru o probă scurtă", "Anunți terminarea lucrării"], 0,
  "De ce 1: al treilea pas din regulă este verificarea lipsei tensiunii. Nu presupui că e oprit, ci verifici, pentru că poate exista o a doua sursă, un condensator încărcat sau o greșeală de deconectare.\n"
  "De ce nu 2 și 3: ar sări peste verificare, adică exact pasul care te protejează de greșeli.\n"
  "Ordinea completă: deconectare, împiedicarea reconectării, verificare, legare la masă și scurtcircuitare, marcare.")

q("M09", "10.1", "cap. I, secț. 1.1",
  "Ce inscripție de avertizare indică ghidul pentru zonele aflate sub tensiune?",
  ["„ATENȚIE, RADIAȚII!”", "„NU ATINGEȚI! PERICOL DE MOARTE!”", "„ACCES LIBER”", "„STAȚIE ÎN EMISIE”"], 1,
  "De ce 2: ghidul folosește formula „NU ATINGEȚI! PERICOL DE MOARTE!” pentru marcarea zonelor periculoase.\n"
  "Rostul ei: marcarea (pasul 5 din regulă) îi oprește pe ceilalți să atingă sau să reconecteze ceva din greșeală.")

q("M10", "10.1", "cap. I, secț. 1.1",
  "Ce tensiuni se consideră „sub tensiune”, adică periculoase, potrivit ghidului?",
  ["Doar tensiunile alternative de peste 230 V", "Doar tensiunile pozitive de peste 24 V",
   "Orice tensiune care depășește 24 V, inclusiv tensiunile negative (de exemplu −30 V)", "Doar înalta tensiune de peste 1000 V"], 2,
  "De ce 3: ghidul spune „Tot ce depășește 24 V (atenție și −24 V!) se consideră sub tensiune”.\n"
  "Noțiunea: pentru corp contează diferența de tensiune dintre punctele atinse, nu semnul ei. −30 V față de masă înseamnă tot 30 V între acel punct și masă.\n"
  "Capcana: varianta 2 uită de tensiunile negative.")

q("M11", "10.2", "cap. I, secț. 1.2 (codul culorilor, IEC 60446)",
  "Ce culoare are conductorul de nul (neutru) în instalațiile electrice?",
  ["Albastru", "Verde-galben", "Maro", "Negru"], 0,
  "Codul culorilor din ghid (standardul IEC 60446):\n• nul (neutru): albastru;\n• fază: negru, maro sau gri;\n• protecție (împământare): verde-galben.\n"
  "De ce 1: nulul e albastru.\nCapcana: maro și negru sunt culori de fază, iar verde-galben e împământarea.")

q("M12", "10.2", "cap. I, secț. 1.2 (codul culorilor, IEC 60446)",
  "Ce culoare are conductorul de protecție (împământare)?",
  ["Albastru", "Gri", "Verde-galben", "Roșu"], 2,
  "De ce 3: conductorul de protecție e verde-galben, ușor de recunoscut după dungile lui.\n"
  "Restul codului: nul albastru; fază negru, maro sau gri.\n"
  "De ce contează: dacă o carcasă metalică ajunge din greșeală sub tensiune, curentul fuge prin împământare, nu prin tine.")

q("M13", "10.2", "cap. I, secț. 1.2 (codul culorilor, IEC 60446)",
  "Ce culori poate avea conductorul de fază?",
  ["Albastru sau verde-galben", "Negru, maro sau gri", "Doar roșu", "Alb sau albastru"], 1,
  "De ce 2: după ghid (IEC 60446), faza poate fi neagră, maro sau gri.\n"
  "Capcana: albastru e nulul, verde-galben e împământarea.\n"
  "Atenție practică: nu te baza doar pe culori în instalațiile vechi sau improvizate. Verifică lipsa tensiunii (pasul 3 din regulă).")

q("M14", "10.2", "cap. I, secț. 1.2",
  "Care este, ideal, valoarea rezistenței unei legături bune la pământ (împământare)?",
  ["Sub 1 ohm", "Între 100 și 200 ohmi", "Peste 1 megaohm", "Nu contează valoarea"], 0,
  "Noțiunea: împământarea trebuie să ofere curentului un drum mult mai ușor decât corpul tău. Cu cât rezistența e mai mică, cu atât e mai bine.\n"
  "De ce 1: ghidul dă valoarea ideală „sub 1 ohm”.\n"
  "Atenție: pentru priza de pământ a instalației de paratrăsnet ghidul dă limita „sub 4 ohmi”. Sunt două cerințe diferite (vezi întrebarea despre trăsnete).")

q("M15", "10.2", "cap. I, secț. 1.2 (Siguranțe rapide și lente)",
  "Ce date se găsesc, pentru fiecare siguranță, în cataloagele de siguranțe?",
  ["Doar culoarea și dimensiunea", "Tensiunea de străpungere a aerului",
   "Puterea maximă a emițătorului", "Curentul nominal In și timpii de întrerupere la In, 2In … 5In"], 3,
  "Noțiunea: siguranța e un fir calibrat care se topește când curentul e prea mare și întrerupe circuitul. Cu cât curentul e mai mare față de cel nominal, cu atât se arde mai repede.\n"
  "De ce 4: ghidul spune că fiecare siguranță are în catalog curentul nominal (In) și o listă de timpi de întrerupere la In, 2In … 5In.\n"
  "Rapide și lente: o siguranță rapidă se arde repede la suprasarcină; una lentă suportă scurt un vârf de curent (de exemplu la pornire) fără să se ardă. Ghidul spune că proiectantul alege siguranța care se arde suficient de repede pentru aplicația respectivă.\n"
  "(Explicația despre siguranța lentă este a lui Claude; ghidul nu o descrie.)")

q("M16", "10.2", "cap. I, secț. 1.2 (Siguranțe rapide și lente)",
  "În ce fel de carcasă sunt, de obicei, siguranțele rapide, potrivit ghidului?",
  ["Într-un cilindru de sticlă", "Într-o cutie de lemn", "Direct pe antenă", "Într-un tub cu gaz"], 0,
  "De ce 1: ghidul spune că siguranțele rapide sunt de obicei într-un cilindru de sticlă, cu firul fuzibil vizibil înăuntru.\n"
  "De ce nu 4: tubul cu descărcare în gaz e un descărcător de supratensiune, nu o siguranță.")

q("M17", "10.2", "cap. I, secț. 1.2 (marcat în ghid ca extra-programă)",
  "Un întrerupător diferențial protejează omul dacă se declanșează la un curent de scurgere de:",
  ["Câțiva amperi", "Câțiva miliamperi", "Exact 1 A", "Orice valoare, nu contează"], 1,
  "Noțiunea: diferențialul compară curentul care intră pe fază cu cel care se întoarce pe nul. Dacă lipsește ceva, o parte din curent fuge pe alt drum, poate chiar prin tine, iar diferențialul taie alimentarea.\n"
  "De ce 2: ghidul dă ΔI de „câțiva mA” și atrage atenția că ΔI nu trebuie să fie prea mare, având în vedere limita de 10 mA în curent alternativ pentru corp.\n"
  "Capcana: câțiva amperi ar fi mult peste pragul periculos pentru om.\n"
  "Notă: ghidul marchează diferențialul ca subiect din afara programei.")

q("M18", "10.3", "cap. I, secț. 1.3 (Condensatoare încărcate)",
  "De ce poate fi periculos un condensator dintr-un aparat deja deconectat de la rețea?",
  ["Pentru că un condensator atrage trăsnetul", "Pentru că un condensator se descarcă instantaneu la deconectare",
   "Pentru că, dacă nu e descărcat automat, are pierderi mici și tensiune mare, poate păstra sarcina și se poate descărca prin corp", "Nu poate fi periculos după deconectare"], 2,
  "Noțiunea: un condensator înmagazinează sarcină electrică. Dacă nu are pe unde să se descarce, își poate păstra tensiunea mult timp după oprirea aparatului.\n"
  "De ce 3: este exact ce spune ghidul. Dacă nu e descărcat automat, are pierderi mici și tensiune mare, iar la atingere se descarcă prin corpul omului.\n"
  "Capcana: varianta 4. Oprirea aparatului nu înseamnă automat lipsa tensiunii. De aici vine pasul „verifică lipsa tensiunii”.\n"
  "Truc: înainte să atingi, verifică lipsa tensiunii și leagă la masă (pașii 3 și 4 din regulă).")

q("M19", "10.3", "cap. III (siguranța emițătoarelor), pct. 3.2",
  "Ce trebuie să se întâmple când se deschid capacele unui emițător în care există tensiuni mai mari de 24 V?",
  ["Nimic, capacele se pot deschide oricând", "Emițătorul trece automat pe putere maximă",
   "Se aprinde doar un bec de avertizare", "Un dispozitiv de blocare trebuie să întrerupă tensiunile mai mari de 24 V"], 3,
  "De ce 4: ghidul cere blocaje la capace, care întrerup tensiunile mai mari de 24 V când capacele se deschid.\n"
  "De ce: nimeni nu ar trebui să poată ajunge cu mâna la părți sub tensiune doar deschizând un capac.\n"
  "Capcana: un bec de avertizare singur nu întrerupe nimic.")

q("M20", "eq", "cap. III, pct. 3.6",
  "Ce tensiune de străpungere trebuie să aibă condensatorul de cuplaj din etajul final al emițătorului?",
  ["Cel puțin cât tensiunea anodică", "Cel puțin de trei ori tensiunea anodică de alimentare a etajului final",
   "Jumătate din tensiunea anodică", "Cel puțin 24 V"], 1,
  "Noțiunea: tensiunea de străpungere este tensiunea la care izolația condensatorului cedează. Atunci înalta tensiune poate ajunge unde nu trebuie, de exemplu spre antenă.\n"
  "De ce 2: ghidul cere cel puțin de trei ori tensiunea anodică. În etajul final, peste tensiunea continuă se suprapune și tensiunea de radiofrecvență, deci e nevoie de rezervă.\n"
  "Capcana: pentru condensatorul căștilor de la receptor ghidul cere „cel puțin dublul” tensiunii anodice. Nu încurca 2× cu 3×.\n"
  "(Motivul cu suprapunerea RF este explicația lui Claude.)")

q("M21", "eq", "cap. II (siguranța receptoarelor), pct. 2.2",
  "Cum se conectează căștile la un receptor cu tuburi, potrivit ghidului?",
  ["Direct în circuitul anodic al tubului final", "Direct la rețea",
   "Nu direct în circuitul anodic, ci printr-un condensator cu tensiunea de lucru de cel puțin dublul tensiunii anodice", "Doar cu fire neizolate"], 2,
  "De ce 3: ghidul interzice conectarea căștilor direct în circuitul anodic al tubului final de audiofrecvență. Ele se leagă printr-un condensator cu tensiunea de lucru de cel puțin dublul tensiunii anodice.\n"
  "De ce: căștile stau pe cap. Fără condensator, înalta tensiune continuă din circuitul anodic ar ajunge practic la urechi. Condensatorul lasă să treacă semnalul audio, dar blochează tensiunea continuă.\n"
  "Truc: căști = 2×; condensator de cuplaj din etajul final = 3×.")

q("M22", "eq", "cap. III, emițătoare",
  "La ce tensiune maximă se recomandă să lucreze manipulatorul telegrafic, prin intermediul unui releu?",
  ["24 V", "230 V", "1000 V", "Tensiunea anodică"], 0,
  "De ce 1: ghidul recomandă comanda manipulatorului prin releu, la cel mult 24 V.\n"
  "Logica: manipulatorul îl atingi cu degetele mii de ori. Ținut la cel mult 24 V, adică sub pragul de pericol din ghid, nu e periculos chiar dacă îi atingi contactele.")

q("M23", "eq", "cap. II, pct. 2.4",
  "Unde se montează, pe cât posibil, bornele sau conectoarele de înaltă tensiune ale unui aparat?",
  ["Pe panoul din față, lângă butoane", "În partea din spate a aparatului", "Pe capacul de sus, neprotejat", "Pe cablul de antenă"], 1,
  "De ce 2: ghidul cere ca bornele de înaltă tensiune să fie montate pe cât posibil în spatele aparatului.\n"
  "Logica: în față se află butoanele pe care le folosești mereu. Înalta tensiune trebuie ținută departe de mâinile operatorului.")

q("M24", "eq", "cap. II, pct. 2.7 și cap. III",
  "De ce nu trebuie lăsate nesupravegheate aparatele de recepție și emisie aflate în funcțiune?",
  ["Pentru că se descarcă bateria", "Pentru că se pierde frecvența", "Pentru că prezintă pericol de incendiu", "Pentru că se dezacordează antena"], 2,
  "De ce 3: ghidul spune că aparatele lăsate nesupravegheate prezintă pericol de incendiu, de exemplu la supraîncălzire sau la un defect.\n"
  "Ghidul cere și ca la emițător să nu aibă acces copiii sau persoanele străine neînsoțite.")

q("M25", "10.3", "cap. I, secț. 1.3 (lipire; marcat ca extra-programă)",
  "Cât timp după deconectare trebuie să te asiguri că nimeni nu poate atinge vârful ciocanului de lipit?",
  ["Cel puțin 10 secunde", "Cel puțin 1 minut", "Nu e nevoie, se răcește instantaneu", "Cel puțin 10 minute"], 3,
  "De ce 4: ghidul spune să te asiguri că nimeni nu poate atinge vârful fierbinte cel puțin 10 minute după deconectare.\n"
  "Logica: vârful ajunge la câteva sute de grade și se răcește încet. Pericolul aici e arsura, nu electrocutarea.")

q("M26", "10.3", "cap. I, secț. 1.3 (radiații RF; marcat ca extra-programă)",
  "Cum variază densitatea de putere a radiației de radiofrecvență cu distanța față de antenă?",
  ["Scade cu pătratul distanței", "Crește cu distanța", "Nu depinde de distanță", "Scade liniar, la jumătate pentru fiecare metru"], 0,
  "De ce 1: ghidul spune că densitatea scade cu pătratul distanței. Dacă dublezi distanța, densitatea scade de 4 ori.\n"
  "Exemplu: la 1 m ai 4 unități; la 2 m, 4/2² = 1 unitate; la 4 m, 4/4² = 0,25.\n"
  "Concluzie practică: depărtarea de antenă este cea mai simplă protecție. Ghidul mai avertizează că la puteri peste 10 W atingerea firului „cald” al antenei poate produce arsuri adânci.")

q("M27", "10.4", "cap. IV, pct. 4.5",
  "Ce se face cu fiderii antenelor în timpul unei furtuni cu descărcări electrice?",
  ["Se lasă conectați la stație, dar stația se pune pe recepție", "Se conectează la priza de pământ",
   "Se prelungesc cu un cablu nou", "Se conectează la rețeaua de 230 V"], 1,
  "De ce 2: ghidul spune că în timpul furtunii cu descărcări electrice fiderii antenelor se conectează la priza de pământ. Pentru asta, pe fideri se montează comutatoare de legare la pământ și eclatoare.\n"
  "Logica: un trăsnet, chiar și în apropiere, induce în antenă tensiuni uriașe. Legată la pământ, energia merge în pământ, nu în stație și nu în tine.\n"
  "Capcana: varianta 1. Stația pe recepție rămâne legată de antenă, deci nu e protejată.\n"
  "Ghidul enumeră ca protecție împotriva trăsnetului: paratrăsnet, decuplare, șoc RF, împământare.")

q("M28", "10.4", "cap. I, secț. 1.4",
  "Ce rezistență electrică trebuie să aibă priza de pământ a instalației de protecție împotriva trăsnetului?",
  ["Sub 4 ohmi", "Între 10 și 50 ohmi", "Peste 100 ohmi", "Exact 50 ohmi, ca fiderul"], 0,
  "De ce 1: ghidul spune că rezistența prizelor de pământ va fi sub 4 ohmi.\n"
  "Capcana: 50 ohmi e impedanța fiderului coaxial, fără nicio legătură cu priza de pământ.\n"
  "Atenție: ghidul citează și o recomandare mai strictă, de sub 1 ohm, pentru legătura de pământ în telecomunicații. Pentru întrebarea despre paratrăsnet reține „sub 4 ohmi”.")

q("M29", "10.4", "cap. I, secț. 1.4",
  "Ce secțiune minimă trebuie să aibă conductorul de cupru folosit pentru legarea la pământ (coborârea) împotriva trăsnetului?",
  ["1,5 mm²", "4 mm²", "12 mm²", "0,5 mm²"], 2,
  "De ce 3: ghidul dă minimum 12 mm² pentru conductorul de cupru.\n"
  "Logica: curentul unui trăsnet e uriaș pentru foarte scurt timp. Un conductor subțire s-ar topi sau ar exploda. 1,5 mm² e secțiunea firelor obișnuite de lumină din casă.")

q("M30", "10.4", "cap. I, secț. 1.4",
  "Cât de des se verifică legăturile la pământ, potrivit ghidului?",
  ["O dată la 10 ani", "Cel puțin de două ori pe an", "Doar după un trăsnet", "Niciodată, dacă au fost montate corect"], 1,
  "De ce 2: ghidul cere verificarea legăturilor la pământ de cel puțin două ori pe an.\n"
  "Logica: legăturile se corodează, iar solul se usucă sau îngheață. O împământare bună azi poate fi slabă peste câteva luni, iar asta nu se vede cu ochiul.")

q("M31", "10.4", "cap. I, secț. 1.4",
  "La ce distanță minimă față de ferestre se recomandă să treacă conductorul de coborâre la pământ?",
  ["10 cm", "Cel puțin 1 m", "Poate trece prin fereastră", "Cel puțin 50 m"], 1,
  "De ce 2: ghidul recomandă minimum 1 m de ferestre.\n"
  "Logica: la un trăsnet, conductorul de coborâre are o tensiune foarte mare față de tot ce e în jur. Descărcarea poate sări prin aer spre obiectele apropiate, deci și spre cineva aflat la fereastră.")

q("M32", "10.4", "cap. I, secț. 1.4",
  "Cum se leagă la pământ ecranul (tresa) unui fider coaxial lung, potrivit ghidului?",
  ["Nu se leagă niciodată la pământ", "Doar la capătul dinspre antenă",
   "La ambele capete sau din 30 în 30 m", "Doar prin intermediul rețelei de 230 V"], 2,
  "De ce 3: ghidul spune că ecranul se leagă la pământ la ambele capete sau din 30 în 30 m.\n"
  "Logica: un ecran legat la pământ în mai multe puncte nu lasă tensiunile induse (de exemplu de un trăsnet) să urce mult pe lungimea cablului.")

q("M33", "eq", "cap. IV (antene și lucrul la înălțime)",
  "Ce înălțime maximă pot avea catargele de antenă montate pe acoperișuri, potrivit ghidului?",
  ["Cel mult 8 m", "Cel mult 2 m", "Cel mult 30 m", "Nu există nicio limită"], 0,
  "De ce 1: ghidul limitează catargele de pe acoperișuri la cel mult 8 m înălțime.\n"
  "Logica: un catarg mai înalt prinde mai mult vânt, iar forțele asupra acoperișului și a ancorelor cresc. Dacă se rupe, poate cădea pe oameni sau pe linii electrice.\n"
  "Tot din ghid: ancorele nu se prind de coșuri.")

q("M34", "eq", "cap. IV (antene și lucrul la înălțime)",
  "Peste ce fel de linii electrice este interzisă trecerea antenelor?",
  ["Peste orice linie telefonică", "Peste liniile electrice cu tensiunea de peste 1000 V",
   "Peste liniile de 24 V", "Nu este interzisă peste nicio linie"], 1,
  "De ce 2: ghidul interzice antenele deasupra liniilor de peste 1000 V. Peste liniile de joasă tensiune, antena poate trece doar dacă e izolată și la cel puțin 4 m distanță.\n"
  "Logica: dacă antena se rupe și cade pe o linie de înaltă tensiune, tensiunea ajunge prin fider direct în stație, la operator.")

q("M35", "eq", "cap. IV (antene și lucrul la înălțime)",
  "De ce nu trebuie prinse de coșuri ancorele (hobanele) catargului de antenă?",
  ["Pentru că coșul e prea scund", "Pentru că fumul strică antena",
   "Pentru că ghidul interzice asta: coșul nu e conceput să suporte tracțiunea, iar dacă cedează, catargul poate cădea", "Este permis și recomandat"], 2,
  "De ce 3: ghidul spune că ancorele nu se prind de coșuri.\n"
  "Logica (explicația lui Claude): un coș e construit să ducă fumul în sus, nu să reziste la o tragere laterală puternică. Hobanele unui catarg trag mult, mai ales pe vânt.")

q("M36", "eq", "cap. IV (antene și lucrul la înălțime)",
  "Pe ce vreme este interzis lucrul pe acoperiș la antene, potrivit ghidului?",
  ["Pe timp de polei", "Pe timp însorit", "Dimineața", "Când nu e nicio stație în emisie"], 0,
  "De ce 1: ghidul interzice lucrul pe acoperiș pe timp de polei (gheață), din cauza riscului mare de alunecare și cădere.\n"
  "Tot din ghid: frânghia folosită la ridicări trebuie să aibă cel puțin 12 mm diametru.")

q("M37", "eq", "cap. I, secț. 1.5 (Responsabilități)",
  "Cine răspunde de respectarea instrucțiunilor de protecția muncii și de eventualele accidente la o stație individuală?",
  ["ANCOM", "Vecinul cel mai apropiat", "Deținătorul stației", "Producătorul aparatului"], 2,
  "De ce 3: ghidul spune că la stațiile individuale răspunderea revine deținătorului stației, iar la stațiile colective (de club) responsabilului stației.\n"
  "Tot din ghid: operatorii unei stații colective nu operează stația și nu execută lucrări dacă măsurile de protecție nu sunt respectate.")

q("M38", "eq", "cap. I, secț. 1.5 (Responsabilități)",
  "Cine răspunde de respectarea instrucțiunilor de protecția muncii la o stație colectivă (de radioclub)?",
  ["Fiecare vizitator", "Responsabilul stației", "Cel mai tânăr operator", "Nimeni"], 1,
  "De ce 2: la stațiile colective răspunde responsabilul stației. El identifică și studiază, împreună cu colectivul, locurile periculoase ale instalației.\n"
  "Truc: individuală → deținătorul; colectivă → responsabilul.")

q("M39", "pa", "cap. V.A (Scoaterea accidentatului de sub curent)",
  "Care este prima acțiune când o persoană a rămas prinsă de o instalație aflată sub tensiune?",
  ["Tragi persoana de mână", "Torni apă peste ea", "Deconectezi partea de instalație de care este prinsă persoana", "Începi imediat respirația artificială"], 2,
  "De ce 3: ghidul spune că prima acțiune este deconectarea părții de instalație de care e prinsă persoana.\n"
  "De ce nu 1: dacă o atingi direct cât e sub tensiune, curentul trece și prin tine. Ai două victime în loc de una.\n"
  "De ce nu 2: apa conduce curentul, deci crește pericolul.\n"
  "De ce nu 4: întâi scoți victima de sub curent. Nu poți face respirație cuiva aflat încă sub tensiune.")

q("M40", "pa", "cap. V.A (Scoaterea accidentatului de sub curent)",
  "Dacă instalația nu poate fi deconectată suficient de repede, cum îndepărtezi accidentatul de sursa de joasă tensiune?",
  ["Cu mâinile goale, trăgând de piele", "Cu un obiect metalic", "Cu o cârpă udă",
   "Cu un material uscat și neconductor, stând pe un covor de cauciuc electroizolant sau pe scânduri uscate și folosind, dacă se poate, o singură mână"], 3,
  "De ce 4: ghidul recomandă un material uscat și neconductor, sub picioare un covor de cauciuc electroizolant, scânduri uscate sau cizme electroizolante, și dacă se poate o singură mână.\n"
  "Logica: te izolezi de victimă (material uscat), de pământ (covor sau scânduri) și eviți drumul curentului prin piept (o singură mână).\n"
  "De ce nu 2 și 3: metalul și cârpa udă conduc curentul.\n"
  "Atenție: ghidul spune că și încălțămintea poate fi umedă, deci nu te baza doar pe ea.")

q("M41", "pa", "cap. V.B (Măsuri după scoaterea de sub curent)",
  "Ce faci cu un accidentat prin electrocutare care este conștient după ce a fost scos de sub curent?",
  ["Îl lași să plece acasă, dacă spune că e bine", "Îl trimiți la medic", "Îi dai de băut alcool", "Îl pui să continue lucrul"], 1,
  "De ce 2: ghidul spune că accidentatul conștient se trimite la medic.\n"
  "Logica: curentul poate afecta ritmul inimii și poate provoca arsuri interne care nu se văd imediat. Faptul că „se simte bine” nu e o garanție.\n"
  "Capcana: varianta 1 pare rezonabilă, dar e exact greșeala de evitat.")

q("M42", "pa", "cap. V.B (Măsuri după scoaterea de sub curent)",
  "Unde se verifică pulsul unui accidentat, potrivit ghidului?",
  ["La degetul mare de la picior", "La artera carotidă (pe gât), fără a apăsa excesiv", "Pe frunte", "La ureche"], 1,
  "De ce 2: ghidul spune că pulsul se verifică la artera carotidă, fără a apăsa excesiv.\n"
  "Logica: carotida e o arteră mare, aproape de inimă, unde pulsul se simte și când e slab.\n"
  "Notă (ERC 2021): pentru salvatorii fără pregătire medicală, ghidurile actuale cer să nu pierzi timp căutând pulsul. Dacă persoana nu răspunde și nu respiră normal, suni la 112 și începi compresiile.")

q("M43", "pa", "cap. V.B și V.C",
  "Până când se continuă respirația artificială la un accidentat care nu dă semne de viață?",
  ["5 minute, apoi se renunță", "Până când obosește salvatorul, indiferent de situație",
   "Doar până la prima inspirație", "În mod continuu, până la sosirea medicului"], 3,
  "De ce 4: ghidul spune că respirația artificială trebuie făcută în mod continuu, până la sosirea medicului, și că un accidentat fără semne de viață nu trebuie considerat pierdut.\n"
  "Notă (ERC 2021): resuscitarea (compresii plus respirații) continuă până vine ajutorul specializat, până când persoana începe să respire normal sau până când salvatorul nu mai poate. Dacă există un defibrilator automat (DEA), se folosește cât mai repede.")

q("M44", "pa", "cap. V.C (Respirația artificială)",
  "De ce trebuie acționat foarte repede la un accidentat care nu respiră?",
  ["Pentru că după aproximativ 3 minute fără oxigen creierul se poate leza ireversibil",
   "Pentru că se descarcă bateriile stației", "Nu e nevoie de grabă", "Pentru că medicul nu are voie să intervină după 1 oră"], 0,
  "De ce 1: ghidul spune că trebuie acționat foarte rapid, altfel după 3 minute fără oxigen creierul se lezează ireversibil.\n"
  "Noțiunea: creierul consumă mult oxigen și nu are rezerve. Fiecare minut fără circulație și respirație scade șansele de supraviețuire.")

q("M45", "pa", "ERC 2021, BLS (comparat cu ghidul YO3HEY, cap. V.C–V.D)",
  "Potrivit ghidurilor europene actuale de resuscitare (ERC 2021), care este ritmul compresiilor toracice la un adult?",
  ["70–80 pe minut", "100–120 pe minut", "15 pe minut", "200 pe minut"], 1,
  "De ce 2: ghidurile ERC 2021 cer compresii cu un ritm de 100–120 pe minut și adâncimea de 5–6 cm. Alternanța este de 30 de compresii la 2 respirații.\n"
  "Atenție, diferență față de ghidul YO3HEY: ghidul radioclubului dă valori mai vechi (masaj cardiac 70–80 pe minut; 2 respirații la 15 compresii pentru un singur salvator). Pentru o urgență reală, urmează ghidurile actuale (ERC) și sună la 112.\n"
  "Capcana: 70–80 este ritmul din ghidul vechi. 15 pe minut este ritmul respirațiilor, nu al compresiilor.\n"
  "(Întrebare adăugată de Claude din ghidurile ERC, ca să nu înveți o valoare depășită.)",
  src=f"{ERC}. Ghidul YO3HEY (cap. V.C–V.D) dă valori mai vechi.")

q("M46", "pa", "cap. V.C (Respirația artificială)",
  "Ce metodă de respirație artificială recomandă ghidul radioamatorilor, care de obicei sunt singuri lângă accidentat?",
  ["Metoda gură la gură", "Metoda Silvester, care necesită mai mulți ajutoare", "Nicio metodă, doar se așteaptă medicul", "Stropirea cu apă rece"], 0,
  "De ce 1: ghidul descrie metodele Silvester (care are nevoie de ajutoare), Schäfer (pentru un singur salvator) și Howard (la arsuri pe spate). Pentru radioamatori recomandă metoda gură la gură, fiindcă salvatorul e de obicei singur.\n"
  "De ce nu 3: ghidul subliniază că trebuie acționat imediat. Așteptarea pierde minutele critice.\n"
  "Notă (ERC 2021): azi resuscitarea începe cu compresii toracice (30 de compresii, apoi 2 respirații). Dacă nu poți sau nu știi să faci respirații, fă doar compresii continue și sună la 112.")
