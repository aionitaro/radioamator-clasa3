E={}
CON="""Noțiunea: un tranzistor are trei terminale. Într-un amplificator, semnalul intră pe unul, iese pe altul, iar al treilea este „comun” intrării și ieșirii, adică legat la masă din punct de vedere al semnalului (direct sau printr-un condensator mare). Conexiunea poartă numele acestui terminal comun.
• Bipolar: bază (B), emitor (E, cel cu săgeată), colector (C).
• FET: poartă sau grilă (G), sursă (S), drenă (D)."""
E['01A26']=CON+"\nÎn figură: intrarea (In) este pe bază, ieșirea (Out) pe colector, iar emitorul (cel cu săgeată) merge direct la linia de masă de jos. Emitorul este comun, deci răspunsul este 3.\nNotă: „drenă comună” nu se poate aplica, pentru că drena există doar la FET."
E['02A26']=CON+"\nÎn figură: grila (terminalul de jos, cu săgeată) merge direct la linia de masă, deci este comună intrării și ieșirii. Răspunsul este 1, grilă comună.\nDe ce nu 2 și 4: „bază” și „emitor” sunt terminale de tranzistor bipolar, nu de FET."
E['03B26']=CON+"""
În figură: terminalul cu săgeată (emitorul) este cel de sus, unde se ia ieșirea prin condensatorul din dreapta. Colectorul este jos și ajunge la masă printr-un condensator (decuplat), deci pentru semnal colectorul este „la masă”. Intrarea este pe bază, prin condensatorul din stânga. Rezultă conexiunea colector comun (repetor pe emitor), răspunsul 2.
Atenție: figura e mică, iar tranzistorul pare desenat „invers”. Uită-te după săgeată ca să găsești emitorul. (Interpretare a figurii făcută de Claude.)"""
SYM="""Regula săgeții (o singură regulă pentru toate tipurile): săgeata arată sensul de la zona P spre zona N.
• Săgeata intră în simbol: elementul pe care îl atinge este de tip N.
• Săgeata iese din simbol: elementul este de tip P.
Cum recunoști tipul de simbol:
• Bipolar: are B, C, E, cu săgeata pe emitor. NPN = săgeata iese („Nu Pătrunde”), PNP = săgeata intră („Pătrunde”).
• JFET: are G, D, S, iar săgeata e pe grilă, pe o linie de canal continuă. Săgeata spre canal (intră) = canal N, săgeata în afară = canal P.
• MOSFET: are G, D, S, iar grila este o linie separată de canal (izolată), cu săgeata pe substrat (bulk). Săgeata intră = canal N, săgeata iese = canal P. Variantele cu G1 și G2 sunt MOSFET-uri cu două porți.
• TUJ (unijoncțiune): are terminalele E, B1, B2, cu săgeata pe emitor înclinată. Săgeata spre bare (intră) = bază de tip N, săgeata în afară = tip P."""
for k,a,what in [('04B26J','B','JFET canal N'),('05B26J','C','JFET canal P'),('06B26J','A','MOSFET canal N'),('07B26J','D','MOSFET canal P'),
 ('08B26J','A','TUJ cu bază N'),('09B26J','B','MOSFET canal P'),('10B26J','C','MOSFET canal N'),('11B26J','D','TUJ cu bază P'),
 ('12A26K','A','bipolar PNP'),('15A26K','D','bipolar NPN'),('17B26L','B','MOSFET canal P'),('18B26L','C','MOSFET canal N'),
 ('20B26M','A','JFET canal N'),('21B26M','B','TUJ cu bază P'),('22B26M','C','TUJ cu bază N'),('23B26M','D','JFET canal P'),
 ('24A26N','A','bipolar PNP'),('25B26N','B','JFET canal P'),('26B26N','C','JFET canal N'),('27A26N','D','bipolar NPN')]:
    E[k]=SYM+f"\nRăspunsul oficial: simbolul {a} este {what}. Verifică-l pe figură: întâi identifici tipul după litere (B/C/E, G/D/S sau E/B1/B2), apoi te uiți în ce sens e săgeata.\nFigurile din listă sunt mici. Dacă nu distingi sensul săgeții, mărește imaginea."
E['01B27']="""Noțiunea: căldura pleacă de pe radiator în două feluri: prin aerul care îl atinge (convecție) și prin radiație (ca razele unui calorifer). O suprafață mată și neagră radiază căldura mult mai bine decât una lucioasă.
De ce 4: eloxarea în negru îmbunătățește transmisia căldurii, prin radiație.
De ce nu celelalte: prețul sau protecția la oxidare nu sunt motivul alegerii culorii negre."""
E['02B27']="""Noțiunea: aerul cald urcă. Dacă aripioarele sunt verticale, aerul încălzit urcă liber printre ele și aer rece intră de jos (efect de „coș”). Aripioarele orizontale ar bloca acest curent.
De ce 4: totdeauna verticale."""
E['03B27']="""Noțiunea: între capsula tranzistorului și radiator rămân mereu mici goluri de aer, iar aerul conduce foarte prost căldura. Pasta termoconductoare umple aceste goluri.
De ce 1: pasta îmbunătățește transmisia termică.
De ce nu 4: pasta nu izolează electric. Pentru izolare se folosesc foițe de mică sau de silicon."""
LOG="""Cum recunoști simbolurile:
• Triunghi = amplificator sau separator (buffer). Triunghi cu cerculeț la ieșire = INVERSOR (NOT).
• Formă de „D” (spate drept, față rotundă) = ȘI (AND).
• Formă de „scut” (spate curbat, vârf ascuțit) = SAU (OR).
• Un cerculeț mic la ieșire neagă rezultatul: ȘI + cerculeț = ȘI-NU (NAND), SAU + cerculeț = SAU-NU (NOR).
Cerculețele de la intrări neagă intrările, nu ieșirea. Așa arată de exemplu variantele B și D din unele figuri."""
E['01B28J']="""Noțiunea: amplificatorul se desenează ca un triunghi cu vârful spre ieșire. Amplificatorul operațional are două intrări (inversoare „−” și neinversoare „+”) și o ieșire.
Răspunsul oficial este A. În figura din listă, A și D sunt amândouă triunghiuri cu două intrări, iar diferența de desen e greu de văzut. Reține perechea: la întrebarea despre amplificatorul operațional răspunsul e A, la cea despre „amplificator în general” (aceeași figură) e D. Variantele B (ȘI) și C (SAU) sunt porți logice. (Observație Claude: figura sursă este ambiguă.)"""
E['04B28J']=E['01B28J'].replace("Răspunsul oficial este A.","Răspunsul oficial este D.")
E['05B28J']=LOG+"\nÎn figură: A are formă de D, deci este ȘI (AND). B este separator, C este SAU, iar D este inversor."
E['06B28J']=LOG+"\nÎn figură: B este un triunghi fără cerculeț, deci separator (buffer), care doar „copiază” semnalul. D, cu cerculeț, este inversor."
E['11B28J']=LOG+"\nÎn figură: A are formă de D, deci este ȘI (AND)."
E['12B28J']=LOG+"\nÎn figură: B este un triunghi cu cerculeț la ieșire, deci INVERSOR (NOT). C, fără cerculeț, este separator."
E['13B28J']=LOG+"\nÎn figură: C este un triunghi fără cerculeț, deci SEPARATOR (buffer)."
E['15B28J']=LOG+"\nÎn figură: A are formă de D și cerculeț la ieșire, deci ȘI-NU (NAND). D este SAU cu cerculeț, adică SAU-NU."
E['16B28J']=LOG+"\nÎn figură: B are formă de scut, fără cerculeț, deci SAU (OR)."
E['17B28J']=LOG+"\nÎn figură: D are formă de scut și cerculeț la ieșire, deci SAU-NU (NOR)."
E['18B28J']=LOG+"\nÎn figură: A este un triunghi cu cerculeț la ieșire, deci INVERSOR (NOT)."
E['19B28J']=LOG+"\nÎn figură: C are formă de D, fără cerculețe, deci ȘI (AND). D are aceeași formă, dar cu cerculețe pe intrări, deci este altă funcție."
