import pymupdf as fitz, re, json, sys, os
PDF=sys.argv[1]; OUT=sys.argv[2]
os.makedirs(OUT+'/img',exist_ok=True)
d=fitz.open(PDF)
IDRE=re.compile(r'^\s*(\d{2,3})([A-F])(\d)(\d)([A-Z]*)(?:\s*/\.?\s*|\s+)(.*)$')
lines=[]; figs=[]; textrects={}
def cluster(rects):
    rects=[fitz.Rect(r) for r in rects]
    changed=True
    while changed:
        changed=False
        out=[]
        for r in rects:
            for k,o in enumerate(out):
                if (r+(-12,-12,12,12)).intersects(o):
                    out[k]=fitz.Rect(o).include_rect(r); changed=True; break
            else: out.append(fitz.Rect(r))
        rects=out
    return rects
for pi,p in enumerate(d):
    if pi<3: continue
    fr=[fitz.Rect(im['bbox']) for im in p.get_image_info()]
    dr=[fitz.Rect(dd['rect'])+(-1,-1,1,1) for dd in p.get_drawings()]
    dr=[r for r in cluster(dr) if r.width>25 and r.height>15]
    pf=cluster(fr+dr)
    for _ in range(2):
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip()
                if not t or len(t)>14 or re.match(r'^\d\s*[)@]',t) or t.endswith(('?',':')) or re.match(r'^Pag',t): continue
                bb=fitz.Rect(l['bbox'])
                for k,r in enumerate(pf):
                    if bb.intersects(r+(-8,-6,8,16)): pf[k]=fitz.Rect(r).include_rect(bb)
    for r in pf: figs.append((pi,r))
    raw=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans'])
            if not t.strip(): continue
            bb=fitz.Rect(l['bbox'])
            c=fitz.Point((bb.x0+bb.x1)/2,(bb.y0+bb.y1)/2)
            if any(c in (r+(-2,-2,2,2)) for r in pf): continue
            if re.match(r'^\s*Pagina \d+ din \d+',t): continue
            raw.append([bb.y0,bb.y1,bb.x0,t]); textrects.setdefault(pi,[]).append(bb)
    raw.sort(key=lambda r:(round(r[0]),r[2]))
    merged=[]
    for r in raw:
        if merged and abs(merged[-1][0]-r[0])<3:
            m=merged[-1]; m[1]=max(m[1],r[1]); m[3]=m[3].rstrip()+'   '+r[3].strip()
        else: merged.append(list(r))
    for m in merged: lines.append(dict(p=pi,y0=m[0],y1=m[1],x=m[2],t=m[3]))
HEAD=re.compile(r'^\s*(\d+\.|[IVX]+\.)\s+[A-ZĂÂÎȘŞȚŢ \-–/()]+$')
qs=[]; cur=None
for i,L in enumerate(lines):
    m=IDRE.match(L['t'])
    if m:
        cur=dict(num=m.group(1),diff=m.group(2),ch=int(m.group(3)),sub=int(m.group(4)),suf=m.group(5),
                 raw=L['t'].strip(),body=[m.group(6)],start=(L['p'],L['y0']),end=(L['p'],L['y1']),last=L)
        qs.append(cur); continue
    if cur is None: continue
    if HEAD.match(L['t']) or re.match(r'^\s*[IVX]+\.\s',L['t']): cur=None; continue
    last=cur['last']
    if L['p']!=last['p'] or L['y0']-last['y1']>16:
        # allow if options not complete yet
        if cur.get('done'): cur=None; continue
    cur['body'].append(L['t']); cur['end']=(L['p'],L['y1']); cur['last']=L
    if re.search(r'(^|\s)4\s*[)@]',L['t']): cur['done']=True
# split options
bad=[]
FIX={'13A18':lambda t:t.replace('\n3 Tonul','\n3) Tonul'),
     '04A41K':lambda t:t.replace('\n2 Receptor','\n2) Receptor'),
     '01B44':lambda t:t.replace('@ V','4@ V')}
for q in qs:
    txt='\n'.join(q['body'])
    txt=FIX.get(q['raw'].split('/')[0].strip(),lambda t:t)(txt)
    pos=[];start=0
    for k in '1234':
        mm=re.compile(r'(?:^|(?<=\s))'+k+r'\s*([)@])').search(txt,start)
        if not mm: break
        pos.append((mm.start(),mm.end(),mm.group(1)=='@')); start=mm.end()
    if len(pos)<4: bad.append(q['raw']); q['ok']=False; continue
    q['q']=re.sub(r'\s+',' ',txt[:pos[0][0]]).strip().rstrip('@').strip()
    opts=[];corr=[]
    for j,(a,b,c) in enumerate(pos):
        e=pos[j+1][0] if j<3 else len(txt)
        opts.append(re.sub(r'\s+',' ',txt[b:e]).strip()); 
        if c: corr.append(j)
    q['opts']=opts; q['ok']=len(corr)==1; q['ans']=corr[0] if corr else None
    if len(corr)!=1: bad.append(q['raw']+' CORR='+str(corr))
# figures: region between previous question end and this question end
def key(p,y): return p*10000+y
for i,q in enumerate(qs):
    lo=key(*qs[i-1]['end']) if i else 0
    hi=key(*q['end'])
    q['figs']=[(p,r) for p,r in figs if lo < key(p,(r.y0+r.y1)/2) < hi]
json.dump([q['raw'][:12] for q in qs],open('/tmp/claude-0/w/build/allids.json','w'));print('questions',len(qs),'bad',len(bad)); print('\n'.join(bad[:40]))
# chapter names from TOC
toc={}
txt3=open(os.path.join(os.path.dirname(PDF),'subiecte_radiotehnica_09_02_2017.txt')).read().split('Pagina 3 din')[0].split('CUPRINS')[1]
romans=['I','II','III','IV','V','VI','VII','VIII','IX']
chap=0
for l in txt3.split('\n'):
    l=l.strip()
    m=re.match(r'^([IVX]+)\.\s*(.+?)\s*\.{3,}',l)
    if m: chap=romans.index(m.group(1))+1; toc[(chap,0)]=m.group(2).strip(); continue
    m=re.match(r'^(\d+)\.\s*(.+?)\s*\.{3,}',l)
    if m and chap: toc[(chap,int(m.group(1)))]=m.group(2).strip()
PUA={0xf0b1:'±',0xf06c:'λ',0xf066:'φ',0xf044:'Δ',0xf06d:'μ',0xf057:'Ω',0xf0b0:'°',0xf070:'π',0xf077:'ω',0xf061:'α',0xf062:'β',0xf0d7:'×',0xf0b4:'×',0xf0a3:'≤',0xf0b3:'≥',0xf0ae:'→',0xf0bb:'≈'}
def clean(t):
    t=t.translate(PUA)
    t=re.sub(r'\((în|in) /(\d)\)',r'(în λ/\2)',t)
    t=re.sub(r'(?<=[\s(])/(2|4)(?=[\s),.])',r'λ/\1',t)
    return t
out=[]
for q in qs:
    if not q.get('ok') or q['diff'] not in 'AB': continue
    qid=q['num']+q['diff']+str(q['ch'])+str(q['sub'])+q['suf']
    imgs=[]
    byp={}
    for p,r in q['figs']:
        byp[p]=fitz.Rect(byp[p]).include_rect(r) if p in byp else fitz.Rect(r)
    for k,(p,r) in enumerate(sorted(byp.items())):
        fn=f"img/{qid}{'_'+str(k) if k else ''}.png"
        clip=r+(-4,-3,4,6)
        pix=d[p].get_pixmap(clip=clip,dpi=144)
        sc=144/72
        for tb in textrects.get(p,[]):
            if tb.intersects(clip):
                ir=((tb+(-1,-1,1,1))*fitz.Matrix(sc,sc)).irect & pix.irect
                if not ir.is_empty: pix.set_rect(ir,(255,255,255))
        pix.save(OUT+'/'+fn); imgs.append(fn)
    if imgs:
        m=re.match(r'^(.*[?:])\s*(.{0,40})$',q['q'])
        if m and m.group(2): q['q']=m.group(1); print('STRIP',qid,repr(m.group(2)))
    out.append(dict(id=qid,diff=q['diff'],ch=q['ch'],sub=q['sub'],
        chapter=toc.get((q['ch'],0),''),section=toc.get((q['ch'],q['sub']),''),
        page=q['start'][0]+1,q=clean(q['q']),opts=[clean(o) for o in q['opts']],ans=q['ans'],img=imgs))
json.dump(out,open(OUT+'/radiotehnica.json','w'),ensure_ascii=False,indent=0)
print('AB kept',len(out),'with img',sum(1 for o in out if o['img']))
print(sorted(toc.items()))
