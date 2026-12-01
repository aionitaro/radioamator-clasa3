E={}
E['03B51J']="""Noțiunea: într-un emițător „cu translare de frecvență”, semnalul se generează pe o frecvență fixă (unde se fac modulația și filtrarea), apoi un mixer îl mută pe frecvența de lucru. Receptorul superheterodină face exact drumul invers, deci cele două pot folosi în comun oscilatoarele și filtrele.
De ce 2: așa se construiește ușor un transceiver (emițător și receptor în aceeași cutie).
De ce nu 4: armonicile depind de etajul final și de filtrul de ieșire, nu de translarea frecvenței."""
E['01B52']="""Cum citești schema: AJF (amplificator audio, de la microfon) → OSC (oscilator) → BUFF (separator) → ×2 (multiplicator de frecvență) → AP (amplificator de putere) → antenă.
De ce 1: audio-ul acționează direct asupra oscilatorului, deci îi variază frecvența, adică produce FM (F3E). Apoi frecvența este dublată de etajul ×2. Rezultă un emițător cu multiplicare de frecvență pentru F3E.
De ce nu 3: nu există niciun mixer, deci nu e translare de frecvență."""
E['02B52']="""Cum citești schema: OSC (oscilator) → ARF (amplificator de RF) → AP (amplificator de putere) → antenă. Sub oscilator este un manipulator (cheie telegrafică), care pornește și oprește oscilatorul.
De ce 2: fără modulator și cu o cheie care întrerupe semnalul, este un emițător telegrafic (CW).
De ce nu celelalte: nu are multiplicator de frecvență și nici mixer, iar pentru SSB ar fi nevoie de un modulator echilibrat și de un filtru. (Interpretare a figurii făcută de Claude.)"""
EXC="""Termeni de reținut (oscilatoare sau „excitatoare” de emițător):
• XO: oscilator cu cuarț pe o frecvență fixă. Este foarte stabil, dar nu se poate acorda.
• VXO: oscilator cu cuarț a cărui frecvență poate fi „trasă” puțin, în limite mici.
• VFO: oscilator LC cu frecvență variabilă. Se acordă ușor, dar e mai puțin stabil.
• VFX: un VFO mixat cu un oscilator cu cuarț. Combină acordul VFO-ului cu stabilitatea cuarțului.
Cealaltă variantă (oscilator LC controlat automat după un cuarț) descrie un PLL sau o sinteză de frecvență."""
E['02B53J']=EXC+"\nDe ce 2: VXO înseamnă cuarț cu frecvența modificabilă între anumite limite."
E['03B53J']=EXC+"\nDe ce 1: VFX înseamnă oscilator variabil (LC) mixat cu un oscilator fix cu cuarț."
E['04B53J']=EXC+"\nDe ce 4: XO înseamnă excitator pe frecvență fixă, pilotat cu cuarț."
E['05B53J']=EXC+"\nDe ce 4: VFO înseamnă oscilator LC cu frecvență variabilă."
MOD="""Cum se obțin modulațiile:
• Modulatorul echilibrat combină audio-ul cu purtătoarea și „anulează” purtătoarea. La ieșire rămân doar cele două benzi laterale: DSB cu purtătoare suprimată.
• Dacă după modulatorul echilibrat pui un filtru îngust (≈ 2,5 kHz), păstrezi o singură bandă laterală. Așa obții SSB.
• FM și PM (modulații „unghiulare”) se obțin variind frecvența sau faza unui oscilator. Se folosește o reactanță controlată de audio (de exemplu o diodă varicap) legată la circuitul oscilatorului. Etajul final doar amplifică, nu stabilește frecvența."""
E['06B53L']=MOD+"\nDe ce 4: modulatorul echilibrat urmat de un filtru de 2,5 kHz produce bandă laterală unică (SSB)."
E['07B53K']=MOD+"\nDe ce 3: modulatorul cu reactanță controlată, cuplat cu oscilatorul, schimbă frecvența, deci produce FM."
E['08B53K']=MOD+"\nDe ce 1: aceeași metodă, cu reactanța controlată cuplată la oscilator, poate produce și modulație de fază. Cele două variante (FM și PM) sunt foarte apropiate."
E['09B53K']=MOD+"\nDe ce 3: „modulație unghiulară” este numele comun pentru FM și PM. Se obține cu reactanță controlată cuplată la oscilator."
E['10B53L']=MOD+"\nDe ce 4: modulatorul echilibrat, alimentat de oscilatorul „de purtătoare”, produce DSB."
E['11B53L']=MOD+"\nDe ce 2: modulatorul echilibrat urmat de un filtru îngust produce SSB (metoda cu filtru)."
E['12B53L']=MOD+"\nDe ce 1: modulatorul echilibrat urmat de un filtru îngust produce SSB."
E['13B53L']=MOD+"\nDe ce 2: modulatorul echilibrat împreună cu oscilatorul de purtătoare produce DSB. Varianta 1 descrie metoda defazajului, care se folosește pentru SSB."
E['14B53']=MOD+"\nDe ce 3: modulatorul echilibrat produce DSB cu purtătoarea suprimată. SSB se obține abia după un filtru."
PW="""Noțiunea: puterea pe o rezistență, când știi tensiunea eficace: P = U² / R. Tensiunea trebuie să fie cea eficace (RMS), nu cea de vârf."""
for k,u,r in [('01B54J',20,50),('02B54J',30,50),('03B54J',30,75),('04B54J',50,50),('05B54J',150,75),('06B54J',10,50)]:
    E[k]=PW+f"\nCalcul: P = {u}² / {r} = {u*u} / {r} = {('%g'%(u*u/r)).replace('.',',')} W."
