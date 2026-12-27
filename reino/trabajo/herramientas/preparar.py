#!/usr/bin/env python3
"""preparar.py especs.py  → escribe plan/specs/dia_NNN.md y /tmp/insumo_N.md (correr desde reino/trabajo)."""
import json,re,sys,os,runpy
from multiprocessing import Pool
sys.path.insert(0,'scripts'); from tipos import tipo
P='/home/claude/pages'; L=json.load(open('libros.json')); PLAN={p['dia']:p for p in json.load(open('plan/plan.json'))}
REINO=['el_reino_de__booth','el_misterio_de__renihan','la_vida_en__evans','oracion_del_reino__evans','el_apocalipsis_de__ladd','daniel_y_el__carballosa','tozer_busqueda','un_hombre_del__evans','eventos_del_porvenir__titulo','escatologia_final_de__grau']
PUR=re.compile(r'Watson|Gurnall|Brooks|Owen|Spurgeon|Baxter|Bunyan|Edwards|Ryle|Flavel|Tozer|Scougal')
S=runpy.run_path(sys.argv[1])['S']
def paginas(a):
    i,rx=a
    try: pg=json.load(open(f'{P}/{i}.json'))
    except Exception: return (i,[])
    r=re.compile(rx,re.I); out=[]
    for n,t in enumerate(pg,1):
        if len(t)<900 or t.count('...')>8 or sum(c.isdigit() for c in t)>len(t)*.08: continue
        h=r.findall(t)
        if h: out.append((len({str(x).lower() for x in h})*4+min(len(h),10),n))
    out.sort(reverse=True); return (i,out[:2])
libros=[i for i,b in L.items() if b['repo']!='web' and os.path.exists(f'{P}/{i}.json')]
with Pool(2) as pool:
    for d,(pas,desc,rx,com,extra) in S.items():
        open(f'plan/specs/dia_{d:03d}.md','w').write(f"# Día {d} · {PLAN[d]['titulo']}\n\nPasaje: {pas}\n\n{desc}\n\n**Pistas de búsqueda**: {rx.replace('|','; ')}\n")
        res={i:r for i,r in pool.map(paginas,[(i,rx) for i in libros],chunksize=10) if r}
        usados=[]
        def toma(cands,k):
            c=0
            for i in sorted(cands,key=lambda i:-res[i][0][0]):
                if i in [u[0] for u in usados] or L[i]['autor'][:14] in [L[u[0]]['autor'][:14] for u in usados]: continue
                usados.append((i,res[i][0][1])); c+=1
                if c==k: break
        toma([i for i in res if tipo(L[i])=='comentario' and re.search(com,L[i]['obra'],re.I)],5)
        toma([i for i in res if i in REINO],3)
        toma([i for i in res if PUR.search(L[i]['autor'])],2)
        toma([i for i in res if tipo(L[i])=='otros'],4)
        for i,ns in extra: usados+= [(i,n) for n in ns]
        txt=[f"# INSUMO DÍA {d}: {PLAN[d]['titulo']} (parte {PLAN[d]['ciclo']}, serie día {PLAN[d]['n']})",f"Pasaje: {pas}\nQué cubrir: {desc}\n"]
        for i,n in usados:
            t=json.load(open(f'{P}/{i}.json'))[n-1]; t=re.sub(r'[ \t]+',' ',re.sub(r'\n{2,}','\n',t)).strip()
            if len(t)>3000:
                m=re.search(rx,t,re.I); s=max(0,min((m.start() if m else 0)-900,len(t)-3000)); t=t[s:s+3000]
            txt.append(f"\n[[{i}#{n}]] {L[i]['autor'][:40]} — {L[i]['obra'][:60]} ({tipo(L[i])})\n{t}")
        open(f'/tmp/insumo_{d}.md','w').write('\n'.join(txt))
        print(d,len('\n'.join(txt)),' '.join(u[0].split('__')[-1]+'#'+str(u[1]) for u in usados))
