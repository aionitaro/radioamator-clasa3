E={}
CALL="""Logica unei legături în telegrafie: cine cheamă, „DE” (de la), cine sunt eu, apoi o invitație („K” = te rog, transmite). Ordinea este mereu: CORESPONDENTUL, apoi DE, apoi EU."""
E['P01']="Regula: CQ se repetă cel mult de 3 ori, iar indicativul propriu tot de cel mult 3 ori. Repetarea ajută stațiile care acordă receptorul să te prindă, dar fără să ocupi frecvența inutil.\n"+CALL
E['P02']="Regula: K înseamnă „invitație la transmitere”, adică „aștept răspunsul”. SK înseamnă sfârșitul legăturii, AR sfârșitul transmisiunii, iar R „recepționat”.\n"+CALL
E['P03']=CALL+"\nLa apelul general, „corespondentul” este oricine (CQ). Ordinea este deci: CQ, DE, indicativul propriu, K. Exemplu: „CQ CQ CQ DE YO3ABC YO3ABC YO3ABC K”."
E['P04']="Regula: „CQ DX” cheamă stații îndepărtate (de obicei de pe alt continent). Se poate adăuga și prefixul unei țări sau prescurtarea unui continent, de exemplu „CQ NA” pentru America de Nord."
E['P05']="Regula: în concursuri, CQ poate fi înlocuit cu un cuvânt cerut de regulamentul concursului, de exemplu „CQ TEST” sau „TEST”. Așa cei care ascultă știu imediat că e vorba de un concurs."
E['P06']=CALL+"\nLa apelul cu adresă, corespondentul este o anumită stație. Exemplu: „YO8XYZ YO8XYZ DE YO3ABC YO3ABC K”."
E['P07']="Regula: în condiții grele de propagare, apelul se poate repeta, dar de cel mult 10 ori. Limita există ca să nu blochezi frecvența."
E['P08']=CALL+"\nLa răspuns, „corespondentul” este cel care te-a chemat. Exemplu: dacă YO3ABC a chemat, YO8XYZ răspunde „YO3ABC DE YO8XYZ K”."
E['P09']="Regula: la începutul și la sfârșitul fiecărui mesaj se transmite indicativul corespondentului, DE și indicativul propriu. Așa oricine ascultă știe în orice moment cine vorbește cu cine (identificarea stațiilor este obligatorie)."
E['P10']="Regula din procedurile recomandate: traficul se poate desfășura în orice limbă. În practică se folosesc mult engleza și prescurtările internaționale, dar nu sunt obligatorii."
E['P11']="Noțiunea: BK (break-in) permite o conversație rapidă, „în ping-pong”, fără să repeți la fiecare schimb indicativele complete. Stația care termină transmite BK, iar cealaltă răspunde cu BK și continuă."
E['P12']="Regula: în schimburile foarte scurte, mai ales în concursuri, se poate sări peste „preambul” (indicative și DE) și se intră direct în mesaj, de exemplu în schimbul de rapoarte."
E['P13']=CALL+"\nLa final se adaugă SK, „sfârșitul transmiterii”, transmis legat ca un singur semn: ···–·–. Exemplu: „YO8XYZ DE YO3ABC SK”."
E['P14']="Noțiunea: K invită pe oricine să transmită. KN înseamnă „transmite DOAR stația chemată”, deci alte stații să nu intervină."
E['P15']="Regula: în fonie se aplică aceleași proceduri ca în telegrafie, dar prescurtările se rostesc ca atare („de la”, „trec pe recepție”). Literele indicativelor se rostesc cu alfabetul fonetic internațional. Exemplu: YO3ABC devine „Yankee Oscar Trei Alfa Bravo Charlie”."
DIS="Context: traficul de primejdie se folosește în situații excepționale, când viața sau bunurile oamenilor sunt în pericol. Prescurtările specifice radioamatorilor sunt QRRR (semnal de primejdie) și RRR (confirmarea recepției lui). SOS și MAYDAY sunt rezervate serviciilor maritim și aeronautic."
E['P16']=DIS+"\nRegula: în apelul general, CQ se înlocuiește cu QRRR, transmis de trei ori."
E['P17']=DIS+"\nRegula: răspunsul la apelul de primejdie conține, înainte de K, prescurtarea RRR urmată de QRRR."
E['P18']=DIS+"\nRegula: oprești imediat emisia proprie și notezi mesajul. Dacă după o așteptare nu răspunde nimeni, răspunzi tu și faci tot ce poți ca să ajuți."
E['P19']=DIS+"\nRegula: în afara benzilor de radioamator nu ai voie să emiți. Ai voie să asculți, să notezi și, dacă nimeni nu răspunde, să anunți telefonic autoritățile competente."
E['P20']=DIS+"\nRegula: SOS și MAYDAY sunt interzise radioamatorilor."
PH="Alfabetul fonetic internațional (NATO/ITU) dă fiecărei litere un cuvânt-cod. Cuvintele sunt alese așa încât să nu poată fi confundate între ele, chiar la semnal slab: Alfa, Bravo, Charlie, Delta, Echo, Foxtrot, Golf, Hotel, India, Juliett, Kilo, Lima, Mike, November, Oscar, Papa, Quebec, Romeo, Sierra, Tango, Uniform, Victor, Whiskey, X-ray, Yankee, Zulu.\nVariantele greșite sunt nume sau cuvinte plauzibile, dar nu fac parte din alfabetul oficial."
for k in ['P21','P22','P23','P24','P25','P26']: E[k]=PH
Q="""Codul Q: grupuri de trei litere care încep cu Q și înlocuiesc fraze întregi. Cu semn de întrebare sunt întrebări, fără semn sunt răspunsuri sau afirmații. De reținut din programă:
• QRM = interferențe de la alte stații. QRN = paraziți atmosferici (descărcări electrice).
• QRO = mărește puterea. QRP = micșorează puterea.
• QRS = transmite mai rar. QRT = încetează transmisia. QRV = sunt gata. QRX = te chem din nou la…
• QRZ = cine mă cheamă? QSB = semnalul are fading. QSL = confirm recepția.
• QSO = pot comunica direct cu… QSY = schimb frecvența. QTH = poziția (locul) stației.
Truc: QRM vine de la „Man-made” (făcut de om), QRN de la „Natural”."""
for k in ['P27','P28','P29','P30','P31','P32','P33','P34','P35','P36','P37','P38']: E[k]=Q
AB="""Prescurtări uzuale (programa CEPT Novice, cap. B.3): 73 = salutări, 88 = sărutări, TNX/TKS = mulțumesc, PSE = vă rog, R = recepționat, OM = prieten, CQ = apel general, DX = distanță mare, RST = raportul despre inteligibilitate, tărie și ton, K = invitație la transmitere, SK/VA = sfârșitul transmiterii, AR = sfârșit de transmisiune, BK = întrerupere.
Atenție: „73” se folosește singur, fără „s” („73s” este o greșeală frecventă)."""
for k in ['P39','P40','P41','P42','P43','P44','P45','P46']: E[k]=AB
IND="""Indicativul unui radioamator român are trei părți: prefixul YO, o cifră care arată zona (județul de domiciliu) și un sufix de 1–3 litere. Exemplu: YO3ABC înseamnă București sau Ilfov (cifra 3).
Cifrele de zonă: 2 = Arad, Caraș-Severin, Hunedoara, Timiș; 3 = București și Ilfov; 4 = Brăila, Constanța, Galați, Tulcea, Vrancea; 5 = Alba, Bihor, Bistrița-Năsăud, Cluj, Maramureș, Satu Mare, Sălaj; 6 = Brașov, Covasna, Harghita, Mureș, Sibiu; 7 = Argeș, Dolj, Gorj, Mehedinți, Olt, Vâlcea; 8 = Bacău, Botoșani, Iași, Neamț, Suceava, Vaslui; 9 = Buzău, Călărași, Dâmbovița, Giurgiu, Ialomița, Prahova, Teleorman."""
E['P47']=IND
E['P48']=IND
MOB="Sufixe după bară (Decizia 245, anexa IV.5): /P = portabil terestru, /M = mobil terestru (de exemplu din mașină), /MM = mobil maritim sau fluvial, /AM = mobil aeronautic (din avion). Exemplu: YO3ABC/P."
for k in ['P49','P50','P51']: E[k]=MOB
E['P52']="Regula: pe durata legăturii, indicativul se transmite obligatoriu. La o emisie mai lungă, se repetă la cel mult 10 minute, ca oricine ascultă să poată identifica sursa."
E['P53']="Regula: semnalele de test sunt permise, dar înainte asculți ca să fii sigur că frecvența e liberă și nu deranjezi o legătură existentă. Pentru reglaje lungi se folosește o antenă artificială (sarcină neradiantă)."
E['P54']="Regula: dacă testul deranjează totuși o legătură existentă, îl oprești la prima cerere a oricărui participant la acea legătură. Nu este nevoie de intervenția ANCOM."
REP="Ordinea priorităților pe un repetor (anexa IV.28): 1) traficul de urgență, care are prioritate absolută și la care toți ceilalți trec pe recepție; 2) apelul de urgență de la o stație portabilă, care are prioritate față de stațiile mobile și fixe; 3) stațiile mobile, care au prioritate față de cele fixe."
E['P55']=REP
E['P56']=REP
E['P57']="Regula (anexa IV.29): pe repetor se lasă pauze între transmisii, ca să poată intra și alte stații, mai ales una cu o urgență. Dacă cineva face un apel de urgență, stațiile prezente trebuie să confirme recepția."
E['P58']="Regula (anexa IV.8): la radioclub transmiți fie indicativul clubului (exemplu: YO3KAA), fie indicativul clubului / indicativul tău (YO3KAA/YO3ABC). Indicativul propriu singur se poate folosi numai cu acordul responsabilului, iar acest lucru se notează în jurnal."
CL="Clasele (Decizia 245, art. 10): I și II = HAREC (echivalent CEPT complet), III = CEPT Novice, IV = CEPT Entry-Class. Clasa a III-a, cea pentru care te pregătești, este „Novice”."
for k in ['R01','R02','R03','R04']: E[k]=CL
EX="Despre examen (Decizia 245, art. 11–15): sesiuni semestriale, înscriere cu cel puțin 5 zile lucrătoare înainte, sub 14 ani doar clasa a IV-a. Trebuie promovate toate probele. Probele căzute se pot repeta în cel mult 1 an. Rezultatele apar în cel mult 15 zile lucrătoare, iar contestațiile se depun în 3 zile lucrătoare."
for k in ['R05','R06','R07','R08','R09','R15']: E[k]=EX
PRB="Proba de clasa a III-a (art. 14 alin. (2)): radiotehnică 16 întrebări (minimum 12), protecția muncii 10 (minimum 7), proceduri 8 (minimum 6), reglementări 20 (minimum 15). Ca regulă, trebuie să răspunzi corect la circa 3 din 4 întrebări la fiecare probă.\nCapcană: la clasele I și II, radiotehnica are 20/15 și reglementările 25/20."
for k in ['R10','R11','R12','R13']: E[k]=PRB
E['R14']="Regula (art. 14 alin. (4)): fiecare întrebare are 4 variante și numai una este corectă și completă. Pe site-ul acesta este la fel."
AUT="Autorizarea (art. 17–20, 29, 33): fără autorizație nu poți emite. Pentru clasa a III-a îți trebuie certificatul de clasa a III-a. Autorizația e valabilă 5 ani. Prelungirea se cere cu cel puțin 30 de zile înainte de expirare, dar nu mai devreme de 6 luni. Indicativul nereînnoit îți rămâne rezervat 5 ani. Un indicativ retras la cerere nu se dă altcuiva timp de 5 ani."
for k in ['R16','R17','R18','R25','R26','R27']: E[k]=AUT
E['R19']="Regula (art. 12 alin. (5)): nu poți sări peste clase. Pentru examenul de clasa a II-a trebuie să ai autorizația de clasa a III-a de cel puțin 12 luni. Aceeași regulă se aplică de la clasa a II-a la clasa I."
SUF="Sufixe (art. 4–5): sufix de 2 litere doar pentru clasele I și II. Stațiile individuale au sufixe de 2–3 litere, iar prima literă nu poate fi K. Radiocluburile au 3 litere, prima fiind K (exemplu: YO3KAA). Indicativele speciale folosesc YP, YQ, YR sau YO0 / YO1 și se cer cu minimum 30 de zile înainte."
for k in ['R20','R21','R22','R23','R24']: E[k]=SUF
FOR="Radioamatorii străini (art. 26–28): cei cu autorizație CEPT, CEPT Novice sau Entry-Class pot emite în România pe baza autorizației lor. Indicativul folosit este YO/indicativul propriu (exemplu: YO/DL1ABC). Dacă vin dintr-o țară cu convenție de reciprocitate fără echivalare de clase, sunt considerați de clasa a III-a și trebuie să anunțe ANCOM înainte."
for k in ['R28','R29','R30']: E[k]=FOR
E['R31']="Regula (art. 23 alin. (2)): responsabilul radioclubului trebuie să aibă clasa I sau a II-a, iar ajutorul lui poate avea clasa I, a II-a sau a III-a. Deci, cu clasa a III-a poți fi ajutor de responsabil."
PW="Puteri maxime pentru clasa a III-a (anexa, tabel): în benzile HF (1,8–29,7 MHz) 100 W; pe 50 MHz și 144–146 MHz tot 100 W; pe 70 MHz 20 W (pentru toate clasele); de la 430 MHz în sus 50 W; pe 136 kHz și 472 kHz 1 W PAR. Puterea mărită (1000 W) este doar pentru clasa I, cu autorizare.\nTruc: clasa a III-a are jumătate din puterea clasei a II-a (200 W în HF) și dublul celei a clasei a IV-a (50 W)."
for k in ['R32','R33','R34','R35','R36','R37','R38','R60']: E[k]=PW
E['R59']="Noțiunea: „primar” înseamnă că serviciul de amator are prioritate în bandă. „Secundar” înseamnă că poate folosi banda doar fără să deranjeze serviciile primare. În tabel, 1830–1850 kHz este primară pentru amatori."
E['R39']="Definiția (anexa I.3): lărgimea de bandă ocupată este banda în care se concentrează 99% din puterea medie. Câte 0,5% rămân în afara ei, de o parte și de alta."
E['R40']="Regula: la reglaje se folosește o sarcină artificială neradiantă, adică un „rezistor mare” de 50 Ω care transformă puterea în căldură în loc să o emită. Așa nu deranjezi pe nimeni cât timp faci reglajele."
E['R41']="Regula (anexa IV.19): radioamatorii vorbesc numai cu alți radioamatori și numai în benzile de amator. Legăturile cu alte servicii (taxi, aviație, poliție) sunt interzise."
E['R42']="Regula (anexa IV.7¹): comunicațiile de amator trebuie să fie „în clar”, ca oricine să le poată înțelege. Singura excepție sunt comenzile către sateliții de amator, care trebuie protejate."
LOG="Jurnalul de trafic (anexa IV.23): este obligatoriu când operezi la radioclub sau pe stația altcuiva. Trebuie să cuprindă cel puțin data, ora UTC, banda și indicativele ambilor corespondenți. Poate fi pe hârtie sau electronic."
for k in ['R43','R44']: E[k]=LOG
EM="Frecvențele de urgență recomandate (anexa V.3): 3705 kHz, 3760 kHz, 7110 kHz, 14300 kHz, 18160 kHz, 21360 kHz, 28360 kHz și 145,225 MHz. Merită să le memorezi pe cele din 80 m, 40 m și 2 m."
for k in ['R45','R46']: E[k]=EM
E['R47']="Regula (anexa IV.25): radioamatorii trebuie să respecte limitele de expunere a populației la câmp electromagnetic din Ordinul Ministerului Sănătății nr. 1193/2006."
E['R48']="Regula (anexa IV.26): emisiile neesențiale (armonici, emisii parazite) trebuie să respecte Apendicele 3 din Regulamentul Radiocomunicațiilor UIT."
E['R49']="Regula (anexa IV.27): dacă produci interferențe, iei măsuri. Exemple: reduci puterea, pui filtre, modifici antena, schimbi cablurile sau conectorii, schimbi amplasamentul sau echipamentul. Mărirea puterii agravează interferențele."
E['R50']="Regula (anexa IV.1): după amplasament, stațiile sunt fixe (într-un loc fix), mobile (în vehicul) sau portabile (montate temporar, de exemplu pe un munte)."
E['R51']="Regula (anexa IV.16): oricine deține o stație radio de amator, chiar dacă doar o împrumută altora, trebuie să fie radioamator."
LAW="Legea 356/2018 stabilește obligațiile radioamatorilor și amenzile pentru încălcarea lor. Controlul îl face ANCOM. Câteva obligații: transmiți corect indicativul, nu transmiți conținut comercial sau insultător, nu interceptezi și nu divulgi mesajele altor servicii, nu folosești stația altcuiva fără acord scris, păstrezi copie audio a traficului un an (în condițiile stabilite de actele normative), ții jurnalul și faci reglajele pe antenă artificială."
for k in ['R52','R53','R54','R55','R56','R57','R58']: E[k]=LAW
