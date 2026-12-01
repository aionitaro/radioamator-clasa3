E={}
E['01A21']="""Noțiunea: un rezistor „se opune” trecerii curentului. Pentru o tensiune dată, cu cât R e mai mare, cu atât curentul e mai mic (I = U / R).
De ce 4: rolul de bază al rezistorului este să limiteze curentul (sau să creeze o cădere de tensiune).
De ce nu celelalte: sarcina electrică o stochează condensatorul. Rezistorul nu are nicio legătură cu prevenirea câmpului magnetic. Adaptarea de impedanță se face cu transformatoare sau cu circuite LC."""
E['02A21J']="""Noțiunea: ohmul (Ω) este unitatea rezistenței electrice. 1 Ω este rezistența prin care trece 1 A când aplici 1 V.
De ce nu celelalte: admitanța, susceptanța și conductanța sunt „inversele” rezistenței sau ale reactanței. Ele se măsoară în siemens (S), nu în ohmi."""
E['03A21J']="De ce 4: rezistența se măsoară în ohmi (Ω). Amperul măsoară curentul, voltul tensiunea, iar joule-ul energia."
E['04B21']="""Noțiunea: fiecare material de rezistor are un „coeficient de temperatură”. Poate fi pozitiv (rezistența crește la cald) sau negativ (rezistența scade la cald).
De ce 2: depinde de coeficientul de temperatură al rezistorului. Variantele cu „totdeauna” sunt prea absolute."""
POT="""Noțiunea: un potențiometru liniar își schimbă rezistența proporțional cu rotirea (jumătate de cursă înseamnă jumătate din rezistență). Unul logaritmic își schimbă rezistența „încet la început și repede la final”, ca să se potrivească cu felul în care urechea percepe tăria sunetului."""
E['13B21L']=POT+"\nDe ce 3: pentru reglajul curentului vrei o variație uniformă, deci un potențiometru liniar."
E['14B21L']=POT+"\nDe ce 1: pentru reglajul tensiunii vrei tot o variație uniformă, deci un potențiometru liniar."
E['15B21L']=POT+"\nDe ce 1: urechea percepe sunetul logaritmic, așa că pentru volum se folosește un potențiometru logaritmic. Astfel volumul pare să crească uniform când rotești butonul."
E['05A22K']="""Noțiunea: condensatorul este format din două plăci separate de un izolator. Când îl încarci, între plăci apare un câmp electric (electrostatic) care păstrează energie.
De ce 3: condensatorul stochează energie în câmp electrostatic. Bobina (inductorul) o stochează în câmp magnetic. „Butelia de Leyda” este un condensator vechi, nu un inductor."""
E['06A22K']="Noțiunea: energia din condensator este W = C·U²/2. Ca orice energie, se măsoară în jouli (J).\nDe ce nu celelalte: coulombul măsoară sarcina, wattul puterea, iar voltul tensiunea."
E['07A22L']="""Noțiunea: faradul (F) este unitatea capacității unui condensator. În practică se folosesc subunități: μF (micro), nF (nano), pF (pico).
De ce nu 4: capacitatea unui acumulator înseamnă altceva (cantitate de sarcină) și se măsoară în A·h."""
E['08A22L']="De ce 3: capacitatea condensatoarelor se măsoară în farazi (F). Coulombul măsoară sarcina, joule-ul și ergul măsoară energia."
E['12B22']="""Noțiunea: un condensator electrolitic real lasă să treacă un mic „curent de scurgere”, ca și cum ar avea o rezistență foarte mare în paralel. În curent continuu, două condensatoare în serie se comportă ca un divizor de tensiune format din aceste rezistențe de scurgere.
De ce 2: condensatorul cu pierderi mai mici are rezistența de scurgere mai mare, deci pe el cade o tensiune mai mare (la un divizor, pe rezistența mai mare cade mai multă tensiune).
În practică: de aceea se pun rezistoare de egalizare în paralel cu fiecare condensator."""
E['01B23']="""Noțiunea: un ecran metalic din jurul bobinei este străbătut de câmpul ei magnetic variabil. În ecran apar curenți turbionari care produc un câmp opus și „slăbesc” câmpul bobinei.
De ce 4: inductanța scade întotdeauna. Cu cât ecranul e mai aproape, cu atât scade mai mult."""
TUR="""Noțiunea: frecvența de rezonanță a unui circuit LC este f = 1 / (2π√(LC)). Pe un tor, inductanța crește cu pătratul numărului de spire: L = AL·w². Rezultă că, la același condensator, f este invers proporțională cu w: dublezi spirele și frecvența se înjumătățește.
Formula practică: w_nou = w_vechi × f_vechi / f_nou."""
E['02B23J']=TUR+"\nCalcul: w = 10 × 7 / 14 = 5 spire."
E['03B23J']=TUR+"\nCalcul: w = 10 × 7 / 3,5 = 20 spire."
E['04B23J']=TUR+"\nCalcul: w = 12 × 7 / 21 = 4 spire."
E['05B23J']=TUR+"\nCalcul: w = 6 × 30 / 10 = 18 spire."
E['08B23L']="""Noțiunea: AL („factorul de inductanță”) este o constantă dată de fabricantul miezului. Ea spune ce inductanță obții pe acel miez: L = AL × w², unde w este numărul de spire. Se dă de obicei în nH/spiră².
De ce 2: AL este factorul de inductanță al miezului."""
E['01B24']="""Noțiunea: un transformator transformă impedanța cu PĂTRATUL raportului de spire: Z_primar / Z_secundar = (N1/N2)².
Calcul: raportul de impedanțe este 4000 / 40 = 100, deci raportul de spire este √100 = 10, adică 10:1.
Capcana: 100:1 ar fi raportul impedanțelor, nu al spirelor."""
TRP="""Noțiunea: un transformator ideal nu are pierderi, deci puterea luată din rețea este egală cu puterea dată în secundar. Tensiunea primarului și cea a secundarului nu contează pentru putere: el schimbă tensiunea și curentul, dar nu și puterea."""
E['02B24L']=TRP+"\nCalcul: P_rețea = P_secundar = 150 W."
E['03B24L']=TRP+"\nCalcul: P_rețea = 75 W."
E['04B24L']=TRP+"\nCalcul: P_rețea = 300 W."
E['05B24L']=TRP+"\nCalcul: P_rețea = 37,5 W."
E['06B24L']=TRP+"\nCalcul: P_rețea = 150 W."
TRU="""Noțiunea: la un transformator ideal, tensiunile sunt proporționale cu numărul de spire: U2 / U1 = N2 / N1. Aici primarul are 200 V pe 2000 de spire, adică 0,1 V pe spiră."""
E['19A24R']=TRU+"\nCalcul: U2 = 200 × 100 / 2000 = 10 V."
E['20A24R']=TRU+"\nCalcul: U2 = 200 × 50 / 2000 = 5 V."
E['21A24R']=TRU+"\nCalcul: U2 = 200 × 200 / 2000 = 20 V."
E['22A24R']=TRU+"\nCalcul: U2 = 200 × 150 / 2000 = 15 V."
E['23A24R']=TRU+"\nCalcul: N2 = 2000 × 10 / 200 = 100 de spire (10 V ÷ 0,1 V/spiră)."
E['24A24R']=TRU+"\nCalcul: N2 = 2000 × 5 / 200 = 50 de spire."
E['25A24R']=TRU+"\nCalcul: N2 = 2000 × 15 / 200 = 150 de spire."
E['26A24R']=TRU+"\nCalcul: N2 = 2000 × 20 / 200 = 200 de spire."
E['27A24R']=TRU+"\nCalcul: N2 = 2000 × 500 / 200 = 5000 de spire (transformator ridicător de tensiune)."
E['01B25J']="""Noțiunea: o diodă obișnuită conduce într-un sens și blochează în celălalt. Dioda Zener e făcută să lucreze în sensul de blocare: peste o anumită tensiune (tensiunea Zener) începe să conducă, iar tensiunea pe ea rămâne aproape constantă. Așa stabilizează tensiunea.
De ce 2: caracteristica importantă a diodei Zener este cea tensiune/curent în regim de blocare (zona de „cot”)."""
E['02B25J']="""Fapt de reținut: diodele Zener se fabrică pentru tensiuni stabilizate între aproximativ 2,4 V și 200 V.
De ce 3: celelalte intervale sunt fie prea înguste, fie (3–2000 V) nerealiste pentru o diodă Zener."""
E['05A25L']="""Noțiunea: o diodă polarizată invers se comportă ca un mic condensator, iar capacitatea lui scade când crește tensiunea inversă. Dioda varicap este construită special pentru asta.
De ce 2: varicap înseamnă „capacitate variabilă” și se folosește pentru acordul electronic al circuitelor.
De ce nu celelalte: dioda tunel se folosește în oscilatoare, iar dioda Schottky în detectoare și redresoare rapide. „Dioda Plessey” nu există ca tip de diodă."""
E['06A25L']="""Noțiunea: dioda varicap trebuie să rămână blocată, ca să se comporte ca un condensator. Dacă ar conduce, ar lăsa curentul să treacă și n-ar mai fi un condensator.
De ce 1: se polarizează în curent continuu numai invers (în sensul de blocaj). Variind această tensiune inversă, variezi capacitatea."""
E['08B25']="""Noțiunea: dioda cu contact punctiform are o joncțiune foarte mică, deci o capacitate foarte mică. Funcționează bine la frecvențe înalte, dar suportă curenți mici.
De ce 2: se folosește la detectarea semnalelor de RF de nivel mic (de exemplu în receptoarele simple sau în detectoarele de câmp)."""
E['12B25N']="""Fapt de reținut: un LED obișnuit (roșu) are o tensiune directă de aproximativ 1,7–2 V și lucrează cu un curent de circa 20 mA. LED-urile albastre și albe au în jur de 3 V.
De ce 3: 1,7 V și 20 mA. Valorile de 60 V sau 50 mA sunt nerealiste, iar 0,7 V este tensiunea unei diode obișnuite de siliciu."""
E['13B25N']="""Noțiunea: LED-ul este o diodă care emite lumină când trece curent prin ea în sensul direct.
De ce 1: numai în sensul de conducție. Polarizat invers, LED-ul nu conduce și nu luminează, iar o tensiune inversă prea mare îl poate distruge."""
