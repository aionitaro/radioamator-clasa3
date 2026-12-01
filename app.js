(function(){
'use strict';
var B=window.BANK, app=document.getElementById('app');
function boot(){
var KEY='ra3.progress.v1';
var S={q:{},exams:[]};try{S=load();}catch(e){}
function load(){try{var s=JSON.parse(localStorage.getItem(KEY));if(s&&s.q)return s;}catch(e){}return {q:{},exams:[]};}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}}
function probe(k){return B.probes.filter(function(p){return p.key===k;})[0];}
function qkey(p,q){return p.key+':'+q.id;}
function stat(p,q){return S.q[qkey(p,q)]||null;}
function record(p,q,ok){var k=qkey(p,q),s=S.q[k]||{c:0,w:0};if(ok)s.c++;else s.w++;s.last=ok?1:0;s.t=Date.now();S.q[k]=s;save();}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function topics(p){var m={},o=[];p.questions.forEach(function(q){if(!m[q.t]){m[q.t]=[];o.push(q.t);}m[q.t].push(q);});return o.map(function(t){return{name:t,qs:m[t]};});}
function progressOf(p,qs){qs=qs||p.questions;var seen=0,ok=0;qs.forEach(function(q){var s=stat(p,q);if(s){seen++;if(s.last)ok++;}});return{seen:seen,ok:ok,n:qs.length};}
function bar(pr){var pct=pr.n?Math.round(pr.ok*100/pr.n):0;return '<div class="bar"><i style="width:'+pct+'%"></i></div><div class="small muted">'+pr.ok+' corecte la ultima încercare din '+pr.n+' · '+pr.seen+' văzute</div>';}

function route(){
  var h=(location.hash||'#').replace(/^#\/?/,'').split(/[\/-]/);
  window.scrollTo(0,0);
  if(h[0]==='proba')return viewProbe(h[1]);
  if(h[0]==='exersa')return viewPractice(h[1],(h[2]||'all'));
  if(h[0]==='examen')return viewExamStart();
  if(h[0]==='greseli')return viewMistakes();
  if(h[0]==='despre')return viewAbout();
  return viewHome();
}


function viewHome(){
  var html='<h1>Pregătire pentru examenul de radioamator, clasa a III-a</h1>'+
  '<p class="muted">Clasa a III-a este echivalentă CEPT Novice. Examenul are 4 probe, cu 54 de întrebări în total, fiecare cu 4 variante și un singur răspuns corect. Trebuie promovate toate probele. <span class="small">(Decizia ANCOM 245/2017, art. 10 alin. (3), art. 13 alin. (1), art. 14 alin. (2) și (4), p. 3–4)</span></p>'+
  '<div class="row" style="margin:12px 0"><a class="btn" href="#examen">Începe un examen simulat</a><a class="btn ghost" href="#greseli">Reia greșelile</a></div>'+
  '<h2>Exersează pe probe</h2><div class="grid">';
  B.probes.forEach(function(p){
    var pr=progressOf(p);
    html+='<a class="card" style="text-decoration:none;color:inherit" href="#proba-'+p.key+'"><h3>'+esc(p.name)+'</h3>'+
      '<div class="small muted">La examen: '+p.exam+' întrebări, minimum '+p.pass+' corecte</div>'+
      (p.questions.length?bar(pr):'<div class="note small">Nu există încă o bancă de întrebări pentru această probă.</div>')+
      (p.questions.length&&p.questions[0].gen?'<span class="pill gen">⚠ neoficiale · '+(p.key==='pm'?'generate din ghidul YO3HEY':'generate din textul oficial')+'</span>':'')+
      (p.key==='rt'?'<span class="pill">banca oficială ANCOM, dificultate A și B</span>':'')+'</a>';
  });
  html+='</div>';
  if(S.exams.length){
    var SH={rt:'Radioteh.',pm:'P. muncii',op:'Proced.',rg:'Regl.'};
    html+='<h2>Ultimele examene simulate</h2><div style="overflow-x:auto"><table><tr><th>Data</th>'+B.probes.map(function(p){return '<th>'+(SH[p.key]||esc(p.name))+'</th>';}).join('')+'</tr>';
    S.exams.slice(-5).reverse().forEach(function(e){
      html+='<tr><td>'+new Date(e.t).toLocaleString('ro-RO',{day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'})+'</td>'+B.probes.map(function(p){var r=e.r[p.key];return '<td>'+(r?'<span class="pill '+(r.ok>=p.pass?'ok':'bad')+'">'+r.ok+'/'+r.n+'</span>':'<span class="muted">–</span>')+'</td>';}).join('')+'</tr>';
    });
    html+='</table></div>';
  }
  app.innerHTML=html;
}

function viewProbe(k){
  var p=probe(k); if(!p)return viewHome();
  var html='<p><a href="#acasa">← Acasă</a></p><h1>'+esc(p.name)+'</h1>';
  if(!p.questions.length){
    app.innerHTML=html+'<div class="note">Nu am găsit o listă oficială de întrebări pentru această probă în materialele proiectului. Programa CEPT Novice (cap. 10) cere: corpul uman și șocul electric, rețeaua de alimentare (fază, nul, împământare, siguranțe), tensiuni înalte și condensatoare încărcate, trăsnete și împământarea echipamentelor. Întrebările se pot adăuga în <code>data/bank.js</code> când există o sursă.</div>';
    return;
  }
  if(p.key==='pm') html+='<div class="note">Întrebările din această probă <b>nu</b> provin dintr-o bancă oficială. Sunt formulate de mine după „Ghidul de protecția muncii pentru radioamatori” publicat de radioclubul YO3HEY, care <b>nu</b> este un document ANCOM. Temele corespund programei CEPT Novice, cap. 10. Ghidul are câteva valori de prim ajutor depășite; acolo explicația dă și recomandarea actuală (ERC 2021).</div>';
  else if(p.questions[0].gen) html+='<div class="note">Întrebările din această probă <b>nu</b> provin dintr-o bancă oficială. Sunt formulate de mine din textul documentelor oficiale; fiecare are trimitere la articolul și pagina sursei. Verifică sursa când ai dubii.</div>';
  var all=progressOf(p);
  html+=bar(all)+'<div class="row" style="margin:12px 0">'+
    '<a class="btn" href="#exersa-'+k+'-all">Toate ('+p.questions.length+')</a>'+
    '<a class="btn ghost" href="#exersa-'+k+'-new">Nevăzute ('+(all.n-all.seen)+')</a>'+
    '<a class="btn ghost" href="#exersa-'+k+'-wrong">Greșite ('+wrongList(p).length+')</a></div><h2>Pe capitole</h2><div class="list">';
  topics(p).forEach(function(t,i){var pr=progressOf(p,t.qs);
    html+='<a class="topic" href="#exersa-'+k+'-'+i+'"><b>'+esc(t.name)+'</b><span class="pill">'+pr.ok+'/'+pr.n+'</span></a>';});
  app.innerHTML=html+'</div>';
}
function wrongList(p){return p.questions.filter(function(q){var s=stat(p,q);return s&&!s.last;});}

function qHTML(p,q,num,mode){
  var meta='<div class="meta"><span class="pill">'+esc(p.name)+'</span><span class="pill">'+esc(q.t)+(q.s&&q.s.toLowerCase()!==q.t.replace(/^\d+\.\s*/,'').toLowerCase()?' · '+esc(q.s):'')+'</span>'+(q.gen?'<span class="pill gen">⚠ neoficială · '+(p.key==='pm'?'generată din ghidul YO3HEY':'generată din text oficial')+'</span>':'<span class="pill">cod '+esc(q.id)+'</span>')+'</div>';
  var h='<div class="q" data-id="'+esc(q.id)+'">'+meta+'<div class="text">'+(num?num+'. ':'')+esc(q.q)+'</div>';
  (q.img||[]).forEach(function(src){h+='<img loading="lazy" src="data/'+esc(src)+'" alt="Figura din banca de întrebări pentru '+esc(q.id)+'">';});
  q.o.forEach(function(o,i){h+='<button class="opt" data-i="'+i+'"><span class="n">'+(i+1)+')</span><span>'+esc(o)+'</span></button>';});
  return h+'<div class="fb"></div></div>';
}
function srcHTML(q){return explHTML(q)+'<div class="src">Sursa întrebării: '+esc(q.src)+'</div>';}
function explHTML(q){
  if(!q.e)return '';
  var lines=String(q.e).split('\n'),h='',ul=false;
  lines.forEach(function(l){
    l=l.trim(); if(!l)return;
    if(l.charAt(0)==='•'){if(!ul){h+='<ul>';ul=true;}h+='<li>'+fmtLine(l.slice(1).trim())+'</li>';return;}
    if(ul){h+='</ul>';ul=false;}
    h+='<p>'+fmtLine(l)+'</p>';
  });
  if(ul)h+='</ul>';
  return '<details class="expl" open><summary>Explicație</summary>'+h+'<p class="small muted">Explicație scrisă de Claude pentru învățare. Nu face parte din lista oficială ANCOM. Formulele sunt cele standard din electrotehnică; regulile au trimitere la sursă.</p></details>';
}
function fmtLine(l){var e=esc(l);return e.replace(/^(Noțiunea[^:]*:|De ce [^:]{1,40}:|Calcul[^:]{0,20}:|Formula[^:]{0,20}:|Pas(ul)? \d[^:]{0,40}:|Capcana:|Truc:|Regula[^:]{0,40}:|Cum [^:]{1,40}:|În figură:|Fapt de reținut:|Atenție:|Observație:|Context:|Intuitiv:|Verificare:|Raționament:|În practică:|Legătura cu radioul:|Răspunsul[^:]{0,20}:|Aici[^:]{0,5})/,'<b>$1</b>');}

function viewPractice(k,sel){
  var p=probe(k); if(!p||!p.questions.length)return viewHome();
  var qs,label;
  if(sel==='all'){qs=p.questions;label='Toate întrebările';}
  else if(sel==='new'){qs=p.questions.filter(function(q){return !stat(p,q);});label='Întrebări nevăzute';}
  else if(sel==='wrong'){qs=wrongList(p);label='Întrebări greșite';}
  else {var t=topics(p)[+sel]; if(!t)return viewProbe(k); qs=t.qs;label=t.name;}
  qs=shuffle(qs); var i=0,ok=0,done=0;
  function render(){
    if(!qs.length){app.innerHTML='<p><a href="#proba-'+k+'">← Înapoi</a></p><h1>'+esc(label)+'</h1><p>Nu există întrebări în această selecție.</p>';return;}
    if(i>=qs.length){app.innerHTML='<p><a href="#proba-'+k+'">← Înapoi</a></p><h1>Gata!</h1><p class="big">'+ok+' / '+done+' corecte</p><div class="row"><a class="btn" href="#proba-'+k+'">Înapoi la probă</a><a class="btn ghost" href="#exersa-'+k+'-wrong">Reia greșelile</a></div>';return;}
    var q=qs[i];
    app.innerHTML='<p><a href="#proba-'+k+'">← '+esc(p.name)+'</a></p><div class="row" style="justify-content:space-between"><b>'+esc(label)+'</b><span class="muted small">Întrebarea '+(i+1)+' din '+qs.length+' · '+ok+' corecte</span></div>'+qHTML(p,q,0)+
      '<div class="row"><button class="btn" id="next" disabled>Următoarea</button><button class="btn ghost" id="idk">Nu știu, arată-mi</button><button class="btn ghost" id="skip">Sari peste</button></div>';
    var box=app.querySelector('.q');
    function answer(a){
      var good=a===q.a; record(p,q,good); done++; if(good)ok++;
      box.querySelectorAll('.opt').forEach(function(x){x.disabled=true;var j=+x.dataset.i;if(j===q.a)x.classList.add('right');else if(j===a)x.classList.add('wrong');});
      box.querySelector('.fb').innerHTML='<p><b style="color:var(--'+(good?'ok':'bad')+')">'+(good?'Corect.':'Greșit.')+'</b> Răspunsul corect este '+(q.a+1)+'.</p>'+srcHTML(q);
      if(a<0)box.querySelector('.fb').innerHTML=box.querySelector('.fb').innerHTML.replace('<b style="color:var(--bad)">Greșit.</b>','<b>Hai să vedem.</b>');
      var n=document.getElementById('next');n.disabled=false;document.getElementById('idk').disabled=true;document.getElementById('skip').disabled=true;n.focus({preventScroll:true});
    }
    box.querySelectorAll('.opt').forEach(function(b){b.onclick=function(){answer(+b.dataset.i);};});
    document.getElementById('idk').onclick=function(){answer(-1);};
    document.getElementById('next').onclick=function(){i++;render();window.scrollTo(0,0);};
    document.getElementById('skip').onclick=function(){i++;render();window.scrollTo(0,0);};
  }
  render();
}

var EXAM=null;
function viewExamStart(){
  var html='<p><a href="#acasa">← Acasă</a></p><h1>Examen simulat</h1><p>Structura după Decizia ANCOM 245/2017, art. 14 alin. (2), p. 4. Întrebările se aleg aleatoriu din fiecare bancă. Răspunzi la toate, apoi apeși „Termină și vezi rezultatul”.</p><table><tr><th>Probă</th><th>Întrebări</th><th>Minim</th><th>Disponibile</th></tr>';
  B.probes.forEach(function(p){html+='<tr><td>'+esc(p.name)+'</td><td>'+p.exam+'</td><td>'+p.pass+'</td><td>'+(p.questions.length>=p.exam?p.questions.length:'<span class="pill bad">'+p.questions.length+' (insuficient)</span>')+'</td></tr>';});
  html+='</table>';
  var missing=B.probes.filter(function(p){return p.questions.length<p.exam;});
  if(missing.length)html+='<div class="note">Probele fără întrebări suficiente ('+missing.map(function(p){return esc(p.name);}).join(', ')+') nu intră în simulare, deci rezultatul final va fi marcat „incomplet”.</div>';
  html+='<div class="note">Atenție: la probele de protecția muncii, proceduri și reglementări întrebările sunt generate de mine (din ghidul YO3HEY, respectiv din textele oficiale), nu sunt subiectele reale de examen.</div><p><button class="btn" id="go">Începe examenul</button></p>';
  app.innerHTML=html;
  document.getElementById('go').onclick=startExam;
}
function startExam(){
  EXAM={t:Date.now(),parts:B.probes.map(function(p){return{p:p,qs:p.questions.length>=p.exam?shuffle(p.questions).slice(0,p.exam):[],ans:{}};})};
  var html='<h1>Examen simulat</h1>',n=0;
  EXAM.parts.forEach(function(part,pi){
    html+='<h2>'+esc(part.p.name)+' <span class="muted small">('+part.p.exam+' întrebări, minim '+part.p.pass+')</span></h2>';
    if(!part.qs.length){html+='<div class="note">Probă indisponibilă: nu există întrebări.</div>';return;}
    part.qs.forEach(function(q,qi){n++;html+=qHTML(part.p,q,qi+1).replace('<div class="q"','<div class="q" data-p="'+pi+'" data-qi="'+qi+'"');});
  });
  html+='<div class="sticky row" style="justify-content:space-between"><span class="muted small" id="cnt">0 / '+n+' răspunsuri</span><button class="btn" id="fin">Termină și vezi rezultatul</button></div>';
  app.innerHTML=html; window.scrollTo(0,0);
  app.querySelectorAll('.q').forEach(function(box){box.querySelectorAll('.opt').forEach(function(b){b.onclick=function(){
    box.querySelectorAll('.opt').forEach(function(x){x.classList.remove('sel');});b.classList.add('sel');
    EXAM.parts[+box.dataset.p].ans[+box.dataset.qi]=+b.dataset.i;
    var c=0;EXAM.parts.forEach(function(pt){c+=Object.keys(pt.ans).length;});document.getElementById('cnt').textContent=c+' / '+n+' răspunsuri';
  };});});
  document.getElementById('fin').onclick=function(){
    var c=0;EXAM.parts.forEach(function(pt){c+=Object.keys(pt.ans).length;});
    var fin=document.getElementById('fin');
    if(c<n && !fin.dataset.ok){fin.dataset.ok=1;fin.textContent='Ai '+(n-c)+' fără răspuns. Apasă din nou ca să termini';return;}
    finishExam();
  };
}
function finishExam(){
  var r={},allPass=true,incomplete=false,html='<h1>Rezultatul examenului simulat</h1><div class="res">';
  EXAM.parts.forEach(function(pt){
    if(!pt.qs.length){incomplete=true;html+='<div class="card"><h3>'+esc(pt.p.name)+'</h3><div class="muted">indisponibilă</div></div>';return;}
    var ok=0;pt.qs.forEach(function(q,i){var g=pt.ans[i]===q.a;if(g)ok++;record(pt.p,q,g);});
    var pass=ok>=pt.p.pass;if(!pass)allPass=false;r[pt.p.key]={ok:ok,n:pt.qs.length};
    html+='<div class="card '+(pass?'pass':'fail')+'"><h3>'+esc(pt.p.name)+'</h3><div class="big">'+ok+' / '+pt.qs.length+'</div><span class="pill '+(pass?'ok':'bad')+'">'+(pass?'Promovat':'Nepromovat')+' (minim '+pt.p.pass+')</span></div>';
  });
  html+='</div>';
  html+='<div class="card"><b>Rezultat final: '+(allPass?(incomplete?'probele disponibile promovate, dar rezultat incomplet (lipsesc întrebări la unele probe)':'ADMIS'):'RESPINS la această simulare')+'</b><div class="small muted">Pentru „admis” trebuie promovate toate probele (Decizia ANCOM 245/2017, art. 13 alin. (1), p. 3).</div></div>';
  S.exams.push({t:EXAM.t,r:r});save();
  html+='<h2>Greșelile tale</h2>';var any=false;
  EXAM.parts.forEach(function(pt){pt.qs.forEach(function(q,i){if(pt.ans[i]!==q.a){any=true;html+=reviewHTML(pt.p,q,pt.ans[i]);}});});
  if(!any)html+='<p>Nicio greșeală. Felicitări!</p>';
  html+='<div class="row"><button class="btn" onclick="location.hash=\'#examen\';">Alt examen</button><a class="btn ghost" href="#acasa">Acasă</a></div>';
  app.innerHTML=html;window.scrollTo(0,0);
}
function reviewHTML(p,q,given){
  var h=qHTML(p,q,0);
  h=h.replace(/<button class="opt" data-i="(\d)">/g,function(m,i){i=+i;return '<button class="opt'+(i===q.a?' right':i===given?' wrong':'')+'" disabled data-i="'+i+'">';});
  return h.replace('<div class="fb"></div>','<div class="fb"><p class="small">'+(given===undefined?'Fără răspuns. ':'Ai ales '+(given+1)+'. ')+'Corect: '+(q.a+1)+'.</p>'+srcHTML(q)+'</div>');
}

function viewMistakes(){
  var html='<p><a href="#acasa">← Acasă</a></p><h1>Greșeli de recapitulat</h1><p class="muted">Întrebările la care ultimul tău răspuns a fost greșit.</p>',tot=0;
  B.probes.forEach(function(p){var w=wrongList(p);if(!w.length)return;tot+=w.length;
    html+='<h2>'+esc(p.name)+' <span class="pill bad">'+w.length+'</span></h2><p><a class="btn" href="#exersa-'+p.key+'-wrong">Exersează-le acum</a></p>';
    w.slice(0,30).forEach(function(q){html+=reviewHTML(p,q,undefined).replace(/Fără răspuns\. /,'');});
    if(w.length>30)html+='<p class="muted">… și încă '+(w.length-30)+'.</p>';
  });
  if(!tot)html+='<p>Nu ai greșeli înregistrate. Exersează sau dă un examen simulat.</p>';
  html+='<h2>Resetare</h2><p><button class="btn ghost" id="reset">Șterge tot progresul din acest browser</button></p>';
  app.innerHTML=html;
  document.getElementById('reset').onclick=function(){var b=this;if(!b.dataset.ok){b.dataset.ok=1;b.textContent='Sigur? Apasă din nou pentru ștergere';return;}S={q:{},exams:[]};save();route();};
}

function viewAbout(){
  var c={};B.probes.forEach(function(p){c[p.key]=p.questions.length;});
  app.innerHTML='<p><a href="#acasa">← Acasă</a></p><h1>Surse și limite</h1>'+
  '<h2>Ce conține site-ul</h2><ul>'+
  '<li><b>Electronică și radiotehnică</b>: '+c.rt+' întrebări din „Listă de subiecte … proba de electronică şi radiotehnică” (ANCOM, 09.02.2017), doar gradele de dificultate A și B, singurele valabile pentru clasa a III-a (pag. 2 a listei). Răspunsul corect este cel marcat cu „@” în listă. Figurile sunt decupate din PDF.</li>'+
  '<li><b>Reguli și proceduri de operare</b>: '+c.op+' întrebări <i>generate</i> din „Proceduri recomandate în traficul de radioamator”, din Programa CEPT Novice (cap. B: alfabet fonetic, cod Q, prescurtări) și din Decizia ANCOM 245/2017 (indicative, anexa cap. IV).</li>'+
  '<li><b>Reglementări</b>: '+c.rg+' întrebări <i>generate</i> din Decizia ANCOM 245/2017 (versiune consolidată neoficial 31.03.2022) și Legea 356/2018.</li>'+
  '<li><b>Protecția muncii</b>: '+c.pm+' întrebări <i>generate</i> din „Ghid de protecția muncii pentru radioamatori” (radioclubul YO3HEY, yo3hey.ro). Ghidul <b>nu</b> este un document ANCOM; temele lui corespund programei CEPT Novice, cap. 10 (corpul uman, rețeaua de alimentare, pericole, trăsnete). Decizia ANCOM 245/2017 stabilește doar structura probei (10 întrebări, admis la 7), nu conținutul. Textul ghidului nu are numere de pagină, așa că trimiterile sunt la capitol și secțiune. La primul ajutor, unde ghidul dă valori vechi, explicația indică ghidurile ERC 2021; o întrebare (M45) este luată direct din ERC 2021.</li>'+
  '<li><b>Explicații</b>: fiecare întrebare are o explicație pentru începători (noțiunea de bază, de ce răspunsul e corect, calculul pas cu pas). Explicațiile sunt scrise de Claude, nu de ANCOM. La radiotehnică se bazează pe formulele standard (legea lui Ohm, P = U·I, f = 1/T etc.), iar la proceduri și reglementări pe articolele citate. Unde am interpretat o figură, scrie explicit.</li></ul>'+
  '<h2>Limite cunoscute</h2><ul>'+
  '<li>Întrebările generate nu sunt subiectele reale de examen. Ele acoperă doar ce scrie în documentele de mai sus.</li>'+
  '<li>Lipsesc din surse: Regulamentul Radiocomunicațiilor UIT (art. 25, regiuni), Recomandarea CEPT ECC (05)06 și planurile de benzi IARU, care apar în programă.</li>'+
  '<li>Câteva simboluri din PDF (de ex. λ) au fost reconstruite automat; dacă o întrebare pare ciudată, verifică pagina indicată în listă.</li><li>Unde figura din listă e ambiguă (de ex. simbolurile de amplificator 01B28J/04B28J), explicația spune asta și păstrează răspunsul oficial.</li>'+
  '<li>Selecția întrebărilor la examenul simulat este aleatorie; nu știm cum alege ANCOM întrebările pe capitole.</li></ul>'+
  '<p class="small muted">Versiune date: '+esc(B.version)+'</p>';
}
window.addEventListener('hashchange',route);
route();
}
if(B){boot();}else{fetch('data/bank.json').then(function(r){return r.json();}).then(function(d){B=window.BANK=d;boot();}).catch(function(e){console.error(e);app.innerHTML='<p>Nu am putut încărca întrebările.</p>';});}
})();
