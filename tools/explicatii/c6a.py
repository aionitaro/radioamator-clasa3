E={}
E['01B61']="""Noțiunea: dipolul simplu este un fir (sau o țeavă) tăiat la mijloc, unde se alimentează. Dipolul îndoit (folded dipole) are două conductoare paralele, unite la capete într-o buclă închisă și alungită, iar unul dintre ele este tăiat la mijloc pentru alimentare. Impedanța lui este de aproximativ 300 Ω, de patru ori mai mare decât a dipolului simplu.
De ce 2: figura 2 are bucla închisă deasupra, deci este dipolul îndoit. Figurile 1 și 3 sunt dipoli simpli alimentați prin linie bifilară."""
E['02B61']="""Noțiunea: antena Ground Plane este un radiator vertical de λ/4, cu mai multe fire orizontale sau înclinate la bază (radiale), care joacă rolul „pământului”.
De ce 1: figura 1 arată un element vertical cu radiale în jurul bazei, ca o stea. Figurile 2 și 3 sunt elemente fără radiale."""
E['03B61']="""Noțiunea: pe un dipol în semiundă la rezonanță, curentul este maxim la mijloc (punctul de alimentare) și zero la capete. Tensiunea este invers: minimă la mijloc și maximă la capete. Cele două curbe sunt ca două jumătăți de sinusoidă, „încrucișate”.
De ce 2: figura 2 arată curentul maxim la centru și tensiunea maximă la capete. (Interpretare a figurii făcută de Claude. Figura din listă e mică, așa că urmărește linia continuă și pe cea punctată.)"""
E['04B61']="""Noțiunea: o antenă Yagi are un singur element alimentat (activ), de obicei un dipol. Celelalte elemente nu sunt legate la cablu (sunt pasive): un reflector în spate și unul sau mai mulți directori în față. Ele primesc energie prin cuplaj și concentrează radiația într-o direcție.
De ce 1: o Yagi cu 5 elemente are 1 element activ, 1 reflector și 3 directori."""
GP="""Noțiunea: un radiator vertical de λ/4 cu radiale perpendiculare (orizontale) are o impedanță de aproximativ 36 Ω, mai mică decât cei 50 Ω ai cablului coaxial. Dacă înclini radialele în jos, impedanța crește. La aproximativ 45° ajunge pe la 50–52 Ω, adică exact cât cablul.
Un dipol orizontal în λ/2, sus în aer, are aproximativ 72–75 Ω."""
E['05B61J']=GP+"\nDe ce 2: impedanța crește când radialele sunt înclinate în jos."
E['06B61J']=GP+"\nDe ce 3: la 45°, impedanța este de aproximativ 52 Ω."
E['11B61J']=GP+"\nDe ce 2: cu radialele perpendiculare pe radiator, impedanța este de aproximativ 36 Ω."
E['12B61J']=GP+"\nDe ce 4: motivul înclinării radialelor este adaptarea la cablul de 50 Ω (Zin ≈ 52 Ω)."
E['13B61J']=GP+"\nDe ce 4: un dipol în λ/2, departe de sol, are Zin ≈ 72 Ω (în cărți se dă adesea 73 Ω)."
DIA="""Cum citești o diagramă de radiație: este „harta” intensității cu care antena radiază în fiecare direcție, văzută de sus. Antena este în centru, iar distanța până la contur arată cât de puternic radiază în acea direcție.
• Un cerc înseamnă că radiază la fel în toate direcțiile (omnidirecțional). Așa se comportă o antenă verticală, privită de sus.
• O cifră 8 înseamnă doi lobi egali, perpendiculari pe fir. Așa se comportă un dipol în λ/2.
• Un lob lung într-o singură direcție, cu lobi mici în spate, înseamnă o antenă directivă (Yagi, „beam”). Cu cât lobul e mai îngust și mai lung, cu atât antena are mai multe elemente.
• Mai mulți lobi înclinați față de fir înseamnă o antenă fir lung (long wire)."""
E['01A62J']=DIA+"\nDe ce 1: diagrama 1 are un lob principal îngust și lung, ca la o Yagi lungă."
E['02A62J']=DIA+"\nDe ce 2: diagrama 2 este cifra 8, deci este diagrama dipolului simplu."
E['03A62J']=DIA+"\nDe ce 1: „beam” înseamnă antenă directivă, cu un lob principal, adică diagrama 1."
E['04B62K']=DIA+"\nRăspunsul oficial este diagrama 1, cea cu mai mulți lobi (antenă fir lung)."
E['05B62K']=DIA+"\nDe ce 3: antena verticală privită de sus radiază la fel în toate direcțiile, deci diagrama este un cerc."
E['06B62K']=DIA+"\nDe ce 2: beam-ul are un lob principal într-o direcție (diagrama 2)."
E['09B62L']=DIA+"\nDe ce 1: un dipol orizontal privit de sus radiază în formă de 8, perpendicular pe fir (diagrama 1)."
DB="""Noțiunea: decibelul (dB) arată un raport de puteri pe o scară „comprimată”. De reținut:
• +3 dB înseamnă putere × 2.
• +6 dB înseamnă × 4.
• +10 dB înseamnă × 10.
• Un punct S (o diviziune pe S-metru) înseamnă 6 dB.
dBd înseamnă câștig față de un dipol, iar dBi câștig față de o antenă izotropă (ideală). Într-o problemă contează doar diferența dintre cele două antene.
Ca să ai același semnal la recepție cu o antenă mai slabă, compensezi diferența de câștig cu putere: P_nou = P × 10^(ΔdB/10)."""
E['11B62']=DB+"\nCalcul: 2 puncte S × 6 dB = 12 dB, adică 12 dBd."
E['12B62M']=DB+"\nCalcul: 6 − 3 = 3 dB pierduți, deci puterea trebuie dublată: 50 W × 2 = 100 W."
E['13B62M']=DB+"\nCalcul: 13 − 3 = 10 dB pierduți, deci puterea crește de 10 ori: 50 W × 10 = 500 W."
E['14B62M']=DB+"\nCalcul: 10 − 4 = 6 dB pierduți, deci puterea crește de 4 ori: 50 W × 4 = 200 W."
E['15B62M']=DB+"\nCalcul: 9 − 3 = 6 dB pierduți, deci 50 W × 4 = 200 W."
E['17A62']="""Noțiunea: o antenă directivă trebuie să radieze puternic înainte și cât mai puțin înapoi. Raportul față/spate (F/B) compară puterea radiată pe direcția maximă cu cea radiată exact în sens opus. Se exprimă de obicei în dB.
De ce 3: aceasta este definiția corectă. Celelalte variante sunt combinații inventate de elemente sau distanțe."""
