E={}
E['01B63']="""Noțiunea: o linie de transmisie lungă poate fi gândită ca o înșiruire de bucăți foarte mici. Fiecare bucată are o mică inductanță (ΔL) de-a lungul firelor și o mică capacitate (ΔC) între fire. De aici vine impedanța caracteristică, Z0 = √(L/C).
De ce 2: în figură, ΔL apare pe AMBELE conductoare, simetric (sus și jos), cu ΔC între ele. Așa arată o linie bifilară, unde cele două fire sunt identice.
De ce nu 1: la cablul coaxial, conductoarele nu sunt simetrice (unul este tresa de masă), iar schema echivalentă se desenează de obicei cu ΔL doar pe conductorul central."""
SWR="""Noțiunea: dacă impedanța sarcinii (antena) nu este egală cu impedanța caracteristică a cablului, o parte din putere se întoarce spre emițător. Puterea care merge spre antenă și cea care se întoarce formează pe cablu „unde staționare”. SWR (raportul de unde staționare) măsoară această neadaptare. SWR = 1 înseamnă adaptare perfectă; cu cât e mai mare, cu atât adaptarea e mai proastă.
Pentru sarcini rezistive: SWR = impedanța mai mare / impedanța mai mică (se împarte mereu mai marele la mai micul, ca să iasă ≥ 1)."""
E['04B63J']=SWR+"\nCalcul: SWR = 300 / 75 = 4."
E['05B63J']=SWR+"\nCalcul: SWR = 75 / 50 = 1,5."
E['18B63J']=SWR+"\nCalcul: SWR = 50 / 25 = 2. Celelalte variante folosesc formule inventate. Prima confundă coeficientul de reflexie (care aici este (50−25)/(50+25) = 1/3, de unde SWR = (1+1/3)/(1−1/3) = 2, tot 2)."
E['10B63']="""Noțiunea: pe un cablu ideal (fără pierderi și fără neregularități), raportul dintre unda reflectată și cea directă rămâne același pe toată lungimea. Tensiunea variază de la un punct la altul (maxime și minime), dar raportul dintre maxim și minim, adică SWR, nu se schimbă.
De ce 1: SWR este constant pe toată lungimea."""
E['11B63']="""Noțiunea: pe un cablu cu pierderi, unda reflectată pierde putere de două ori: o dată la dus spre antenă și încă o dată la întoarcerea spre emițător. La emițător ajunge deci o undă reflectată „slăbită”, iar SWR măsurat acolo pare mai bun decât este în realitate la antenă.
De ce 1: la emițător, SWR este mai mic sau cel mult egal cu cel de la antenă.
În practică: un SWR foarte bun la emițător cu un cablu lung poate ascunde o antenă prost adaptată."""
E['12B63']="""Noțiunea: impedanța caracteristică (Z0, de exemplu 50 Ω sau 75 Ω) este o proprietate a cablului, dată de dimensiuni și de dielectric. Nu depinde de lungime.
De ce 2: dacă pui la capătul cablului o sarcină egală cu Z0, toată energia este absorbită și nimic nu se reflectă.
De ce nu 1: Z0 nu se măsoară „pe metru”."""
E['13B63']="""Noțiunea: SWR-ul de pe cablu este stabilit de raportul dintre impedanța antenei și impedanța cablului, adică de ceea ce se întâmplă la capătul dinspre antenă. Un adaptor (transmatch, tuner) pus la emițător face ca emițătorul să „vadă” 50 Ω, dar nu schimbă nimic pe cablu.
De ce 2: SWR-ul pe fider rămâne același. Ca să îl îmbunătățești, adaptarea trebuie făcută la antenă."""
E['14B63L']="""Noțiunea: reflectometrul măsoară separat puterea care pleacă spre antenă (directă) și puterea care se întoarce (reflectată). Puterea care rămâne efectiv în cablu și antenă este diferența dintre ele.
Calcul: 150 W − 25 W = 125 W."""
E['21B63']="""Noțiunea: SWR se definește chiar ca raportul dintre tensiunea maximă și cea minimă de pe linie (de aici numele, raportul undelor staționare de tensiune, VSWR).
Calcul: SWR = Umax / Umin = 100 / 50 = 2."""
DIE="""Noțiunea: izolatorul dintre conductoarele cablului (dielectricul) absoarbe o mică parte din energie la fiecare oscilație. Cu cât frecvența e mai mare, cu atât sunt mai multe oscilații pe secundă și pierderile cresc. De aceea același cablu pierde mult mai mult în UHF decât în HF."""
E['22A63M']=DIE+"\nDe ce 1: dacă frecvența scade, pierderile în dielectric scad."
E['23A63M']=DIE+"\nDe ce 2: dacă frecvența crește, pierderile în dielectric cresc."
ZON="""Cum citești figura: emițătorul este la stânga. Unda de sol (directă) acoperă o distanță mică în jurul stației (zona 1). Unda spațială urcă, se reflectă în ionosferă și coboară mult mai departe (zona 3). Între cele două rămâne o zonă unde nu ajunge niciuna (zona 2), numită „zona de tăcere” (skip zone)."""
E['01B70J']=ZON+"\nDe ce 2: zona 2 este zona de tăcere."
E['02B70J']=ZON+"\nDe ce 1: zona 1, cea din apropiere, este acoperită de unda directă."
E['03B70J']=ZON+"\nDe ce 3: zona 3, cea îndepărtată, este atinsă prin salt, după reflexia în ionosferă."
E['04B70J']=ZON+"\nDe ce 3: noaptea stratul D, care ziua absoarbe frecvențele joase, dispare. Atunci banda de 80 m se propagă prin reflexie ionosferică la distanțe mari, adică în zona 3. Ziua, pe 80 m se lucrează mai ales la distanțe mici. (Explicație reconstruită de Claude.)"
E['08B70K']="""Noțiunea: E sporadic înseamnă „nori” mici, foarte ionizați, care apar neregulat în stratul E (mai ales vara). Ei reflectă frecvențe mai înalte decât reflectă stratul E în mod normal. Efectul se observă cel mai des în banda de 6 m (50 MHz), mai rar pe 2 m.
De ce 2: banda de 6 m. Pe 20 m și 80 m, reflexia în ionosferă este oricum un fenomen obișnuit, nu ceva special."""
FS="""Noțiunea: semnalul poate ajunge la receptor pe mai multe drumuri prin ionosferă. Aceste semnale se adună și se scad diferit la fiecare frecvență din banda ocupată. Rezultă „fadingul selectiv”: unele frecvențe din semnal dispar, altele nu, iar semnalul se distorsionează. Cu cât semnalul ocupă o bandă mai largă, cu atât efectul se simte mai mult."""
E['13B70L']=FS+"\nDe ce 2: FM (F3E) și AM (A3E) ocupă cele mai largi benzi dintre variante. AM are în plus o purtătoare care, dacă dispare, distorsionează puternic sunetul. CW, SSB și modurile digitale înguste sunt mai puțin afectate."
E['14B70L']=FS+"\nDe ce 1: efectul este mai pronunțat totdeauna la semnalele de bandă largă."
AUR="""Noțiunea: soarele emite particule încărcate (vântul solar). Câmpul magnetic al Pământului le dirijează spre poli, unde ionizează aerul la înălțimea stratului E (≈ 100 km). Acolo apar luminile aurorei. Zona ionizată reflectă undele VHF, dar o face „neregulat”, așa că semnalele se aud distorsionate, cu un sunet ca un fâșâit."""
E['17B70M']=AUR+"\nDe ce 3: aurora este cauzată de bombardamentul cu particule emise de soare."
E['18B70M']=AUR+"\nDe ce 2: aurora este spre polul nord, deci antena se îndreaptă spre nord."
E['19B70M']=AUR+"\nDe ce 3: aurora se formează la înălțimea stratului E."
E['20B70M']=AUR+"\nDe ce 1: CW (telegrafia) rămâne inteligibilă chiar și cu distorsiunile aurorei. Vocea (SSB, FM) devine greu de înțeles."
E['21B70N']="""Noțiunea: densitatea aerului scade cu înălțimea, așa că undele radio de VHF/UHF se curbează puțin spre pământ (refracție). Ajung astfel ceva mai departe decât linia dreaptă până la orizont.
De ce 4: orizontul radio depășește orizontul geometric prin curbarea traseului undelor. Straturile E și F țin de reflexia ionosferică, care este alt fenomen."""
E['22B70N']="""Fapt de reținut: din cauza curburii undelor în atmosferă, orizontul radio este cu aproximativ 15% mai departe decât orizontul geometric. În calcule se folosește un „Pământ fictiv” cu raza de 4/3 din cea reală.
De ce 1: aproximativ 15%."""
E['23B70']="""Noțiunea: în VHF, undele nu se reflectă de obicei în ionosferă. Ele merg aproape în linie dreaptă, cu puțină refracție troposferică. Chiar și în condiții bune, legăturile obișnuite sunt limitate la câteva sute de kilometri, până pe la ~1000 km.
De ce 1: răspunsul oficial este 1000 km."""
E['24B70']="""Noțiunea: uneori (de exemplu la inversiuni de temperatură, când aerul cald stă peste aer rece) troposfera formează un „canal” care ghidează undele VHF pe distanțe foarte mari, mult peste orizont. Fenomenul se numește ducting troposferic.
De ce 3: aceasta este cauza cea mai probabilă.
De ce nu celelalte: absorbția în stratul D slăbește semnalele (nu le duce mai departe), rotația Faraday schimbă polarizarea, iar difracția pe creastă ajută doar puțin, peste un munte."""
